---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: CoProxy Agentic Access
  operation_count: 54
  slug: coproxy-io-agentic-access
  summary_line: 54 operations · 24 acting
api_count: 1
apis:
- description: Hosted remote MCP server (Streamable HTTP) that lets an AI assistant find plans and prices, list services and proxies, read usage and invoices and, with Complete access, change settings, order, pay an
  name: CoProxy MCP Server
  slug: coproxy-mcp-server
- baseURL: https://eu-api.coproxy.io/v1
  baseurl_source: declared
  description: Read a summary of your account and change your settings and notification preferences. Your wallet balance is in `GET /me`.
  name: CoProxy Account API
  slug: coproxy-io-account-api
- baseURL: https://eu-api.coproxy.io/v1
  baseurl_source: declared
  description: 'Routes for the CoProxy browser extension only: its encrypted settings copy and the browsers it is signed in on. They need an access token issued to the extension (sign-in in the extension); an API key'
  name: CoProxy Browser extension API
  slug: coproxy-io-browser-extension-api
- baseURL: https://eu-api.coproxy.io/v1
  baseurl_source: declared
  description: 'List and read invoices, and pay them: from the wallet, by card or with crypto. Apply a coupon or part of your wallet before paying.'
  name: CoProxy Invoices API
  slug: coproxy-io-invoices-api
- baseURL: https://eu-api.coproxy.io/v1
  baseurl_source: declared
  description: Information about the API itself, such as this specification.
  name: CoProxy Meta API
  slug: coproxy-io-meta-api
- baseURL: https://eu-api.coproxy.io/v1
  baseurl_source: declared
  description: 'The dashboard bell (your own notifications: invoices, payments, services, sign-ins), and the announcements everyone sees on the overview page (maintenance, sales, new features).'
  name: CoProxy Notifications API
  slug: coproxy-io-notifications-api
- baseURL: https://eu-api.coproxy.io/v1
  baseurl_source: declared
  description: 'The proxy plans you can buy: options, locations and a price quote. Read-only, nothing is created or charged.'
  name: CoProxy Plans API
  slug: coproxy-io-plans-api
- baseURL: https://eu-api.coproxy.io/v1
  baseurl_source: declared
  description: The default username and password for your Shared Datacenter proxies.
  name: CoProxy Proxy credentials API
  slug: coproxy-io-proxy-credentials-api
- baseURL: https://eu-api.coproxy.io/v1
  baseurl_source: declared
  description: 'Referral programme: link, statistics, monthly earnings and withdrawals of your referral balance.'
  name: CoProxy Referrals API
  slug: coproxy-io-referrals-api
- baseURL: https://eu-api.coproxy.io/v1
  baseurl_source: declared
  description: 'Your proxy services (orders and subscriptions): create and pay for a new one, rename, cancel, switch automatic renewal, change settings, get proxy lists and error logs. Settings and lists depend on th'
  name: CoProxy Services API
  slug: coproxy-io-services-api
- baseURL: https://eu-api.coproxy.io/v1
  baseurl_source: declared
  description: Top up your wallet balance with a deposit invoice. The balance itself is in `GET /me`.
  name: CoProxy Wallet API
  slug: coproxy-io-wallet-api
artifact_total: 30
common:
- group: agent
  href: https://artifacts.apis.io/coproxy-io/mcp/coproxy-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coproxy-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/coproxy-io/llms/coproxy-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coproxy-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/coproxy-io/agentic-access/coproxy-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coproxy-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/coproxy-io/rate-limits/coproxy-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coproxy-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/coproxy-io/plans/coproxy-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coproxy-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/coproxy-io/rules/coproxy-io-rules.yml
  title: ''
  type: Spectral
  url: rules/coproxy-io-rules.yml
- group: design
  href: https://artifacts.apis.io/coproxy-io/json-ld/coproxy-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/coproxy-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/coproxy-io/vocabulary/coproxy-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coproxy-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/coproxy-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/coproxy-io/data-model/coproxy-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coproxy-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/coproxy-io/conventions/coproxy-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/coproxy-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/coproxy-io/conventions/coproxy-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coproxy-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/coproxy-io/scopes/coproxy-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/coproxy-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/coproxy-io/lifecycle/coproxy-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coproxy-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coproxy-io/errors/coproxy-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/coproxy-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/coproxy-io/errors/coproxy-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coproxy-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coproxy-io/conformance/coproxy-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coproxy-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/coproxy-io/well-known/coproxy-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coproxy-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/coproxy-io/hosts/coproxy-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/coproxy-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/coproxy-io/integrations/coproxy-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/coproxy-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/coproxy-io/vendors/coproxy-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/coproxy-io-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.coproxy.io/
- group: auth
  href: https://artifacts.apis.io/coproxy-io/authentication/coproxy-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coproxy-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://coproxy.io/
- group: auth
  href: https://artifacts.apis.io/coproxy-io/security/coproxy-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coproxy-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://coproxy.io/docs/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://coproxy.io/docs/api-reference/meta/download-this-api-specification
- group: start
  title: ''
  type: GettingStarted
  url: https://help.coproxy.io/en/categories/getting-started
- group: operate
  title: ''
  type: Support
  url: https://help.coproxy.io
- group: company
  title: ''
  type: Blog
  url: https://coproxy.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://coproxy.io/pricing/rotating-residential-proxies/
- group: start
  title: ''
  type: SignUp
  url: https://app.coproxy.io/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coproxy.io/legal/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coproxy.io/legal/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/coproxyio
- group: other
  title: ''
  type: X
  url: https://x.com/CoProxyIO
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/qYFSPA5n4S
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://coproxy.io/legal/privacy-policy/
- group: other
  title: ''
  type: DataResidency
  url: https://coproxy.io/legal/privacy-policy/
created: '2026-12-24'
description: 'CoProxy sells residential, mobile and datacenter proxies (rotating and static) with country, state, city and ASN targeting, billed per GB or per IP. Its public REST API at eu-api.coproxy.io lets customers manage their account from scripts: list plans and quote prices, order and pay for proxy services, change service settings and proxy logins, download proxy lists, read usage, error rates and invoices, and top up the wallet. CoProxy also runs a hosted remote MCP server (OAuth, read-only or complete access) so AI assistants can work with an account in plain language.'
image: https://coproxy.io/apple-touch-icon.png
json_schemas:
- name: InvoiceDetail
  property_count: 21
  slug: coproxy-io-invoice-detail
- name: PlanOptions
  property_count: 8
  slug: coproxy-io-plan-options
- name: QuoteRequest
  property_count: 7
  slug: coproxy-io-quote-request
- name: Quote
  property_count: 8
  slug: coproxy-io-quote
- name: ServiceCreateRequest
  property_count: 9
  slug: coproxy-io-service-create-request
- name: Service
  property_count: 9
  slug: coproxy-io-service
jsonld:
- class_count: 75
  name: Coproxy Io Context
  property_count: 171
  slug: coproxy-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.coproxy.io over streamable HTTP requiring OAuth.
  name: CoProxy MCP Server
  slug: io-coproxy-coproxy
modified: '2026-12-24'
name: CoProxy
nav: Providers
network: true
overview: 'CoProxy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Account API, Browser extension API, Invoices API, and 8 more. Tagged areas include Proxies, Residential Proxies, Datacenter Proxies, Mobile Proxies, and Web Scraping.


  The CoProxy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CoProxy''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 32 more developer resources.'
plans:
- name: CoProxy Plans Pricing
  plan_count: 6
  slug: coproxy-io-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 7
  name: CoProxy Rate Limits
  slug: coproxy-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: CoProxy API Rules
  rule_count: 66
  severity_counts:
    error: 49
    hint: 0
    info: 5
    warn: 12
  slug: coproxy-io-rules
scopes:
- name: CoProxy Scopes
  scope_count: 2
  slug: coproxy-io-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 61.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.38
      facet: regulatory
      mean: 15.1
      score: 37.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 56.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.78
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 76.7
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: CoProxy Authentication
  slug: coproxy-io-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: CoProxy Domain Security
  slug: coproxy-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: coproxy-io-get-proxy-list
  slug: coproxy-io-get-proxy-list
  url: https://artifacts.apis.io/coproxy-io/skills/coproxy-io-get-proxy-list.md
- name: coproxy-io-monitor-service-health
  slug: coproxy-io-monitor-service-health
  url: https://artifacts.apis.io/coproxy-io/skills/coproxy-io-monitor-service-health.md
- name: coproxy-io-order-proxy-service
  slug: coproxy-io-order-proxy-service
  url: https://artifacts.apis.io/coproxy-io/skills/coproxy-io-order-proxy-service.md
- name: coproxy-io-settle-unpaid-invoices
  slug: coproxy-io-settle-unpaid-invoices
  url: https://artifacts.apis.io/coproxy-io/skills/coproxy-io-settle-unpaid-invoices.md
slug: coproxy-io
tags:
- Proxies
- Residential Proxies
- Datacenter Proxies
- Mobile Proxies
- Web Scraping
- Data Collection
- MCP
website: https://coproxy.io/
---
