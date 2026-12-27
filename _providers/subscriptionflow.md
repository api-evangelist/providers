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
  - sandbox
  trial: false
  try_now: false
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
    event_surface_described: verified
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
    pagination_ratio: partial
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
  score: 67.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 69
  human_in_the_loop: 0
  name: SubscriptionFlow Agentic Access
  operation_count: 131
  slug: subscriptionflow-agentic-access
  summary_line: 131 operations · 69 acting
api_count: 4
apis:
- description: 'Remote MCP server for ChatGPT, Claude and any MCP client. Anonymous connections get public product, knowledge-base and contact tools; signed-in connections use OAuth 2.0 with the user role to look up '
  name: SubscriptionFlow MCP Connector
  slug: subscriptionflow-mcp-server
- baseURL: https://{site}.subscriptionflow.com/api/v1
  baseurl_source: declared
  description: The app reads its own customer's entitlements with its account token pair. Same data as the backend **Entitlements** endpoint.
  name: SubscriptionFlow App Entitlements API
  slug: subscriptionflow-app-entitlements-api
- baseURL: https://{site}.subscriptionflow.com/api/v1
  baseurl_source: declared
  description: The app (or the Flutter SDK) reports a store purchase right after the store completes it. The SDK completes the store transaction only after a <code class="status-code status-code-2xx">200</code>.
  name: SubscriptionFlow App Purchases API
  slug: subscriptionflow-app-purchases-api
- baseURL: https://{site}.subscriptionflow.com/api/v1
  baseurl_source: declared
  description: A contact is a person associated with a customer. The contact details include the contact ID, name, email, phone, and status.
  name: SubscriptionFlow Contacts API
  slug: subscriptionflow-contacts-api
- baseURL: https://{site}.subscriptionflow.com/api/v1
  baseurl_source: declared
  description: A credit note is a document that itemizes a customer's credit for products and services. It is generated at the end of a billing cycle, which can be monthly, quarterly, or yearly. The credit note deta
  name: SubscriptionFlow Credit Notes API
  slug: subscriptionflow-creditnotes-api
- baseURL: https://{site}.subscriptionflow.com/api/v1
  baseurl_source: declared
  description: Represents a customer, which can be an individual or organization that subscribes to your products or services. The customer resource associates with **subscriptions**, **card information**, and **bil
  name: SubscriptionFlow Customers API
  slug: subscriptionflow-customers-api
- baseURL: https://{site}.subscriptionflow.com/api/v1
  baseurl_source: declared
  description: Entitlements are the features, quotas and magazine issues a subscription grants. Your application can list what a customer is entitled to, check one feature before letting them use it, and redeem unit
  name: SubscriptionFlow Entitlements API
  slug: subscriptionflow-entitlements-api
- baseURL: https://{site}.subscriptionflow.com/api/v1
  baseurl_source: declared
  description: An invoice is a document that itemizes a customer's charges for products and services. It is generated at the end of a billing cycle, which can be monthly, quarterly, or yearly. The invoice details in
  name: SubscriptionFlow Invoices API
  slug: subscriptionflow-invoices-api
- baseURL: https://{site}.subscriptionflow.com/api/v1
  baseurl_source: declared
  description: A plan-item is a line item that defines the billing details for a product or plan. The plan-item details include the plan-item ID, name, description, category, charge model, accounting account code, l
  name: SubscriptionFlow Plan Price API
  slug: subscriptionflow-planprice-api
- baseURL: https://{site}.subscriptionflow.com/api/v1
  baseurl_source: declared
  description: A plan is a set of billing details for a product. The plan details include the plan ID, name, description, effective start date, effective end date, and status. Plans have line items called **plan-ite
  name: SubscriptionFlow Plans API
  slug: subscriptionflow-plans-api
- baseURL: https://{site}.subscriptionflow.com/api/v1
  baseurl_source: declared
  description: 'A product is a good or service that you sell to your customers. The product details include the product ID, name, type, description, SKU, effective start date, effective end date, and status. Product '
  name: SubscriptionFlow Products API
  slug: subscriptionflow-products-api
- baseURL: https://{site}.subscriptionflow.com/api/v1
  baseurl_source: declared
  description: A SubscriptionFlow subscription connects a customer record to products/services. It describes what the customer has signed up for and how often they're charged for it. The essential components of a su
  name: SubscriptionFlow Subscriptions API
  slug: subscriptionflow-subscriptions-api
- baseURL: https://{site}.subscriptionflow.com/api/v1
  baseurl_source: declared
  description: Issue, reuse, rotate and revoke per-customer account tokens. See **Account Tokens** for the concepts.
  name: SubscriptionFlow Token Management API
  slug: subscriptionflow-token-management-api
- baseURL: https://{site}.subscriptionflow.com/api/v1
  baseurl_source: declared
  description: A transaction is a record of a payment that has been processed for a customer. The transaction details include the transaction ID, name, customer ID, transaction date, status, amount, and payment meth
  name: SubscriptionFlow Transactions API
  slug: subscriptionflow-transactions-api
- baseURL: https://{site}.subscriptionflow.com/api/v1
  baseurl_source: declared
  description: A usage is a record of a customer's usage of a product or service. The usage details include the usage ID, name, customer ID, subscription ID, charge ID, status, quantity, start date, end date, and de
  name: SubscriptionFlow Usages API
  slug: subscriptionflow-usages-api
- baseURL: https://{site}.subscriptionflow.com/api/v1
  baseurl_source: declared
  description: A user is a person who can access your SubscriptionFlow instance. The user details include the user ID, email, first name, last name, role, status, address information, and locale.
  name: SubscriptionFlow Users API
  slug: subscriptionflow-users-api
- baseURL: https://mcp.subscriptionflow.com/mcp
  baseurl_source: declared
  description: A payment method represents a customer's payment information, such as credit cards, bank accounts, or other payment sources. Payment methods are associated with customers and can be used for processin
  name: SubscriptionFlow Payment Method API
  slug: subscriptionflow-payment-method-api
artifact_total: 43
asyncapis:
- description: ''
  name: Subscriptionflow Webhooks
  slug: subscriptionflow-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/subscriptionflow/agentic-access/subscriptionflow-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/subscriptionflow-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/subscriptionflow/rate-limits/subscriptionflow-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/subscriptionflow-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/subscriptionflow/plans/subscriptionflow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/subscriptionflow-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/subscriptionflow/rules/subscriptionflow-rules.yml
  title: ''
  type: Spectral
  url: rules/subscriptionflow-rules.yml
- group: design
  href: https://artifacts.apis.io/subscriptionflow/json-ld/subscriptionflow-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/subscriptionflow-context.jsonld
- group: design
  href: https://artifacts.apis.io/subscriptionflow/vocabulary/subscriptionflow-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/subscriptionflow-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/subscriptionflow/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/subscriptionflow/asyncapi/subscriptionflow-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/subscriptionflow-webhooks.yml
- group: design
  href: https://artifacts.apis.io/subscriptionflow/data-model/subscriptionflow-data-model.yml
  title: ''
  type: DataModel
  url: data-model/subscriptionflow-data-model.yml
- group: design
  href: https://artifacts.apis.io/subscriptionflow/components/subscriptionflow-components.yml
  title: ''
  type: Components
  url: components/subscriptionflow-components.yml
- group: design
  href: https://artifacts.apis.io/subscriptionflow/conventions/subscriptionflow-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/subscriptionflow-conventions.yml
- group: design
  href: https://artifacts.apis.io/subscriptionflow/conventions/subscriptionflow-conventions.yml
  title: ''
  type: Conventions
  url: conventions/subscriptionflow-conventions.yml
- group: start
  href: https://artifacts.apis.io/subscriptionflow/sandbox/subscriptionflow-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/subscriptionflow-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/subscriptionflow/security/subscriptionflow-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/subscriptionflow-trust-center.yml
- group: design
  href: https://artifacts.apis.io/subscriptionflow/lifecycle/subscriptionflow-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/subscriptionflow-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/subscriptionflow/errors/subscriptionflow-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/subscriptionflow-problem-types.yml
- group: design
  href: https://artifacts.apis.io/subscriptionflow/conformance/subscriptionflow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/subscriptionflow-conformance.yml
- group: agent
  href: https://artifacts.apis.io/subscriptionflow/llms/subscriptionflow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/subscriptionflow-llms.txt
- group: build
  href: https://artifacts.apis.io/subscriptionflow/mcp/subscriptionflow-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/subscriptionflow-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/subscriptionflow/mcp/subscriptionflow-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/subscriptionflow-mcp.yml
- group: agent
  href: https://artifacts.apis.io/subscriptionflow/well-known/subscriptionflow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/subscriptionflow-well-known.yml
- group: other
  href: https://artifacts.apis.io/subscriptionflow/hosts/subscriptionflow-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/subscriptionflow-hosts.yml
- group: build
  href: https://artifacts.apis.io/subscriptionflow/integrations/subscriptionflow-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/subscriptionflow-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/subscriptionflow/vendors/subscriptionflow-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/subscriptionflow-vendors.yml
- group: build
  href: https://artifacts.apis.io/subscriptionflow/packages/subscriptionflow-packages.yml
  title: ''
  type: SDKs
  url: packages/subscriptionflow-packages.yml
- group: build
  href: https://artifacts.apis.io/subscriptionflow/packages/subscriptionflow-packages.yml
  title: ''
  type: Packages
  url: packages/subscriptionflow-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://subscriptionflow.com/security
- group: auth
  href: https://artifacts.apis.io/subscriptionflow/scopes/subscriptionflow-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/subscriptionflow-scopes.yml
- group: auth
  href: https://artifacts.apis.io/subscriptionflow/authentication/subscriptionflow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/subscriptionflow-authentication.yml
- group: auth
  href: https://artifacts.apis.io/subscriptionflow/security/subscriptionflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/subscriptionflow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.subscriptionflow.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.subscriptionflow.com/api/documentation/
- group: docs
  title: ''
  type: APIReference
  url: https://www.subscriptionflow.com/api/documentation/
- group: start
  title: ''
  type: GettingStarted
  url: https://support.subscriptionflow.com/hc/en-us/categories/900001259563-Getting-Started
- group: operate
  title: ''
  type: Support
  url: https://support.subscriptionflow.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://subscriptionflow.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.subscriptionflow.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://www.subscriptionflow.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://subscriptionflow.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://subscriptionflow.com/privacypolicy/
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/subscriptionflow/workspace/subscriptionflow/overview
- group: other
  title: ''
  type: Subprocessors
  url: https://www.subscriptionflow.com/subprocessors/
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.subscriptionflow.com/trust/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.subscriptionflow.com/privacypolicy/
created: '2026-12-23'
description: SubscriptionFlow is a subscription management and recurring billing platform for SaaS, eCommerce, publishing, membership and insurance businesses, covering plans and pricing, usage-based and metered billing, invoicing and proration, payments and dunning, entitlements and revenue reporting. Developers integrate through a tenant-scoped REST API (OAuth 2.0 client credentials) with webhooks for subscription, invoice, transaction, payment method and email events, a mobile stores API for App Store and Google Play subscriptions, and a remote MCP connector for ChatGPT, Claude and other MCP clients.
image: https://www.subscriptionflow.com/wp-content/uploads/2022/05/subscriptionflow-logo.png
json_schemas:
- name: ClientPurchaseRequest
  property_count: 4
  slug: subscriptionflow-client-purchase-request
- name: ClientPurchaseResponse
  property_count: 2
  slug: subscriptionflow-client-purchase-response
- name: Customer
  property_count: 3
  slug: subscriptionflow-customer-delete
- name: Customer
  property_count: 1
  slug: subscriptionflow-customer-retrieve
- name: Customer
  property_count: 51
  slug: subscriptionflow-customer
- name: EntitlementsResponse
  property_count: 2
  slug: subscriptionflow-entitlements-response
- name: Invoice
  property_count: 3
  slug: subscriptionflow-invoice-retrieve
- name: IssueTokenRequest
  property_count: 2
  slug: subscriptionflow-issue-token-request
- name: IssuedTokenResponse
  property_count: 2
  slug: subscriptionflow-issued-token-response
- name: Subscription
  property_count: 3
  slug: subscriptionflow-subscription-by-id
- name: Subscription
  property_count: 35
  slug: subscriptionflow-subscription
jsonld:
- class_count: 68
  name: Subscriptionflow Context
  property_count: 209
  slug: subscriptionflow-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.subscriptionflow.com over streamable HTTP requiring OAuth; 9 tools listed.
  name: SubscriptionFlow MCP Connector
  slug: subscriptionflow-mcp-gateway
modified: '2026-12-24'
name: SubscriptionFlow
nav: Providers
network: true
overview: 'SubscriptionFlow publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including App Entitlements API, App Purchases API, Contacts API, and 14 more. Tagged areas include Company, Subscription Management, Recurring Billing, Usage-Based Billing, and Invoicing.


  The SubscriptionFlow catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SubscriptionFlow''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 37 more developer resources.'
plans:
- name: SubscriptionFlow Plans Pricing
  plan_count: 8
  slug: subscriptionflow-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 6
  name: SubscriptionFlow Rate Limits
  slug: subscriptionflow-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: SubscriptionFlow API Rules
  rule_count: 64
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 18
  slug: subscriptionflow-rules
scopes:
- name: SubscriptionFlow Scopes
  scope_count: 7
  slug: subscriptionflow-scopes
  summary_line: 7 scopes · clientCredentials
score:
  band: strong
  composite: 65.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.14
      facet: regulatory
      mean: 19.5
      score: 47.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.45
  coverage:
    artifact_dirs: 29
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 74.0
    developer_ergonomics: 66.9
    discoverability: 80.0
    operational_transparency: 45.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 47.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SubscriptionFlow Authentication
  slug: subscriptionflow-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: SubscriptionFlow Domain Security
  slug: subscriptionflow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: SubscriptionFlow Trust Center
  slug: subscriptionflow-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: subscriptionflow-cancel-or-refund
  slug: subscriptionflow-cancel-or-refund
  url: https://artifacts.apis.io/subscriptionflow/skills/subscriptionflow-cancel-or-refund.md
- name: subscriptionflow-check-and-redeem-entitlement
  slug: subscriptionflow-check-and-redeem-entitlement
  url: https://artifacts.apis.io/subscriptionflow/skills/subscriptionflow-check-and-redeem-entitlement.md
- name: subscriptionflow-create-subscription
  slug: subscriptionflow-create-subscription
  url: https://artifacts.apis.io/subscriptionflow/skills/subscriptionflow-create-subscription.md
- name: subscriptionflow-detect-payment-failure
  slug: subscriptionflow-detect-payment-failure
  url: https://artifacts.apis.io/subscriptionflow/skills/subscriptionflow-detect-payment-failure.md
slug: subscriptionflow
tags:
- Company
- Subscription Management
- Recurring Billing
- Usage-Based Billing
- Invoicing
- Payments
- Entitlements
- Software-as-a-Service
website: https://www.subscriptionflow.com/
---
