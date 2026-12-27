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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 118
  human_in_the_loop: 3
  name: Orb Agentic Access
  operation_count: 204
  slug: orb-billing-agentic-access
  summary_line: 204 operations · 118 acting · 3 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.withorb.com/v1
  baseurl_source: declared
  description: The Alerts API from Orb — 4 operation(s) for alerts.
  name: Orb Alerts API
  slug: orb-billing-alerts-api
- baseURL: https://api.withorb.com/v1
  baseurl_source: declared
  description: The Credits API from Orb — 4 operation(s) for credits.
  name: Orb Credits API
  slug: orb-billing-credits-api
- baseURL: https://api.withorb.com/v1
  baseurl_source: declared
  description: The Events API from Orb — 4 operation(s) for events.
  name: Orb Events API
  slug: orb-billing-events-api
- baseURL: https://api.withorb.com/v1
  baseurl_source: declared
  description: Payloads Orb delivers for accounting sync events. Endpoint configuration, retries and signature verification are covered in the [webhooks guide](https://docs.withorb.com/integrations-and-exports/webho
  name: Orb Accounting sync webhooks API
  slug: orb-billing-accounting-sync-webhooks-api
- baseURL: https://api.withorb.com/v1
  baseurl_source: declared
  description: '[Alerts within Orb](/product-catalog/configuring-alerts) monitor spending, usage, or credit balance and trigger webhooks when a threshold is exceeded. Alerts created through the API can be scoped to e'
  name: Orb Alert API
  slug: orb-billing-alert-api
- baseURL: https://api.withorb.com/v1
  baseurl_source: declared
  description: Payloads Orb delivers for automation events. Endpoint configuration, retries and signature verification are covered in the [webhooks guide](https://docs.withorb.com/integrations-and-exports/webhooks).
  name: Orb Automation webhooks API
  slug: orb-billing-automation-webhooks-api
- baseURL: https://api.withorb.com/v1
  baseurl_source: declared
  description: The Availability API from Orb — 1 operation(s) for availability.
  name: Orb Availability API
  slug: orb-billing-availability-api
- baseURL: https://api.withorb.com/v1
  baseurl_source: declared
  description: A coupon represents a reusable discount configuration that can be applied either as a fixed or percentage amount to an invoice or subscription. Coupons are activated using a redemption code, which app
  name: Orb Coupon API
  slug: orb-billing-coupon-api
- baseURL: https://api.withorb.com/v1
  baseurl_source: declared
  description: The [Credit Ledger Entry resource](/product-catalog/prepurchase) models prepaid credits within Orb.
  name: Orb Credit API
  slug: orb-billing-credit-api
- baseURL: https://api.withorb.com/v1
  baseurl_source: declared
  description: The [Credit Note](/invoicing/credit-notes) resource represents a credit that has been applied to a particular invoice.
  name: Orb Credit note API
  slug: orb-billing-credit-note-api
- baseURL: https://api.withorb.com/v1
  baseurl_source: declared
  description: A customer is a buyer of your products, and the other party to the billing relationship. In Orb, customers are assigned system generated identifiers automatically, but it's often desirable to have the
  name: Orb Customer API
  slug: orb-billing-customer-api
- baseURL: https://api.withorb.com/v1
  baseurl_source: declared
  description: Payloads Orb delivers for customer events. Endpoint configuration, retries and signature verification are covered in the [webhooks guide](https://docs.withorb.com/integrations-and-exports/webhooks).
  name: Orb Customer webhooks API
  slug: orb-billing-customer-webhooks-api
- baseURL: https://api.withorb.com/v1
  baseurl_source: declared
  description: The Dimensional Price Group API from Orb — 4 operation(s) for dimensional price group.
  name: Orb Dimensional Price Group API
  slug: orb-billing-dimensional-price-group-api
- baseURL: https://api.withorb.com/v1
  baseurl_source: declared
  description: Payloads Orb delivers for dunning events. Endpoint configuration, retries and signature verification are covered in the [webhooks guide](https://docs.withorb.com/integrations-and-exports/webhooks).
  name: Orb Dunning webhooks API
  slug: orb-billing-dunning-webhooks-api
- baseURL: https://api.withorb.com/v1
  baseurl_source: declared
  description: The [Event](/core-concepts#event) resource represents a usage event that has been created for a customer. Events are the core of Orb's usage-based billing model, and are used to calculate the usage ch
  name: Orb Event API
  slug: orb-billing-event-api
- baseURL: https://api.withorb.com/v1
  baseurl_source: declared
  description: Payloads Orb delivers for invoice & credit note events. Endpoint configuration, retries and signature verification are covered in the [webhooks guide](https://docs.withorb.com/integrations-and-exports
  name: Orb Invoice and credit note webhooks API
  slug: orb-billing-invoice-and-credit-note-webhooks-api
- baseURL: https://api.withorb.com/v1
  baseurl_source: declared
  description: An [`Invoice`](/core-concepts#invoice) is a fundamental billing entity, representing the request for payment for a single subscription. This includes a set of line items, which correspond to prices in
  name: Orb Invoice API
  slug: orb-billing-invoice-api
- baseURL: https://api.withorb.com/v1
  baseurl_source: declared
  description: The Item resource represents a sellable product or good. Items are associated with all line items, billable metrics, and prices and are used for defining external sync behavior for invoices and tax ca
  name: Orb Item API
  slug: orb-billing-item-api
- baseURL: https://api.withorb.com/v1
  baseurl_source: declared
  description: The License API from Orb — 7 operation(s) for license.
  name: Orb License API
  slug: orb-billing-license-api
- baseURL: https://api.withorb.com/v1
  baseurl_source: declared
  description: The LicenseType resource represents a type of license that can be assigned to users. License types are used during billing by grouping metrics on the configured grouping key.
  name: Orb License Type API
  slug: orb-billing-licensetype-api
- baseURL: https://api.withorb.com/v1
  baseurl_source: declared
  description: The Metric resource represents a calculation of a quantity based on events. Metrics are defined by the query that transforms raw usage events into meaningful values for your customers.
  name: Orb Metric API
  slug: orb-billing-metric-api
- baseURL: https://api.withorb.com/v1
  baseurl_source: declared
  description: Payloads Orb delivers for payment method events. Endpoint configuration, retries and signature verification are covered in the [webhooks guide](https://docs.withorb.com/integrations-and-exports/webhoo
  name: Orb Payment method webhooks API
  slug: orb-billing-payment-method-webhooks-api
- baseURL: https://api.withorb.com/v1
  baseurl_source: declared
  description: The [Plan](/core-concepts#plan-and-price) resource represents a plan that can be subscribed to by a customer. Plans define the billing behavior of the subscription. You can see more about how to confi
  name: Orb Plan API
  slug: orb-billing-plan-api
- baseURL: https://api.withorb.com/v1
  baseurl_source: declared
  description: Payloads Orb delivers for plan events. Endpoint configuration, retries and signature verification are covered in the [webhooks guide](https://docs.withorb.com/integrations-and-exports/webhooks).
  name: Orb Plan webhooks API
  slug: orb-billing-plan-webhooks-api
- baseURL: https://api.withorb.com/v1
  baseurl_source: declared
  description: Payloads Orb delivers for price & billable metric events. Endpoint configuration, retries and signature verification are covered in the [webhooks guide](https://docs.withorb.com/integrations-and-expor
  name: Orb Price and billable metric webhooks API
  slug: orb-billing-price-and-billable-metric-webhooks-api
- baseURL: https://api.withorb.com/v1
  baseurl_source: declared
  description: The Price resource represents a price that can be billed on a subscription, resulting in a charge on an invoice in the form of an invoice line item. Prices take a quantity and determine an amount to b
  name: Orb Price API
  slug: orb-billing-price-api
- baseURL: https://api.withorb.com/v1
  baseurl_source: declared
  description: The Price Interval resource represents a period of time for which a price will bill on a subscription. A subscription’s price intervals define its billing behavior.
  name: Orb Price interval API
  slug: orb-billing-price-interval-api
- baseURL: https://api.withorb.com/v1
  baseurl_source: declared
  description: 'A [subscription](/core-concepts#subscription) represents the purchase of a plan by a customer. By default, subscriptions begin on the day that they''re created and renew automatically for each billing '
  name: Orb Subscription API
  slug: orb-billing-subscription-api
- baseURL: https://api.withorb.com/v1
  baseurl_source: declared
  description: The Subscription Change API from Orb — 4 operation(s) for subscription change.
  name: Orb Subscription Change API
  slug: orb-billing-subscription-change-api
- baseURL: https://api.withorb.com/v1
  baseurl_source: declared
  description: Payloads Orb delivers for subscription events. Endpoint configuration, retries and signature verification are covered in the [webhooks guide](https://docs.withorb.com/integrations-and-exports/webhooks
  name: Orb Subscription webhooks API
  slug: orb-billing-subscription-webhooks-api
- baseURL: https://api.withorb.com/v1
  baseurl_source: declared
  description: Payloads Orb delivers for system events. Endpoint configuration, retries and signature verification are covered in the [webhooks guide](https://docs.withorb.com/integrations-and-exports/webhooks).
  name: Orb System webhooks API
  slug: orb-billing-system-webhooks-api
- baseURL: https://api.withorb.com/v1
  baseurl_source: declared
  description: A webhook endpoint is an HTTPS URL that Orb sends [webhook events](/integrations-and-exports/webhooks) to.
  name: Orb Webhook endpoint API
  slug: orb-billing-webhook-endpoint-api
- baseURL: https://api.withorb.com/v1
  baseurl_source: declared
  description: The Coupons API from Orb, for coupons.
  name: Orb Coupons API
  slug: orb-billing-coupons-api
- baseURL: https://api.withorb.com/v1
  baseurl_source: declared
  description: The Customers API from Orb, for customers.
  name: Orb Customers API
  slug: orb-billing-customers-api
- baseURL: https://api.withorb.com/v1
  baseurl_source: declared
  description: The Invoices API from Orb, for invoices.
  name: Orb Invoices API
  slug: orb-billing-invoices-api
- baseURL: https://api.withorb.com/v1
  baseurl_source: declared
  description: The Items API from Orb, for items.
  name: Orb Items API
  slug: orb-billing-items-api
- baseURL: https://api.withorb.com/v1
  baseurl_source: declared
  description: The Metrics API from Orb, for metrics.
  name: Orb Metrics API
  slug: orb-billing-metrics-api
- baseURL: https://api.withorb.com/v1
  baseurl_source: declared
  description: The Plans API from Orb, for plans.
  name: Orb Plans API
  slug: orb-billing-plans-api
- baseURL: https://api.withorb.com/v1
  baseurl_source: declared
  description: The Prices API from Orb, for prices.
  name: Orb Prices API
  slug: orb-billing-prices-api
- baseURL: https://api.withorb.com/v1
  baseurl_source: declared
  description: The Subscriptions API from Orb, for subscriptions.
  name: Orb Subscriptions API
  slug: orb-billing-subscriptions-api
artifact_total: 68
collections:
- collection_type: open
  name: Orb Alerts API
  slug: open-orb-billing-alerts-api
- collection_type: open
  name: Orb Alerts Coupons API
  slug: open-orb-billing-coupons-api
- collection_type: open
  name: Orb Alerts Credits API
  slug: open-orb-billing-credits-api
- collection_type: open
  name: Orb Alerts Customers API
  slug: open-orb-billing-customers-api
- collection_type: open
  name: Orb Alerts Events API
  slug: open-orb-billing-events-api
- collection_type: open
  name: Orb Alerts Invoices API
  slug: open-orb-billing-invoices-api
- collection_type: open
  name: Orb Alerts Items API
  slug: open-orb-billing-items-api
- collection_type: open
  name: Orb Alerts Metrics API
  slug: open-orb-billing-metrics-api
- collection_type: open
  name: Orb Alerts Plans API
  slug: open-orb-billing-plans-api
- collection_type: open
  name: Orb Alerts Prices API
  slug: open-orb-billing-prices-api
- collection_type: open
  name: Orb Alerts Subscriptions API
  slug: open-orb-billing-subscriptions-api
- collection_type: open
  name: Orb API
  slug: open-orb-billing
common:
- group: agent
  href: https://artifacts.apis.io/orb-billing/well-known/orb-billing-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/orb-billing-well-known.yml
- group: design
  href: https://artifacts.apis.io/orb-billing/rules/orb-billing-rules.yml
  title: ''
  type: Spectral
  url: rules/orb-billing-rules.yml
- group: agent
  href: https://artifacts.apis.io/orb-billing/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/orb-billing/data-model/orb-billing-data-model.yml
  title: ''
  type: DataModel
  url: data-model/orb-billing-data-model.yml
- group: design
  href: https://artifacts.apis.io/orb-billing/components/orb-billing-components.yml
  title: ''
  type: Components
  url: components/orb-billing-components.yml
- group: operate
  href: https://artifacts.apis.io/orb-billing/changelog/orb-billing-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/orb-billing-changelog.yml
- group: design
  href: https://artifacts.apis.io/orb-billing/conventions/orb-billing-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/orb-billing-conventions.yml
- group: design
  href: https://artifacts.apis.io/orb-billing/conventions/orb-billing-conventions.yml
  title: ''
  type: Conventions
  url: conventions/orb-billing-conventions.yml
- group: start
  href: https://artifacts.apis.io/orb-billing/sandbox/orb-billing-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/orb-billing-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.withorb.com/
- group: operate
  href: https://artifacts.apis.io/orb-billing/lifecycle/orb-billing-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/orb-billing-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/orb-billing/lifecycle/orb-billing-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/orb-billing-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/orb-billing/errors/orb-billing-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/orb-billing-problem-types.yml
- group: design
  href: https://artifacts.apis.io/orb-billing/conformance/orb-billing-conformance.yml
  title: ''
  type: Conformance
  url: conformance/orb-billing-conformance.yml
- group: other
  href: https://artifacts.apis.io/orb-billing/overlays/orb-billing-alerts-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/orb-billing-alerts-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/orb-billing/llms/orb-billing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orb-billing-llms.txt
- group: other
  href: https://artifacts.apis.io/orb-billing/a2a/orb-billing-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/orb-billing-a2a.yml
- group: build
  href: https://artifacts.apis.io/orb-billing/mcp/orb-billing-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/orb-billing-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/orb-billing/mcp/orb-billing-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/orb-billing-mcp.yml
- group: other
  href: https://artifacts.apis.io/orb-billing/hosts/orb-billing-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orb-billing-hosts.yml
- group: build
  href: https://artifacts.apis.io/orb-billing/integrations/orb-billing-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/orb-billing-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/orb-billing/vendors/orb-billing-vendors.yml
  title: ''
  type: Vendors
  url: vendors/orb-billing-vendors.yml
- group: build
  href: https://artifacts.apis.io/orb-billing/packages/orb-billing-packages.yml
  title: ''
  type: SDKs
  url: packages/orb-billing-packages.yml
- group: build
  href: https://artifacts.apis.io/orb-billing/packages/orb-billing-packages.yml
  title: ''
  type: Packages
  url: packages/orb-billing-packages.yml
- group: company
  title: ''
  type: Blog
  url: https://www.withorb.com/blog
- group: other
  href: https://artifacts.apis.io/orb-billing/capabilities/orb-billing-capability-edges.yml
  title: Orb Business Capability Map
  type: CapabilityMap
  url: capabilities/orb-billing-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/orb-billing/agentic-access/orb-billing-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/orb-billing-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/orb-billing/security/orb-billing-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/orb-billing-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/orb-billing/security/orb-billing-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/orb-billing-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/orb-billing/security/orb-billing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orb-billing-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/orb-billing/authentication/orb-billing-authentication.yml
  title: ''
  type: Authentication
  url: authentication/orb-billing-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/orbcorp
- group: company
  title: ''
  type: Website
  url: https://www.withorb.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.withorb.com
- group: commercial
  href: https://artifacts.apis.io/orb-billing/plans/orb-billing-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/orb-billing-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/orb-billing/rate-limits/orb-billing-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/orb-billing-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/orb-billing/finops/orb-billing-finops.yml
  title: ''
  type: FinOps
  url: finops/orb-billing-finops.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.withorb.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.withorb.com/quickstart
- group: operate
  title: ''
  type: Support
  url: https://support.withorb.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.withorb.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.withorb.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.withorb.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.withorb.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.withorb.com
- group: auth
  title: ''
  type: Security
  url: https://www.withorb.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.withorb.com/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://changelog.withorb.com
- group: build
  title: ''
  type: Postman
  url: https://docs.withorb.com/essentials/postman
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.withorb.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.withorb.com/.well-known/skills/index.json
created: '2026-06-20'
description: 'Orb (Orb, Inc., withorb.com) calls itself "the revenue design company": a usage-based billing and metering platform that helps modern software companies design, execute, and operate revenue and adapt pricing as products, usage, and costs evolve. The Orb REST API at api.withorb.com ingests metered events, models customers, plans, prices, and items, runs subscriptions, and automates invoicing, prepaid credit ledgers, coupons, alerts, and webhooks for revenue teams.'
finops:
- has_sources: true
  method: generated
  name: Orb Finops
  primary_unit: ''
  service_category: Billing and Revenue Operations
  slug: orb-billing-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/orb-billing.png
layout: provider
mcp_servers:
- description: Orb's hosted Model Context Protocol server. Exposes 100+ Orb API operations as tools (customers, subscriptions, plans and prices, billable metrics, invoices, credits, alerts, licenses, event search, p
  name: Orb MCP server
  slug: orb-mcp-server
modified: '2026-11-11'
name: Orb
nav: Providers
network: true
overview: 'Orb publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 40 APIs, including Alerts API, Credits API, Events API, and 37 more. Tagged areas include Billing, Usage-Based Billing, Metering, Subscription, and Invoicing.


  The Orb catalog on APIs.io includes 1 Spectral governance ruleset.


  Orb''s developer surface includes changelog, sandbox, engineering blog, authentication, documentation, API reference, getting-started guide, and 44 more developer resources.'
plans:
- name: Orb Plans Pricing
  plan_count: 3
  slug: orb-billing-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 16
  name: Orb Rate Limits
  slug: orb-billing-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Orb API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: orb-billing-rules
score:
  band: strong
  composite: 66.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 62.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.14
  coverage:
    artifact_dirs: 35
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 31.8
    contract_quality: 66.7
    developer_ergonomics: 66.9
    discoverability: 76.7
    operational_transparency: 64.3
  previous_composite: 66.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 67.5
      total: 40
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/orb-billing/orb-billing-2026-06-20T191155.png
security:
- kind: authentication
  name: Orb Authentication
  slug: orb-billing-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Orb Domain Security
  slug: orb-billing-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Orb Vulnerability Disclosure
  slug: orb-billing-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Orb Trust Center
  slug: orb-billing-trust-center
  summary_line: SOC 2
skill_count: 6
skills:
- name: change-a-subscription-plan
  slug: orb-billing-change-a-subscription-plan
  url: https://artifacts.apis.io/orb-billing/skills/orb-billing-change-a-subscription-plan.md
- name: debug-usage-and-events
  slug: orb-billing-debug-usage-and-events
  url: https://artifacts.apis.io/orb-billing/skills/orb-billing-debug-usage-and-events.md
- name: grant-and-track-prepaid-credits
  slug: orb-billing-grant-and-track-prepaid-credits
  url: https://artifacts.apis.io/orb-billing/skills/orb-billing-grant-and-track-prepaid-credits.md
- name: investigate-a-customer-bill
  slug: orb-billing-investigate-a-customer-bill
  url: https://artifacts.apis.io/orb-billing/skills/orb-billing-investigate-a-customer-bill.md
- name: issue-and-collect-an-invoice
  slug: orb-billing-issue-and-collect-an-invoice
  url: https://artifacts.apis.io/orb-billing/skills/orb-billing-issue-and-collect-an-invoice.md
- name: model-a-price-change
  slug: orb-billing-model-a-price-change
  url: https://artifacts.apis.io/orb-billing/skills/orb-billing-model-a-price-change.md
slug: orb-billing
tags:
- Billing
- Usage-Based Billing
- Metering
- Subscription
- Invoicing
- FinOps
- Pricing
- Revenue
website: https://www.withorb.com
---
