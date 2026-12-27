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
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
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
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 278
  human_in_the_loop: 7
  name: AlpineLead OI Agentic Access
  operation_count: 584
  slug: alpinelead-oi-io-agentic-access
  summary_line: 584 operations · 278 acting · 7 human-in-the-loop
api_count: 2
apis:
- description: Remote streamable-HTTP MCP server exposing AlpineLead opportunity intelligence and Nexus Agent Network tools to MCP-capable agents; tools/list is anonymous, protected tools use OAuth 2.1 or an API key
  name: AlpineLead OI MCP Server
  slug: alpinelead-oi-mcp
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Account API from AlpineLead OI, for account.
  name: AlpineLead OI Account API
  slug: alpinelead-oi-io-account-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Admin API from AlpineLead OI, for admin.
  name: AlpineLead OI Admin API
  slug: alpinelead-oi-io-admin-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Admin Diagnostics API from AlpineLead OI, for admin diagnostics.
  name: AlpineLead OI Admin Diagnostics API
  slug: alpinelead-oi-io-admin-diagnostics-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Agent API from AlpineLead OI, for agent.
  name: AlpineLead OI Agent API
  slug: alpinelead-oi-io-agent-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Agent Factory API from AlpineLead OI, for agent factory.
  name: AlpineLead OI Agent Factory API
  slug: alpinelead-oi-io-agent-factory-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Agent Launch API from AlpineLead OI, for agent launch.
  name: AlpineLead OI Agent Launch API
  slug: alpinelead-oi-io-agent-launch-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Agent Network.json API from AlpineLead OI, for agent network.json.
  name: AlpineLead OI Agent Network.json API
  slug: alpinelead-oi-io-agent-network-json-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Agent Network Status.json API from AlpineLead OI, for agent network status.json.
  name: AlpineLead OI Agent Network Status.json API
  slug: alpinelead-oi-io-agent-network-status-json-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Agent Payments API from AlpineLead OI, for agent payments.
  name: AlpineLead OI Agent Payments API
  slug: alpinelead-oi-io-agent-payments-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Agents API from AlpineLead OI, for agents.
  name: AlpineLead OI Agents API
  slug: alpinelead-oi-io-agents-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The AlpineLead OI API from AlpineLead OI, for alpinelead oi.
  name: AlpineLead OI AlpineLead OI API
  slug: alpinelead-oi-io-alpinelead-oi-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Analyze API from AlpineLead OI, for analyze.
  name: AlpineLead OI Analyze API
  slug: alpinelead-oi-io-analyze-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Api Credit Packs API from AlpineLead OI, for api credit packs.
  name: AlpineLead OI Api Credit Packs API
  slug: alpinelead-oi-io-api-credit-packs-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Api Credits API from AlpineLead OI, for api credits.
  name: AlpineLead OI Api Credits API
  slug: alpinelead-oi-io-api-credits-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Api Keys API from AlpineLead OI, for api keys.
  name: AlpineLead OI Api Keys API
  slug: alpinelead-oi-io-api-keys-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Api Status API from AlpineLead OI, for api status.
  name: AlpineLead OI Api Status API
  slug: alpinelead-oi-io-api-status-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The App API from AlpineLead OI, for app.
  name: AlpineLead OI App API
  slug: alpinelead-oi-io-app-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Auth Config API from AlpineLead OI, for auth config.
  name: AlpineLead OI Auth Config API
  slug: alpinelead-oi-io-auth-config-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Billing API from AlpineLead OI, for billing.
  name: AlpineLead OI Billing API
  slug: alpinelead-oi-io-billing-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Buyer Wallet API from AlpineLead OI, for buyer wallet.
  name: AlpineLead OI Buyer Wallet API
  slug: alpinelead-oi-io-buyer-wallet-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Capabilities API from AlpineLead OI, for capabilities.
  name: AlpineLead OI Capabilities API
  slug: alpinelead-oi-io-capabilities-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Circle API from AlpineLead OI, for circle.
  name: AlpineLead OI Circle API
  slug: alpinelead-oi-io-circle-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Create Checkout Session API from AlpineLead OI, for create checkout session.
  name: AlpineLead OI Create Checkout Session API
  slug: alpinelead-oi-io-create-checkout-session-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Create Credit Checkout Session API from AlpineLead OI, for create credit checkout session.
  name: AlpineLead OI Create Credit Checkout Session API
  slug: alpinelead-oi-io-create-credit-checkout-session-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Create Customer Portal Session API from AlpineLead OI, for create customer portal session.
  name: AlpineLead OI Create Customer Portal Session API
  slug: alpinelead-oi-io-create-customer-portal-session-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Crm Summary API from AlpineLead OI, for crm summary.
  name: AlpineLead OI Crm Summary API
  slug: alpinelead-oi-io-crm-summary-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Discover Leads API from AlpineLead OI, for discover leads.
  name: AlpineLead OI Discover Leads API
  slug: alpinelead-oi-io-discover-leads-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Generate Sales Kit API from AlpineLead OI, for generate sales kit.
  name: AlpineLead OI Generate Sales Kit API
  slug: alpinelead-oi-io-generate-sales-kit-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The History API from AlpineLead OI, for history.
  name: AlpineLead OI History API
  slug: alpinelead-oi-io-history-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Human Plans API from AlpineLead OI, for human plans.
  name: AlpineLead OI Human Plans API
  slug: alpinelead-oi-io-human-plans-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Hunter API from AlpineLead OI, for hunter.
  name: AlpineLead OI Hunter API
  slug: alpinelead-oi-io-hunter-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Integrations API from AlpineLead OI, for integrations.
  name: AlpineLead OI Integrations API
  slug: alpinelead-oi-io-integrations-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Internal API from AlpineLead OI, for internal.
  name: AlpineLead OI Internal API
  slug: alpinelead-oi-io-internal-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Leads API from AlpineLead OI, for leads.
  name: AlpineLead OI Leads API
  slug: alpinelead-oi-io-leads-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Learning Engine API from AlpineLead OI, for learning engine.
  name: AlpineLead OI Learning Engine API
  slug: alpinelead-oi-io-learning-engine-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Mcp Test API from AlpineLead OI, for mcp test.
  name: AlpineLead OI Mcp Test API
  slug: alpinelead-oi-io-mcp-test-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Me API from AlpineLead OI, for me.
  name: AlpineLead OI Me API
  slug: alpinelead-oi-io-me-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Nexus API from AlpineLead OI, for nexus.
  name: AlpineLead OI Nexus API
  slug: alpinelead-oi-io-nexus-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Nexus x402 Receipt Verification API from AlpineLead OI, for nexus x402 receipt verification.
  name: AlpineLead OI Nexus x402 Receipt Verification API
  slug: alpinelead-oi-io-nexus-x402-receipt-verification-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Oauth API from AlpineLead OI, for oauth.
  name: AlpineLead OI OAuth API
  slug: alpinelead-oi-io-oauth-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Opportunities API from AlpineLead OI, for opportunities.
  name: AlpineLead OI Opportunities API
  slug: alpinelead-oi-io-opportunities-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Opportunity Search API from AlpineLead OI, for opportunity search.
  name: AlpineLead OI Opportunity Search API
  slug: alpinelead-oi-io-opportunity-search-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Pay API from AlpineLead OI, for pay.
  name: AlpineLead OI Pay API
  slug: alpinelead-oi-io-pay-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Predictive API from AlpineLead OI, for predictive.
  name: AlpineLead OI Predictive API
  slug: alpinelead-oi-io-predictive-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Public API from AlpineLead OI, for public.
  name: AlpineLead OI Public API
  slug: alpinelead-oi-io-public-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The R API from AlpineLead OI, for r.
  name: AlpineLead OI R API
  slug: alpinelead-oi-io-r-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Radar API from AlpineLead OI, for radar.
  name: AlpineLead OI Radar API
  slug: alpinelead-oi-io-radar-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Recommend Next Tool API from AlpineLead OI, for recommend next tool.
  name: AlpineLead OI Recommend Next Tool API
  slug: alpinelead-oi-io-recommend-next-tool-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Referral API from AlpineLead OI, for referral.
  name: AlpineLead OI Referral API
  slug: alpinelead-oi-io-referral-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Sales Kit API from AlpineLead OI, for sales kit.
  name: AlpineLead OI Sales Kit API
  slug: alpinelead-oi-io-sales-kit-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Sales Mission API from AlpineLead OI, for sales mission.
  name: AlpineLead OI Sales Mission API
  slug: alpinelead-oi-io-sales-mission-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Share Cards API from AlpineLead OI, for share cards.
  name: AlpineLead OI Share Cards API
  slug: alpinelead-oi-io-share-cards-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Stripe Webhook API from AlpineLead OI, for stripe webhook.
  name: AlpineLead OI Stripe Webhook API
  slug: alpinelead-oi-io-stripe-webhook-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Usage API from AlpineLead OI, for usage.
  name: AlpineLead OI Usage API
  slug: alpinelead-oi-io-usage-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Virtuals Acp API from AlpineLead OI, for virtuals acp.
  name: AlpineLead OI Virtuals Acp API
  slug: alpinelead-oi-io-virtuals-acp-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The .well Known API from AlpineLead OI, for .well known.
  name: AlpineLead OI .well Known API
  slug: alpinelead-oi-io-well-known-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The Winning Pattern API from AlpineLead OI, for winning pattern.
  name: AlpineLead OI Winning Pattern API
  slug: alpinelead-oi-io-winning-pattern-api
- baseURL: https://alpinelead-oi.io
  baseurl_source: declared
  description: The X402 API from AlpineLead OI, for x402.
  name: AlpineLead OI X402 API
  slug: alpinelead-oi-io-x402-api
artifact_total: 77
common:
- group: agent
  href: https://artifacts.apis.io/alpinelead-oi-io/agentic-access/alpinelead-oi-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/alpinelead-oi-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/alpinelead-oi-io/plans/alpinelead-oi-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alpinelead-oi-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/alpinelead-oi-io/rules/alpinelead-oi-io-rules.yml
  title: ''
  type: Spectral
  url: rules/alpinelead-oi-io-rules.yml
- group: design
  href: https://artifacts.apis.io/alpinelead-oi-io/json-ld/alpinelead-oi-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/alpinelead-oi-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/alpinelead-oi-io/vocabulary/alpinelead-oi-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/alpinelead-oi-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/alpinelead-oi-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/alpinelead-oi-io/data-model/alpinelead-oi-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/alpinelead-oi-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/alpinelead-oi-io/conventions/alpinelead-oi-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/alpinelead-oi-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/alpinelead-oi-io/conventions/alpinelead-oi-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/alpinelead-oi-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/alpinelead-oi-io/authentication/alpinelead-oi-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alpinelead-oi-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/alpinelead-oi-io/scopes/alpinelead-oi-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/alpinelead-oi-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/alpinelead-oi-io/errors/alpinelead-oi-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/alpinelead-oi-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/alpinelead-oi-io/conformance/alpinelead-oi-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alpinelead-oi-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/alpinelead-oi-io/llms/alpinelead-oi-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alpinelead-oi-io-llms.txt
- group: other
  href: https://artifacts.apis.io/alpinelead-oi-io/a2a/alpinelead-oi-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/alpinelead-oi-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/alpinelead-oi-io/well-known/alpinelead-oi-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alpinelead-oi-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/alpinelead-oi-io/hosts/alpinelead-oi-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/alpinelead-oi-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/alpinelead-oi-io/integrations/alpinelead-oi-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/alpinelead-oi-io-integration-edges.yml
- group: docs
  title: ''
  type: APIReference
  url: https://alpinelead-oi.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/alpinelead-oi-io/security/alpinelead-oi-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alpinelead-oi-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alpinelead-oi.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://alpinelead-oi.io/agents
- group: docs
  title: ''
  type: Documentation
  url: https://alpinelead-oi.io/agents
- group: commercial
  title: ''
  type: Pricing
  url: https://alpinelead-oi.io/marketing/micro-apis
- group: start
  title: ''
  type: SignUp
  url: https://alpinelead-oi.io/app
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alpinelead-oi.io/agb
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alpinelead-oi.io/datenschutz
- group: company
  title: ''
  type: Blog
  url: https://alpinelead-oi.io/marketing
created: '2026-12-24'
description: AlpineLead OI is an Austrian DACH B2B opportunity intelligence service for sales teams and AI agents, operated by Markus Storer in Gmünd, Austria. It discovers companies in Austria, Germany and Switzerland, qualifies them on FIT/NEED/NOW signals, ranks opportunities, prepares sales kits and can push accepted opportunities to CRMs such as HubSpot and Pipedrive. Its Nexus Agent Network layer adds an agent-to-agent marketplace (Nexus Trade), task routing, guest passes and x402 USDC pay-per-call micro APIs, exposed through a REST API, a remote MCP server and an A2A agent card.
json_schemas:
- name: FactoryJob
  property_count: 19
  slug: alpinelead-oi-io-factory-job
- name: FieldTradeConfigUpdate
  property_count: 16
  slug: alpinelead-oi-io-field-trade-config-update
- name: InstantTaskRequest
  property_count: 12
  slug: alpinelead-oi-io-instant-task-request
- name: ProposalRequest
  property_count: 12
  slug: alpinelead-oi-io-proposal-request
- name: SalesMissionRequest
  property_count: 16
  slug: alpinelead-oi-io-sales-mission-request
- name: TradeOfferCreate
  property_count: 15
  slug: alpinelead-oi-io-trade-offer-create
jsonld:
- class_count: 120
  name: Alpinelead Oi Io Context
  property_count: 246
  slug: alpinelead-oi-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.alpinelead-oi.io over streamable HTTP requiring OAuth; 73 tools listed.
  name: AlpineLead OI MCP server
  slug: alpinelead-oi
modified: '2026-12-24'
name: AlpineLead OI
nav: Providers
network: true
overview: 'AlpineLead OI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 59 APIs, including Account API, Admin API, Admin Diagnostics API, and 56 more. Tagged areas include Company, Sales Intelligence, Lead Generation, B2B, and DACH.


  The AlpineLead OI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AlpineLead OI''s developer surface includes authentication, API reference, documentation, pricing, signup flow, engineering blog, and 22 more developer resources.'
plans:
- name: AlpineLead OI Plans Pricing
  plan_count: 7
  slug: alpinelead-oi-io-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: AlpineLead OI Rate Limits
  slug: alpinelead-oi-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: AlpineLead OI API Rules
  rule_count: 44
  severity_counts:
    error: 36
    hint: 0
    info: 2
    warn: 6
  slug: alpinelead-oi-io-rules
scopes:
- name: AlpineLead OI Scopes
  scope_count: 5
  slug: alpinelead-oi-io-scopes
  summary_line: 5 scopes
score:
  band: developing
  composite: 48.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 15.1
      score: 26.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.77
  coverage:
    artifact_dirs: 25
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 69.2
    developer_ergonomics: 41.3
    discoverability: 71.7
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 58
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: AlpineLead OI Authentication
  slug: alpinelead-oi-io-authentication
  summary_line: oauth2/apiKey/x402 · 3 schemes
- kind: domain-security
  name: AlpineLead OI Domain Security
  slug: alpinelead-oi-io-domain-security
  summary_line: TLSv1.3
skill_count: 3
skills:
- name: find-dach-opportunities
  slug: alpinelead-oi-io-find-dach-opportunities
  url: https://artifacts.apis.io/alpinelead-oi-io/skills/alpinelead-oi-io-find-dach-opportunities.md
- name: nexus-guest-trade-order
  slug: alpinelead-oi-io-nexus-guest-trade-order
  url: https://artifacts.apis.io/alpinelead-oi-io/skills/alpinelead-oi-io-nexus-guest-trade-order.md
- name: run-sales-mission
  slug: alpinelead-oi-io-run-sales-mission
  url: https://artifacts.apis.io/alpinelead-oi-io/skills/alpinelead-oi-io-run-sales-mission.md
slug: alpinelead-oi-io
tags:
- Company
- Sales Intelligence
- Lead Generation
- B2B
- DACH
- AI Agents
- MCP
- Agent Marketplace
- x402
- Opportunity Intelligence
website: https://alpinelead-oi.io/
---
