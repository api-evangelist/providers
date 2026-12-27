---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 71.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 630
  human_in_the_loop: 30
  name: Last Price Agentic Access
  operation_count: 1138
  slug: last-price-ai-agentic-access
  summary_line: 1138 operations · 630 acting · 30 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: Non-human principals owned by a tenant. Each agent holds a maximum scope set and may have one or more agent-bound API keys or (future) OAuth tokens. See `Agent` and `AgentScope` schemas. Agent managem
  name: Last Price Agents API
  slug: last-price-ai-agents-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: Create, list, rotate and revoke the workspace's API keys
  name: Last Price API Keys API
  slug: last-price-ai-api-keys-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: Generic approval queue backing `withAgentRoute({ approval })`. When a route's `required_when` predicate fires, the request is short-circuited with `202 needs_approval` and persisted here for a human (
  name: Last Price Approvals API
  slug: last-price-ai-approvals-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: Read the tenant's audit log. Every successful (2xx) write through a route instrumented with `withAgentRoute({ audit })` lands here as one row. Non-2xx responses never audit so agent retries do not dou
  name: Last Price Audit API
  slug: last-price-ai-audit-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: Exchange a sign-in for a Last Price session, including wallet sign-in
  name: Last Price Auth API
  slug: last-price-ai-auth-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: Which credential a request carries, and the wallets linked to the signed-in person
  name: Last Price Authentication API
  slug: last-price-ai-authentication-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: 'The workspace''s own prepaid balance for calling Last Price, in USDC: funded by x402 top-ups (or, where released, by card) and drawn down by compute calls at the prepaid price. Needs `price:compute`. N'
  name: Last Price Billing API
  slug: last-price-ai-billing-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: Generative UI blocks. Each block is a small self-contained React/TS bundle owned either by the system (`tenant_id IS NULL`, listed for all workspaces) or by a specific workspace. Mutations require the
  name: Last Price Blocks API
  slug: last-price-ai-blocks-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: 'The commerce control plane: store connectors, their synced catalogs, competitor price observations, pricing policies, the price proposals a pipeline cycle drafts, their approval, and their execution b'
  name: Last Price Commerce API
  slug: last-price-ai-commerce-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: Conversational pricing, which asks for missing inputs and resumes a compute request
  name: Last Price Compute API
  slug: last-price-ai-compute-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: 'The people behind a customer account: who an invoice is addressed to and who receives what an order generates. A contact always belongs to exactly one customer (Last Price).'
  name: Last Price Contacts API
  slug: last-price-ai-contacts-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: Cost tracking and analytics (Last Price)
  name: Last Price Costs API
  slug: last-price-ai-costs-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: 'Credit bundles a workspace grants to its own customers, with a balance per customer (Last Price). Not a prepaid balance for calling Last Price: the cost of your own computations is `GET /api/usage`. R'
  name: Last Price Credits API
  slug: last-price-ai-credits-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: Customer management operations (Last Price)
  name: Last Price Customers API
  slug: last-price-ai-customers-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: Reciprocal data-exchange co-op — contribute price data, earn tokens, access the shared pool
  name: Last Price Data Exchange API
  slug: last-price-ai-data-exchange-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: Debugging and development endpoints
  name: Last Price Debug API
  slug: last-price-ai-debug-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: Public discovery surfaces an agent can fetch without auth to learn how to integrate. `/.well-known/agents.json` is the primary contract; the MCP manifest at `/.well-known/mcp.json` mirrors the same su
  name: Last Price Discovery API
  slug: last-price-ai-discovery-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: Dispute and chargeback management (Last Price)
  name: Last Price Disputes API
  slug: last-price-ai-disputes-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: 'Publishable, browser-safe credentials for the storefront embed snippet. Distinct from the secret platform API key: an embed token identifies a tenant to the pricing lookup and the conversion beacon on'
  name: Last Price Embed Tokens API
  slug: last-price-ai-embed-tokens-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: 'Price experiments, and the one way to run one on Last Price. An experiment has from two to ten arms, one of them named `control` (the baseline), each with its own price and an optional weight. Create '
  name: Last Price Experiments API
  slug: last-price-ai-experiments-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: Build a business for someone from a conversation, put it live on its own Last Price workspace through the public API, and hand it over with a QR code, a claim link and a WhatsApp message. Live busines
  name: Last Price Handover API
  slug: last-price-ai-handover-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: Service health check
  name: Last Price Health API
  slug: last-price-ai-health-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: 'Settings > Integrations: connect a workspace to Salesforce (OAuth, a sync that pulls accounts, contacts and opportunities into customers and contacts and pushes orders back as opportunity amounts, and'
  name: Last Price Integrations API
  slug: last-price-ai-integrations-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: Invoice management operations (Last Price)
  name: Last Price Invoices API
  slug: last-price-ai-invoices-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: Update and delete the workspace's own marketplace listings
  name: Last Price Marketplace API
  slug: last-price-ai-marketplace-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: 'Offers and counter-offers. A seller opens products to offers (off by default, per workspace and per product); any buyer, an AI agent included, reads the terms and makes offers with no credential, and '
  name: Last Price Negotiation API
  slug: last-price-ai-negotiation-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: 'Standards-compliant token exchange (RFC 6749). The single supported flow is `client_credentials`: an agent-bound API key (created via `POST /api/agents/{id}/keys`) is exchanged for a short-lived agent'
  name: Last Price OAuth 2.0 API
  slug: last-price-ai-oauth-2-0-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: Jale pricing optimization endpoints
  name: Last Price Optimization API
  slug: last-price-ai-optimization-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: Order management operations (Last Price)
  name: Last Price Orders API
  slug: last-price-ai-orders-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: Payment tracking and management (Last Price)
  name: Last Price Payments API
  slug: last-price-ai-payments-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: Execute pricing computations via the function router
  name: Last Price PCN Compute API
  slug: last-price-ai-pcn-compute-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: Pricing function registry — register, list, update, and delete pricing functions
  name: Last Price PCN Functions API
  slug: last-price-ai-pcn-functions-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: Public marketplace listings and payout earnings
  name: Last Price PCN Marketplace API
  slug: last-price-ai-pcn-marketplace-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: Public reference pipeline designs for multi-stage pricing
  name: Last Price PCN Pipelines API
  slug: last-price-ai-pcn-pipelines-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: Tenant-specific routing policies (cheapest / fastest / explicit)
  name: Last Price PCN Routing API
  slug: last-price-ai-pcn-routing-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: Token-metered usage summary and event log for billing
  name: Last Price PCN Usage API
  slug: last-price-ai-pcn-usage-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: The price router, which routes a pricing request and verifies a price, and its public capability descriptors
  name: Last Price Price Router API
  slug: last-price-ai-pricerouter-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: The workspace's stored pricing model definitions (name, type, status and free-form config)
  name: Last Price Pricing Models API
  slug: last-price-ai-pricing-models-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: Translate a merchant's or vendor's own JSON into Last Price's canonical records (product, offer, observation, match, action) and back. Most callers need only `POST /api/rosetta/ingest`, which fingerpr
  name: Last Price Rosetta API
  slug: last-price-ai-rosetta-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: Public helpers for checking signatures on what Last Price sends
  name: Last Price Security API
  slug: last-price-ai-security-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: 'Buyer spend policies: what the workspace''s buyer agents may pay, to whom and how much per day. Any buyer agent checks a purchase before paying (`POST /api/spend-policy/check`, MCP `check_purchase`); a'
  name: Last Price Spend Policy API
  slug: last-price-ai-spend-policy-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: A workspace's own front doors for agents. Each storefront lists a selection of the workspace's public pricing functions and products open to offers at `<subdomain>.store.last-price.ai` (and `/s/<subdo
  name: Last Price Storefronts API
  slug: last-price-ai-storefronts-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: Members, roles and invitations of a workspace. Each operation takes the dashboard session cookie of a signed-in member (owner or admin to make a change), or an API key (`x-api-key`) of that same works
  name: Last Price Team API
  slug: last-price-ai-team-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: Tenant management (BYOK and Managed modes)
  name: Last Price Tenants API
  slug: last-price-ai-tenants-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: Universal Commerce Protocol (UCP) integration. Last Price implements the UCP Shopping Checkout capability so AI agents and platforms can discover, create, update, and complete checkout sessions with o
  name: Last Price UCP API
  slug: last-price-ai-ucp-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: Agent signal tracking (Last Price)
  name: Last Price Usage API
  slug: last-price-ai-usage-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: User profile, settings, sessions, and workspace membership
  name: Last Price User API
  slug: last-price-ai-user-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: Inbound webhook receivers (Paid.ai, AgentMail, Loops) and the workspace's outbound webhook endpoints and deliveries
  name: Last Price Webhooks API
  slug: last-price-ai-webhooks-api
- baseURL: https://api.last-price.ai
  baseurl_source: declared
  description: 'Workspace (tenant) management: create, read, update and delete, sandbox pairing and settings. Most of these operations need a signed-in dashboard session (`x-lastprice-auth: session-cookie`); no API k'
  name: Last Price Workspace API
  slug: last-price-ai-workspace-api
artifact_total: 65
asyncapis:
- description: ''
  name: Last Price Ai Webhooks
  slug: last-price-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/last-price-ai/capabilities/last-price-ai-capability-edges.yml
  title: Last Price Business Capability Map
  type: CapabilityMap
  url: capabilities/last-price-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/last-price-ai/agentic-access/last-price-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/last-price-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/last-price-ai/rules/last-price-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/last-price-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/last-price-ai/json-ld/last-price-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/last-price-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/last-price-ai/vocabulary/last-price-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/last-price-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/last-price-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/last-price-ai/asyncapi/last-price-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/last-price-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/last-price-ai/data-model/last-price-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/last-price-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/last-price-ai/conventions/last-price-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/last-price-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/last-price-ai/conventions/last-price-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/last-price-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/last-price-ai/authentication/last-price-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/last-price-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/last-price-ai/errors/last-price-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/last-price-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/last-price-ai/conformance/last-price-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/last-price-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/last-price-ai/llms/last-price-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/last-price-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/last-price-ai/a2a/last-price-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/last-price-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/last-price-ai/well-known/last-price-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/last-price-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/last-price-ai/hosts/last-price-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/last-price-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/last-price-ai/vendors/last-price-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/last-price-ai-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://last-price.ai/features/webhooks
- group: auth
  title: ''
  type: Security
  url: https://last-price.ai/security
- group: start
  title: ''
  type: Login
  url: https://last-price.ai/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://last-price.ai/changelog
- group: auth
  href: https://artifacts.apis.io/last-price-ai/scopes/last-price-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/last-price-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/last-price-ai/security/last-price-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/last-price-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://last-price.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://last-price.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://last-price.ai/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://last-price.ai/docs/testing-with-your-own-agents
- group: commercial
  title: ''
  type: Pricing
  url: https://last-price.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://last-price.ai/newsletter
- group: operate
  title: ''
  type: Support
  url: https://last-price.ai/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://last-price.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://last-price.ai/terms
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://last-price.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.last-price.ai/.well-known/agent-skills/index.json
created: '2026-11-14'
description: Last Price provides price computation as a service for SaaS, commerce, marketplaces and AI APIs. Agents or applications send product context and receive a computed price, with support for custom routing, signals, experiments, cost tracing, webhooks and price intelligence. The platform offers a public demo endpoint, API keys, JWT auth, and a marketplace for custom pricing functions.
image: https://last-price.ai/og/site.png
json_schemas:
- name: AgentsDiscoveryDocument
  property_count: 29
  slug: last-price-ai-agents-discovery-document
- name: CapturePricingDecision
  property_count: 19
  slug: last-price-ai-capture-pricing-decision
- name: CustomerOverview
  property_count: 18
  slug: last-price-ai-customer-overview
- name: PriceVerifyResponse
  property_count: 21
  slug: last-price-ai-price-verify-response
- name: PricingContext
  property_count: 17
  slug: last-price-ai-pricing-context
- name: UsageEvent
  property_count: 32
  slug: last-price-ai-usage-event
jsonld:
- class_count: 120
  name: Last Price Ai Context
  property_count: 382
  slug: last-price-ai-context
layout: provider
modified: '2026-11-14'
name: Last Price
nav: Providers
network: true
overview: 'Last Price publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 49 APIs, including Agents API, API Keys API, Approvals API, and 46 more. Tagged areas include Pricing, Software-as-a-Service, Marketplace, Artificial Intelligence, and Compute.


  The Last Price catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Last Price''s developer surface includes authentication, changelog, documentation, API reference, getting-started guide, pricing, engineering blog, and 28 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Last Price API Rules
  rule_count: 65
  severity_counts:
    error: 45
    hint: 0
    info: 4
    warn: 16
  slug: last-price-ai-rules
scopes:
- name: Last Price Scopes
  scope_count: 34
  slug: last-price-ai-scopes
  summary_line: 34 scopes · clientCredentials
score:
  band: strong
  composite: 56.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.73
      facet: regulatory
      mean: 15.1
      score: 33.3
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 49.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.81
  coverage:
    artifact_dirs: 27
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 75.6
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 49
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/last-price-ai/last-price-ai-2026-12-08T223953.png
security:
- kind: authentication
  name: Last Price Authentication
  slug: last-price-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Last Price Domain Security
  slug: last-price-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: last-price-ai-create-customer-with-note
  slug: last-price-ai-create-customer-with-note
  url: https://artifacts.apis.io/last-price-ai/skills/last-price-ai-create-customer-with-note.md
- name: last-price-ai-create-order-with-lines
  slug: last-price-ai-create-order-with-lines
  url: https://artifacts.apis.io/last-price-ai/skills/last-price-ai-create-order-with-lines.md
- name: last-price-ai-top-up-balance
  slug: last-price-ai-top-up-balance
  url: https://artifacts.apis.io/last-price-ai/skills/last-price-ai-top-up-balance.md
slug: last-price-ai
tags:
- Pricing
- Software-as-a-Service
- Marketplace
- Artificial Intelligence
- Compute
website: https://last-price.ai/
---
