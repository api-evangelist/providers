---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Stigg Agentic Access
  operation_count: 13
  slug: stigg-agentic-access
  summary_line: 13 operations · 7 acting
api_count: 2
apis:
- description: Official Node.js / TypeScript SDK for integrating Stigg entitlements, feature flags, and usage-based billing into backend services.
  name: Stigg Node.js SDK
  slug: stigg-node-sdk
- description: Official Python SDK for integrating Stigg entitlements and usage-based billing into Python backend services.
  name: Stigg Python SDK
  slug: stigg-python-sdk
- description: Official Go SDK for integrating Stigg entitlements and usage-based billing into Go backend services.
  name: Stigg Go SDK
  slug: stigg-go-sdk
- description: Official React frontend SDK for rendering pricing tables, entitlement gates, and usage meters in React applications.
  name: Stigg React SDK
  slug: stigg-react-sdk
- baseURL: https://api.stigg.io
  baseurl_source: spec
  description: Coupon retrieval.
  name: Stigg Coupons API
  phrasing_intents:
  - id: CouponsController_getCoupons
    intent: List coupons
    question: Which coupons are available in my environment?
  - id: CouponsController_getCoupon
    intent: Get a coupon
    question: How do I look up one coupon by its ID?
  phrasing_ops: 2
  slug: stigg-coupons-api
- baseURL: https://api.stigg.io
  baseurl_source: spec
  description: Customer provisioning and management.
  name: Stigg Customers API
  phrasing_intents:
  - id: executeGraphQL
    intent: Run a GraphQL query or mutation
    question: Can I run a GraphQL mutation to create a customer?
  - id: CustomerController_provisionCustomer
    intent: Create a customer with a subscription
    question: How do I create a customer and give them a subscription in one step?
  - id: CustomerController_getCustomers
    intent: List customers
    question: Which customers exist in my Stigg environment?
  - id: CustomerController_patchCustomer
    intent: Update a customer
    question: Can I change a customer's email address?
  phrasing_ops: 4
  slug: stigg-customers-api
- baseURL: https://api.stigg.io
  baseurl_source: spec
  description: Subscription lifecycle management.
  name: Stigg Subscriptions API
  phrasing_intents:
  - id: SubscriptionController_provisionSubscription
    intent: Provision a customer's subscription
    question: How do I sign a customer up for a plan?
  - id: SubscriptionController_getSubscriptions
    intent: List a customer's subscriptions
    question: Which subscriptions does a customer have in Stigg?
  - id: SubscriptionController_getSubscription
    intent: Get a subscription
    question: What plan and billing period does a subscription have?
  - id: SubscriptionController_cancelSubscription
    intent: Cancel a subscription
    question: How do I cancel a subscription immediately?
  - id: SubscriptionController_previewSubscription
    intent: Preview a subscription's cost
    question: What would a new subscription cost before I create it?
  phrasing_ops: 5
  slug: stigg-subscriptions-api
- baseURL: https://api.stigg.io
  baseurl_source: spec
  description: Usage reporting and metering.
  name: Stigg Usage API
  phrasing_intents:
  - id: UsageController_reportUsage
    intent: Report metered usage for a feature
    question: How do I report how much a customer used a metered feature?
  - id: EventsController_reportEvent
    intent: Report an event-based usage event
    question: How do I report a usage event for event-based metering?
  phrasing_ops: 2
  slug: stigg-usage-api
artifact_total: 55
collections:
- collection_type: open
  name: Stigg Coupons API
  slug: open-stigg-coupons-api
- collection_type: open
  name: Stigg Coupons Customers API
  slug: open-stigg-customers-api
- collection_type: open
  name: Stigg Coupons Entitlements API
  slug: open-stigg-entitlements-api
- collection_type: open
  name: Stigg Coupons Subscriptions API
  slug: open-stigg-subscriptions-api
- collection_type: open
  name: Stigg Coupons Usage API
  slug: open-stigg-usage-api
- collection_type: open
  name: Stigg API
  slug: open-stigg
common:
- group: other
  href: https://artifacts.apis.io/stigg/capabilities/stigg-capability-edges.yml
  title: Stigg Business Capability Map
  type: CapabilityMap
  url: capabilities/stigg-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/stigg/agentic-access/stigg-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stigg-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/stigg/security/stigg-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/stigg-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/stigg/security/stigg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stigg-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/stigg/authentication/stigg-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stigg-authentication.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/stiggio/skills
- group: company
  title: ''
  type: Website
  url: https://www.stigg.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.stigg.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.stigg.io/getting-started
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/stiggio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getstigg
- group: company
  title: ''
  type: Blog
  url: https://www.stigg.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.stigg.io/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.stigg.io/
- group: other
  title: ''
  type: X
  url: https://twitter.com/getstigg
- group: start
  title: ''
  type: Signup
  url: https://app.stigg.io/
- group: build
  title: ''
  type: Integrations
  url: https://www.stigg.io/partners
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.stigg.io/llms.txt
- group: commercial
  href: https://artifacts.apis.io/stigg/plans/stigg-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stigg-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/stigg/rate-limits/stigg-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stigg-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stigg/finops/stigg-finops.yml
  title: ''
  type: FinOps
  url: finops/stigg-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/stiggio/stigg-agent-sdk-ts
created: '2026-03-27'
description: Stigg is a product-led growth monetization platform providing REST and GraphQL APIs for managing pricing plans, entitlements, usage-based billing, feature flags, and subscription lifecycle. It serves as a monetization control layer for SaaS and AI products, enabling engineering teams to implement flexible pricing, granular access control, and real-time usage metering without rebuilding billing infrastructure from scratch. Stigg is SOC 2 Type II and ISO 27001 certified and delivers 99.99% uptime SLA with multi-region deployment.
examples:
- key_count: 2
  name: Stigg Check Entitlement Example
  slug: stigg-check-entitlement-example
- key_count: 6
  name: Stigg Executegraphql Example
  slug: stigg-executegraphql-example
- key_count: 2
  name: Stigg Provision Customer Example
  slug: stigg-provision-customer-example
- key_count: 2
  name: Stigg Rest Provision Customer Example
  slug: stigg-rest-provision-customer-example
- key_count: 2
  name: Stigg Rest Provision Subscription Example
  slug: stigg-rest-provision-subscription-example
- key_count: 2
  name: Stigg Rest Report Usage Example
  slug: stigg-rest-report-usage-example
finops:
- has_sources: true
  method: derived
  name: Stigg Finops
  primary_unit: throughput upgrade
  service_category: ''
  slug: stigg-finops
  template: false
graphqls:
- description: The Stigg GraphQL API provides full access to customer provisioning, subscription management, entitlement checking, usage reporting, and pricing plan management. Authentication uses the X-API-KEY head
  name: Stigg GraphQL API
  slug: stigg-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stigg.png
json_schemas:
- name: Coupon
  property_count: 10
  slug: stigg-coupon
- name: Stigg Customer
  property_count: 6
  slug: stigg-customer
- name: Stigg Entitlement
  property_count: 5
  slug: stigg-entitlement
- name: GraphQLError
  property_count: 4
  slug: stigg-graphqlerror
- name: GraphQLRequest
  property_count: 3
  slug: stigg-graphqlrequest
- name: GraphQLResponse
  property_count: 2
  slug: stigg-graphqlresponse
- name: Plan
  property_count: 3
  slug: stigg-plan
- name: Subscription
  property_count: 5
  slug: stigg-subscription
- name: UsageMeasurement
  property_count: 8
  slug: stigg-usage-measurement
json_structures:
- name: Stigg Entitlement Structure
  property_count: 0
  slug: stigg-entitlement-structure
- name: Stigg Structure
  property_count: 0
  slug: stigg-structure
jsonld:
- class_count: 35
  name: Stigg Context
  property_count: 0
  slug: stigg-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.stigg.io over HTTP; 2 tools listed.
  name: Stigg MCP Server
  slug: stigg
modified: '2026-06-13'
name: Stigg
nav: Providers
network: true
overview: 'Stigg publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Coupons API, Customers API, Subscriptions API, and 5 more. Tagged areas include FinOps, Pricing, Billing, Entitlements, and Usage-Based Billing.


  The Stigg catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Stigg''s developer surface includes authentication, documentation, getting-started guide, engineering blog, pricing, signup flow, and 16 more developer resources.'
plans:
- name: Stigg Plans Pricing
  plan_count: 9
  slug: stigg-plans-pricing
- name: Stigg Price Estimates
  plan_count: 0
  slug: stigg-price-estimates
random_paper: 22
rate_limits:
- limit_count: 5
  name: Stigg Rate Limits
  slug: stigg-rate-limits
rules:
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: Stigg — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 2
  slug: stigg-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Stigg API Rules
  rule_count: 7
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 2
  slug: stigg-rules
score:
  band: developing
  composite: 45.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.22
  coverage:
    artifact_dirs: 32
    catalog_earned: 62.5
    catalog_earned_first_party: 12.0
    catalog_gap: 52.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 13.6
    contract_quality: 63.7
    developer_ergonomics: 29.5
    discoverability: 66.7
    operational_transparency: 31.0
  previous_composite: 45.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/stigg/stigg-2026-06-20T194550.png
security:
- kind: authentication
  name: Stigg Authentication
  slug: stigg-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Stigg Domain Security
  slug: stigg-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Stigg Trust Center
  slug: stigg-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 11
skills:
- name: stigg-api
  slug: stigg-api
- name: stigg-credits
  slug: stigg-credits
- name: stigg-entitlements
  slug: stigg-entitlements
- name: stigg-mcp
  slug: stigg-mcp
- name: stigg-pricing-expert
  slug: stigg-pricing-expert
- name: stigg-pricing-modeling
  slug: stigg-pricing-modeling
- name: stigg-recipes
  slug: stigg-recipes
- name: stigg-subscriptions
  slug: stigg-subscriptions
- name: stigg-webhooks
  slug: stigg-webhooks
- name: stigg-widgets
  slug: stigg-widgets
- name: stigg
  slug: stigg
slug: stigg
tags:
- FinOps
- Pricing
- Billing
- Entitlements
- Usage-Based Billing
- Feature Flags
- Product-Led Growth
- Subscription
- Software-as-a-Service
- GraphQL
- REST
website: https://www.stigg.io/
---
