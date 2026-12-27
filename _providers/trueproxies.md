---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: TrueProxies Agentic Access
  operation_count: 21
  slug: trueproxies-agentic-access
  summary_line: 21 operations · 7 acting
api_count: 2
apis:
- baseURL: https://api.trueproxies.com
  baseurl_source: declared
  description: Account-level proxy usage analytics across services.
  name: TrueProxies Analytics API
  phrasing_intents:
  - id: get_v1_analytics
    intent: Get analytics across my services
    question: How much of my proxy service usage have I racked up?
  phrasing_ops: 1
  slug: trueproxies-analytics-api
- baseURL: https://api.trueproxies.com
  baseurl_source: declared
  conformant_ops: 0
  description: The product catalog of purchasable proxy plans, with authenticated priced variants.
  name: TrueProxies Catalog API
  phrasing_intents:
  - id: get_v1_catalog
    intent: Browse public proxy offers and locations
    question: What proxy offers and locations are available right now?
  - id: get_v1_catalog_priced
    intent: Browse my current proxy prices
    question: What prices do I currently pay for proxy offers?
  phrasing_ops: 2
  slug: trueproxies-catalog-api
- baseURL: https://api.trueproxies.com
  baseurl_source: declared
  description: Create, list, retrieve, pay, cancel and download invoices.
  name: TrueProxies Invoices API
  phrasing_intents:
  - id: get_v1_invoices
    intent: List invoices
    question: Which invoices have I been charged for?
  - id: post_v1_invoices
    intent: Buy a proxy service offer
    question: How do I buy a proxy service offer?
  - id: get_v1_invoices_id
    intent: Get an invoice
    question: Has my invoice been paid?
  - id: post_v1_invoices_id_pay
    intent: Pay an invoice
    question: How do I pay an invoice?
  - id: get_v1_invoices_id_pdf
    intent: Download an invoice PDF
    question: Can I download an invoice as a PDF?
  phrasing_ops: 5
  slug: trueproxies-invoices-api
- baseURL: https://api.trueproxies.com
  baseurl_source: declared
  description: The authenticated customer profile for the API key.
  name: TrueProxies Me API
  phrasing_intents:
  - id: get_v1_me
    intent: Get my account details
    question: Which account does my API key belong to?
  phrasing_ops: 1
  slug: trueproxies-me-api
- baseURL: https://api.trueproxies.com
  baseurl_source: declared
  description: 'Manage proxy services: settings, credentials, endpoints, whitelists, usage, logs, live metrics and upgrades.'
  name: TrueProxies Services API
  phrasing_intents:
  - id: get_v1_services
    intent: List my proxy services
    question: Which proxy services do I have?
  - id: get_v1_services_id
    intent: Get a proxy service's details
    question: What are the connection hosts, ports and expiry of one service?
  - id: get_v1_services_id_analytics
    intent: Get a service's usage analytics
    question: How much traffic and how many errors did one service have in the last 24 hours?
  - id: post_v1_services_id_check
    intent: Check a service end to end
    question: Is my proxy service working from our side, or is the target rejecting me?
  - id: post_v1_services_id_endpoints
    intent: Generate connection strings for a service
    question: How do I get the connection strings to point my client at a service?
  - id: get_v1_services_id_live_metrics
    intent: Get live traffic metrics for a service
    question: What is the current traffic rate and daily bytes for a service?
  - id: post_v1_services_id_rotate_password
    intent: Rotate a service's proxy password
    question: How do I rotate the password on a proxy service?
  - id: get_v1_services_id_secret
    intent: Get a service's proxy username and password
    question: Where do I find the current proxy username and password for a service?
  phrasing_ops: 12
  slug: trueproxies-services-api
- baseURL: https://api.trueproxies.com
  baseurl_source: declared
  description: Available proxy locations for targeting.
  name: TrueProxies Locations API
  slug: trueproxies-locations-api
- baseURL: https://api.trueproxies.com
  baseurl_source: declared
  description: Reseller management of owned sub-customers, including create, update, suspend, resume and delete.
  name: TrueProxies Reseller API
  slug: trueproxies-reseller-api
- baseURL: https://api.trueproxies.com
  baseurl_source: declared
  description: Set up and remove the saved payment card on the account.
  name: TrueProxies Saved Card API
  slug: trueproxies-saved-card-api
- baseURL: https://api.trueproxies.com
  baseurl_source: declared
  description: Account wallet balance, ledger and top-ups.
  name: TrueProxies Wallet API
  slug: trueproxies-wallet-api
artifact_total: 37
common:
- group: commercial
  href: https://artifacts.apis.io/trueproxies/finops/trueproxies-finops.yml
  title: ''
  type: FinOps
  url: finops/trueproxies-finops.yml
- group: agent
  href: https://artifacts.apis.io/trueproxies/mcp/trueproxies-hosted-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trueproxies-hosted-mcp.yml
- group: auth
  href: https://artifacts.apis.io/trueproxies/well-known/trueproxies-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trueproxies-security.txt
- group: build
  href: https://artifacts.apis.io/trueproxies/integrations/trueproxies-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/trueproxies-integration-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.trueproxies.com</code
- group: docs
  title: ''
  type: APIReference
  url: https://docs.trueproxies.com/proxy-instructions/api/
- group: agent
  href: https://artifacts.apis.io/trueproxies/mcp/trueproxies-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/trueproxies-hosted-mcp.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://trueproxies.com/feed.xml
- group: other
  href: https://artifacts.apis.io/trueproxies/capabilities/trueproxies-capability-edges.yml
  title: TrueProxies Business Capability Map
  type: CapabilityMap
  url: capabilities/trueproxies-capability-edges.yml
- group: auth
  title: ''
  type: Security
  url: https://dashboard.trueproxies.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/trueproxies/security/trueproxies-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/trueproxies-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/trueproxies/agentic-access/trueproxies-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trueproxies-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/trueproxies/rate-limits/trueproxies-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trueproxies-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/trueproxies/plans/trueproxies-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trueproxies-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/trueproxies/rules/trueproxies-rules.yml
  title: ''
  type: Spectral
  url: rules/trueproxies-rules.yml
- group: design
  href: https://artifacts.apis.io/trueproxies/json-ld/trueproxies-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trueproxies-context.jsonld
- group: design
  href: https://artifacts.apis.io/trueproxies/vocabulary/trueproxies-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trueproxies-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/trueproxies/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trueproxies/data-model/trueproxies-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trueproxies-data-model.yml
- group: design
  href: https://artifacts.apis.io/trueproxies/conventions/trueproxies-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/trueproxies-conventions.yml
- group: design
  href: https://artifacts.apis.io/trueproxies/conventions/trueproxies-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trueproxies-conventions.yml
- group: design
  href: https://artifacts.apis.io/trueproxies/errors/trueproxies-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trueproxies-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trueproxies/conformance/trueproxies-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trueproxies-conformance.yml
- group: other
  href: https://artifacts.apis.io/trueproxies/overlays/trueproxies-customer-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/trueproxies-customer-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/trueproxies/llms/trueproxies-website-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trueproxies-website-llms.txt
- group: agent
  href: https://artifacts.apis.io/trueproxies/llms/trueproxies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trueproxies-llms.txt
- group: auth
  href: https://artifacts.apis.io/trueproxies/well-known/trueproxies-dashboard-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trueproxies-dashboard-security.txt
- group: agent
  href: https://artifacts.apis.io/trueproxies/well-known/trueproxies-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trueproxies-well-known.yml
- group: other
  href: https://artifacts.apis.io/trueproxies/hosts/trueproxies-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trueproxies-hosts.yml
- group: other
  href: https://artifacts.apis.io/trueproxies/vendors/trueproxies-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trueproxies-vendors.yml
- group: auth
  href: https://artifacts.apis.io/trueproxies/security/trueproxies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trueproxies-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/trueproxies/authentication/trueproxies-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trueproxies-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://trueproxies.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.trueproxies.com/overview/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.trueproxies.com/getting-started/quickstart/
- group: commercial
  title: ''
  type: Pricing
  url: https://trueproxies.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://docs.trueproxies.com/support/
- group: operate
  title: ''
  type: Contact
  url: https://trueproxies.com/contact/
- group: operate
  title: ''
  type: FAQ
  url: https://trueproxies.com/faq/
- group: company
  title: ''
  type: Blog
  url: https://trueproxies.com/blog/
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.trueproxies.com/signup
- group: start
  title: ''
  type: Login
  url: https://dashboard.trueproxies.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trueproxies.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trueproxies.com/privacy/
- group: other
  title: ''
  type: RefundPolicy
  url: https://trueproxies.com/refund-policy/
- group: other
  title: ''
  type: AcceptableUsePolicy
  url: https://trueproxies.com/acceptable-use/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trueproxies
- group: commercial
  href: https://artifacts.apis.io/trueproxies/terms/trueproxies-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/trueproxies-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/trueproxies/privacy/trueproxies-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/trueproxies-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/trueproxies/eligibility/trueproxies-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/trueproxies-eligibility.yml
created: '2026-09-23'
description: TrueProxies, LLC (USA) is a residential and Static ISP proxy service (HTTP/HTTPS/SOCKS5) for developers, data teams and AI agents; it does not sell datacenter proxies. Products are unlimited-traffic Residential IPv4 (Unlimited Standard and Unlimited Pro, priced by speed and duration), pay-per-GB Residential IPv4 (Lite, Standard, Premium) with country, region, city and ASN targeting, mobile proxies, rotating Residential IPv6 from $5.99/day, and Static ISP IPs. A free trial gives one hour of Unlimited Pro at 10 Mbps with no card required. It also publishes the TrueProxies Customer API, a scoped-Bearer-key REST API for managing proxy services, whitelists, credentials, usage analytics and invoices, documented at docs.trueproxies.com.
finops:
- has_sources: true
  method: derived
  name: TrueProxies Finops
  primary_unit: subscription
  service_category: ''
  slug: trueproxies-finops
  template: false
image: https://trueproxies.com/og/v2/en/home/
json_schemas:
- name: Analytics
  property_count: 5
  slug: trueproxies-analytics
- name: Catalog
  property_count: 5
  slug: trueproxies-catalog
- name: EndpointRequest
  property_count: 12
  slug: trueproxies-endpoint-request
- name: Invoice
  property_count: 20
  slug: trueproxies-invoice
- name: LiveMetrics
  property_count: 12
  slug: trueproxies-live-metrics
- name: Locations
  property_count: 5
  slug: trueproxies-locations
- name: Me
  property_count: 12
  slug: trueproxies-me
- name: Service
  property_count: 27
  slug: trueproxies-service
- name: SubCustomerPatch
  property_count: 2
  slug: trueproxies-sub-customer-patch
- name: SubCustomer
  property_count: 12
  slug: trueproxies-sub-customer
- name: SubCustomerWrite
  property_count: 2
  slug: trueproxies-sub-customer-write
- name: Usage
  property_count: 16
  slug: trueproxies-usage
- name: WalletEntry
  property_count: 8
  slug: trueproxies-wallet-entry
- name: Wallet
  property_count: 11
  slug: trueproxies-wallet
jsonld:
- class_count: 36
  name: Trueproxies Context
  property_count: 160
  slug: trueproxies-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.trueproxies.com.
  name: TrueProxies MCP Server
  slug: trueproxies-hosted-mcp-yml
modified: '2026-12-16'
name: TrueProxies
nav: Providers
network: true
overview: 'TrueProxies publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Analytics API, Catalog API, Invoices API, and 6 more. Tagged areas include Proxies, Residential Proxies, ISP Proxies, Mobile Proxies, and Web Scraping.


  The TrueProxies catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TrueProxies'' developer surface includes API reference, authentication, documentation, getting-started guide, pricing, support, FAQ, and 43 more developer resources.'
plans:
- name: TrueProxies Plans Pricing
  plan_count: 9
  slug: trueproxies-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 2
  name: TrueProxies Rate Limits
  slug: trueproxies-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: TrueProxies API Rules
  rule_count: 59
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 9
  slug: trueproxies-rules
score:
  band: strong
  composite: 58.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.95
  coverage:
    artifact_dirs: 37
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 72.3
    developer_ergonomics: 57.6
    discoverability: 85.0
    operational_transparency: 23.8
  previous_composite: 58.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/trueproxies/trueproxies-2026-10-11T131220.png
security:
- kind: authentication
  name: TrueProxies Authentication
  slug: trueproxies-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: TrueProxies Domain Security
  slug: trueproxies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TrueProxies Vulnerability Disclosure
  slug: trueproxies-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: buy-and-pay-invoice
  slug: trueproxies-buy-and-pay-invoice
  url: https://artifacts.apis.io/trueproxies/skills/trueproxies-buy-and-pay-invoice.md
- name: diagnose-proxy-service
  slug: trueproxies-diagnose-proxy-service
  url: https://artifacts.apis.io/trueproxies/skills/trueproxies-diagnose-proxy-service.md
- name: manage-ip-whitelist
  slug: trueproxies-manage-ip-whitelist
  url: https://artifacts.apis.io/trueproxies/skills/trueproxies-manage-ip-whitelist.md
- name: rotate-proxy-password
  slug: trueproxies-rotate-proxy-password
  url: https://artifacts.apis.io/trueproxies/skills/trueproxies-rotate-proxy-password.md
slug: trueproxies
tags:
- Proxies
- Residential Proxies
- ISP Proxies
- Mobile Proxies
- Web Scraping
- Networking
- IPv6
- SOCKS5
- Data Collection
website: https://trueproxies.com/
---
