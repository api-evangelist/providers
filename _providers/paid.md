---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.agentpaid.io/api/v1
  baseurl_source: contract
  description: The agents API from Paid — 3 operation(s) for agents.
  name: Paid Agents API
  phrasing_intents:
  - id: list
    intent: List agent products
    question: Which agent products exist in my account?
  - id: create
    intent: Create an agent product
    question: How do I create an agent product?
  - id: get
    intent: Get an agent product
    question: How do I look up an agent product by ID?
  - id: update
    intent: Update an agent product
    question: How do I deactivate an agent product?
  - id: delete
    intent: Delete an agent product
    question: How do I delete an agent product?
  - id: get-by-external-id
    intent: Get an agent product by external ID
    question: How do I find an agent product using my own ID?
  - id: update-by-external-id
    intent: Update an agent product by external ID
    question: How do I deactivate an agent product by external ID?
  - id: delete-by-external-id
    intent: Delete an agent product by external ID
    question: How do I delete an agent product by external ID?
  phrasing_ops: 8
  slug: paid-agents-api
- baseURL: https://api.agentpaid.io/api/v2
  baseurl_source: declared
  description: The analyticsExperimental API from Paid — 3 operation(s) for analyticsexperimental.
  name: Paid Analytics Experimental API
  phrasing_intents:
  - id: execute-analytics-query
    intent: Run a SQL query against analytics data
    question: How do I run a ClickHouse SELECT against my analytics views?
  - id: get-analytics-schema
    intent: List analytics views and columns
    question: Which analytics views and columns can I query?
  - id: get-signals-metadata
    intent: Discover JSON paths in signal data
    question: What JSON keys are inside my signals' data payloads?
  phrasing_ops: 3
  slug: paid-analyticsexperimental-api
- baseURL: https://api.agentpaid.io/api/v2
  baseurl_source: declared
  description: The checkouts API from Paid — 2 operation(s) for checkouts.
  name: Paid Checkouts API
  phrasing_intents:
  - id: list-checkouts
    intent: List checkout links
    question: Which checkout links have I created for my organization?
  - id: create-checkout
    intent: Create a checkout link
    question: How do I generate a checkout link for a customer to buy my products?
  - id: get-checkout
    intent: Get a checkout link
    question: What products and settings does a specific checkout link have?
  - id: archive-checkout
    intent: Archive a checkout link
    question: How do I delete a checkout link I no longer need?
  phrasing_ops: 4
  slug: paid-checkouts-api
- baseURL: https://api.agentpaid.io/api/v1
  baseurl_source: contract
  description: The contacts API from Paid — 5 operation(s) for contacts.
  name: Paid Contacts API
  phrasing_intents:
  - id: list
    intent: List contacts
    question: Who are my contacts?
  - id: create
    intent: Create a contact
    question: How do I add a new customer contact to Paid?
  - id: get
    intent: Get a contact by ID
    question: What details are stored for a contact with a given ID?
  - id: delete
    intent: Delete a contact by ID
    question: How do I remove a contact using its internal contact ID?
  - id: get-by-external-id
    intent: Get a contact by external ID
    question: Can I look up a contact using my own external ID?
  - id: delete-by-external-id
    intent: Delete a contact by external ID
    question: How do I delete a contact using my own external ID?
  - id: update-contact-by-external-id
    intent: Update a contact by external ID
    question: How do I change a contact's details using my own external ID?
  - id: list-contacts
    intent: List contacts (legacy endpoint)
    question: Is there an older list-contacts endpoint that returns contacts for my org?
  phrasing_ops: 12
  slug: paid-contacts-api
- baseURL: https://api.agentpaid.io/api/v2
  baseurl_source: declared
  description: The costs API from Paid — 1 operation(s) for costs.
  name: Paid Costs API
  phrasing_intents:
  - id: create-costs
    intent: Submit cost or usage data in bulk
    question: How do I send pre-computed costs for a batch of usage?
  phrasing_ops: 1
  slug: paid-costs-api
- baseURL: https://api.agentpaid.io/api/v2
  baseurl_source: declared
  description: The credits API from Paid — 2 operation(s) for credits.
  name: Paid Credits API
  phrasing_intents:
  - id: list-credit-currencies
    intent: List credit currencies
    question: Which credit currencies does my organization have?
  - id: create-credit-currency
    intent: Create a credit currency
    question: How do I add a new credit currency to my organization?
  - id: update-credit-currency-by-id
    intent: Archive or rename a credit currency
    question: Can I archive a credit currency I no longer use?
  phrasing_ops: 3
  slug: paid-credits-api
- baseURL: https://api.agentpaid.io/api/v2
  baseurl_source: declared
  description: The customer-groups API from Paid — 3 operation(s) for customer-groups.
  name: Paid Customer Groups API
  phrasing_intents:
  - id: list-customer-groups
    intent: List customer groups
    question: Which customer groups exist in my organization?
  - id: create-customer-group
    intent: Create a customer group
    question: How do I group customers together for pricing or messaging?
  - id: get-customer-group
    intent: Get a customer group
    question: What customers are in a particular group?
  - id: delete-customer-group
    intent: Delete a customer group
    question: What happens to customers when I delete their group?
  - id: update-customer-group
    intent: Rename or redescribe a customer group
    question: Can I rename an existing customer group?
  - id: create-customer-group-members
    intent: Add customers to a group
    question: Can I add customers to a group without removing the existing members?
  - id: update-customer-group-members
    intent: Replace a group's membership
    question: How do I make a group's membership exactly the list I provide?
  - id: delete-customer-group-members
    intent: Remove customers from a group
    question: How do I take customers out of a group I created?
  phrasing_ops: 8
  slug: paid-customer-groups-api
- baseURL: https://api.agentpaid.io/api/v2
  baseurl_source: declared
  description: The customer-portals API from Paid — 1 operation(s) for customer-portals.
  name: Paid Customer Portals API
  phrasing_intents:
  - id: create-customer-portal
    intent: Create a customer portal session
    question: How do I give a customer a link to their customer portal?
  phrasing_ops: 1
  slug: paid-customer-portals-api
- baseURL: https://api.agentpaid.io/api/v1
  baseurl_source: contract
  description: The customers API from Paid — 22 operation(s) for customers.
  name: Paid Customers API
  phrasing_intents:
  - id: list
    intent: List customers
    question: How do I see all my customers?
  - id: create
    intent: Create a customer
    question: How do I add a new customer to my account?
  - id: get
    intent: Get a customer
    question: What details are stored for one customer?
  - id: update
    intent: Update a customer
    question: How do I change a customer's phone number or website?
  - id: delete
    intent: Delete a customer
    question: How do I remove a customer from my account?
  - id: check-entitlement
    intent: Check a customer's entitlement for an event
    question: Does a customer have credits available for a given event?
  - id: get-entitlements
    intent: List a customer's credit bundles
    question: What credit bundles does a customer have?
  - id: get-by-external-id
    intent: Get a customer by external ID
    question: How do I find a customer using my own external ID?
  phrasing_ops: 33
  slug: paid-customers-api
- baseURL: https://api.agentpaid.io/api/v2
  baseurl_source: declared
  description: The customViewsExperimental API from Paid — 6 operation(s) for customviewsexperimental.
  name: Paid Custom Views Experimental API
  phrasing_intents:
  - id: list-custom-views
    intent: List custom views
    question: Which custom views have I saved?
  - id: create-custom-view
    intent: Create a custom view
    question: How do I save a dashboard as a custom view?
  - id: publish-custom-view
    intent: Publish a custom view
    question: How do I make a custom view live?
  - id: update-custom-view-period
    intent: Change a custom view's date range
    question: How do I change the default date range on a custom view?
  - id: get-custom-view
    intent: Get a custom view's render bundle
    question: Where do I get the HTML render bundle for a custom view?
  - id: update-custom-view
    intent: Update a custom view
    question: How do I rename a custom view or change its queries?
  - id: get-custom-view-data
    intent: Fetch a custom view's data
    question: How do I run a custom view's queries for a specific customer?
  - id: get-custom-view-embed-token
    intent: Get an embed token for a custom view
    question: How do I embed a custom view in my app?
  phrasing_ops: 8
  slug: paid-customviewsexperimental-api
- baseURL: https://api.agentpaid.io/api/v2
  baseurl_source: declared
  description: The invoices API from Paid — 3 operation(s) for invoices.
  name: Paid Invoices API
  phrasing_intents:
  - id: list-invoices
    intent: List invoices
    question: Which invoices has my organization issued?
  - id: get-invoice-by-id
    intent: Get an invoice
    question: What are the details of one invoice?
  - id: update-invoice-by-id
    intent: Update an invoice
    question: Can I change the metadata on an invoice?
  - id: get-invoice-lines
    intent: List the lines on an invoice
    question: What line items make up an invoice?
  phrasing_ops: 4
  slug: paid-invoices-api
- baseURL: https://api.agentpaid.io/api/v1
  baseurl_source: contract
  description: The orders API from Paid — 14 operation(s) for orders.
  name: Paid Orders API
  phrasing_intents:
  - id: list
    intent: List an organization's orders
    question: Which subscription and billing orders has my organization?
  - id: create
    intent: Create an order for a customer
    question: How do I create an order for a customer with a billing contact?
  - id: get
    intent: Get an order
    question: What are the details of a specific order?
  - id: delete
    intent: Delete an order
    question: How do I delete an order?
  - id: activate
    intent: Activate an order
    question: How do I activate a draft order?
  - id: activate-and-pay
    intent: Activate and pay for an order
    question: Can I activate an order and charge the customer in one step?
  - id: cancel-renewal
    intent: Cancel an order's renewal
    question: How do I stop an order from renewing automatically?
  - id: schedule-plan-change
    intent: Change an order's plan with proration
    question: Can I upgrade or downgrade a customer's plan and have proration applied?
  phrasing_ops: 19
  slug: paid-orders-api
- baseURL: https://api.agentpaid.io/api/v1
  baseurl_source: contract
  description: The orders > lines API from Paid — 1 operation(s) for orders > lines.
  name: Paid orders > lines API
  phrasing_intents:
  - id: update
    intent: Update the lines of an order
    question: How do I change the items on an order?
  phrasing_ops: 1
  slug: paid-orders-lines-api
- baseURL: https://api.agentpaid.io/api/v1
  baseurl_source: contract
  description: The plans API from Paid — 12 operation(s) for plans.
  name: Paid Plans API
  phrasing_intents:
  - id: get-current
    intent: Get a customer's current plan
    question: Which plan is a customer subscribed to right now?
  - id: get-by-id
    intent: Get a plan by ID
    question: What are the details of a plan with a given plan ID?
  - id: get-usage
    intent: Get usage summaries for a plan and customer
    question: How much has a customer used a plan over a time range?
  - id: subscribe
    intent: Subscribe a customer to a plan
    question: How do I sign a customer up for a plan?
  - id: unsubscribe
    intent: Unsubscribe a customer from a plan
    question: How do I cancel a customer's plan renewal?
  - id: upgrade
    intent: Upgrade a customer to a new plan
    question: How do I upgrade a customer from one plan to another with proration?
  - id: get-group-by-id
    intent: Get a plan group by ID
    question: What plans are in a plan group?
  - id: get-group-plans
    intent: List the plans in a plan group
    question: Which plans belong to a plan group?
  phrasing_ops: 15
  slug: paid-plans-api
- baseURL: https://api.agentpaid.io/api/v2
  baseurl_source: declared
  description: The pricing API from Paid — 2 operation(s) for pricing.
  name: Paid Pricing API
  phrasing_intents:
  - id: list-pricing
    intent: List pricing for a product
    question: What does each attribute of a product cost?
  - id: get-pricing
    intent: Get pricing for a product attribute
    question: How much does a specific product attribute cost?
  - id: update-pricing
    intent: Update pricing for a product attribute
    question: How do I change the price of an existing product attribute?
  phrasing_ops: 3
  slug: paid-pricing-api
- baseURL: https://api.agentpaid.io/api/v1
  baseurl_source: contract
  description: The products API from Paid — 5 operation(s) for products.
  name: Paid Products API
  phrasing_intents:
  - id: list
    intent: List products
    question: What products are available?
  - id: create
    intent: Create a product (v1)
    question: How do I create a new product with the v1 API?
  - id: get
    intent: Get a product (v1)
    question: How do I fetch one product by ID with the v1 API?
  - id: update
    intent: Update a product (v1)
    question: How do I deactivate a product with the v1 API?
  - id: delete
    intent: Delete a product (v1)
    question: How do I delete a product with the v1 API?
  - id: get-by-external-id
    intent: Get a product by external ID (v1)
    question: How do I look up a product by its external ID with the v1 API?
  - id: update-by-external-id
    intent: Update a product by external ID (v1)
    question: How do I change a product's name using its external ID in v1?
  - id: delete-by-external-id
    intent: Delete a product by external ID (v1)
    question: How do I delete a product by its external ID with the v1 API?
  phrasing_ops: 12
  slug: paid-products-api
- baseURL: https://api.agentpaid.io/api/v2
  baseurl_source: declared
  description: The signals API from Paid — 1 operation(s) for signals.
  name: Paid Signals API
  phrasing_intents:
  - id: create-signals
    intent: Record usage events in bulk
    question: How do I send usage events for many customers in one request?
  phrasing_ops: 1
  slug: paid-signals-api
- baseURL: https://api.agentpaid.io/api/v1
  baseurl_source: contract
  description: The traces API from Paid — 1 operation(s) for traces.
  name: Paid Traces API
  phrasing_intents:
  - id: get-traces
    intent: List cost traces for an organization
    question: Which cost traces has my organization recorded?
  phrasing_ops: 1
  slug: paid-traces-api
- baseURL: https://api.agentpaid.io/api/v1
  baseurl_source: contract
  description: The usage API from Paid — 3 operation(s) for usage.
  name: Paid Usage API
  phrasing_intents:
  - id: record-bulk
    intent: Record usage signals (legacy)
    question: How do I send usage signals for metered billing with the older bulk endpoint?
  - id: usage-record-bulk-v-2
    intent: Record usage signals in bulk (v2)
    question: Can I send usage signals in bulk with the newer v2 endpoint?
  - id: check-usage
    intent: Check whether a customer is allowed to use a product
    question: Can I check if a customer is allowed to use a product before billing them?
  phrasing_ops: 3
  slug: paid-usage-api
- baseURL: https://api.agentpaid.io/api/v2
  baseurl_source: declared
  description: The value-models API from Paid — 4 operation(s) for value-models.
  name: Paid Value Models API
  phrasing_intents:
  - id: get-current-value-model
    intent: Get the active value model
    question: Which value model is currently active for my organization?
  - id: update-value-model
    intent: Upload a new value model version
    question: How do I upload a new value model version with formulas and signals?
  - id: list-value-model-versions
    intent: List value model version history
    question: What value model versions have been uploaded over time?
  - id: get-value-model-version
    intent: Get a historical value model version
    question: Can I read the full content of an older value model version?
  - id: refresh-value-model-backfill
    intent: Recalculate all ClickHouse rows against the current model
    question: How do I force a recalculation of every row in ClickHouse using the current value model?
  phrasing_ops: 5
  slug: paid-value-models-api
- baseURL: https://api.agentpaid.io/api/v2
  baseurl_source: declared
  description: The value-receipts API from Paid — 9 operation(s) for value-receipts.
  name: Paid Value Receipts API
  phrasing_intents:
  - id: sync-value-receipt
    intent: Find or create a value receipt
    question: How do I get a value receipt for a customer's order over a date range?
  - id: list-value-receipts
    intent: List value receipts
    question: Which value receipts exist for a customer?
  - id: get-value-receipt-by-id
    intent: Get a value receipt
    question: What is the status of a value receipt?
  - id: refresh-value-receipt
    intent: Re-populate a draft value receipt
    question: How do I update a draft value receipt with current data?
  - id: seal-value-receipt
    intent: Seal a value receipt
    question: How do I post a value receipt so it can't be changed?
  - id: archive-value-receipt
    intent: Archive a value receipt
    question: How do I hide a value receipt from the list?
  - id: unarchive-value-receipt
    intent: Restore an archived value receipt
    question: How do I bring back an archived value receipt?
  - id: publish-value-receipt
    intent: Make a value receipt public
    question: How do I share a value receipt with a customer?
  phrasing_ops: 9
  slug: paid-value-receipts-api
- baseURL: https://api.agentpaid.io/api/v2
  baseurl_source: declared
  description: The webhooks API from Paid — 4 operation(s) for webhooks.
  name: Paid Webhooks API
  phrasing_intents:
  - id: list-webhooks
    intent: List customer-facing webhooks
    question: Which customer billing webhooks are configured for my organization?
  - id: update-webhook
    intent: Enable, disable or reconfigure a webhook
    question: How do I point an existing webhook at a new destination URL?
  - id: test-webhook
    intent: Send a test webhook to a destination
    question: How do I check that my webhook destination is receiving events?
  - id: rotate-webhook-secret
    intent: Rotate the organization's webhook signing secret
    question: How do I rotate the HMAC signing secret used by all my webhooks?
  phrasing_ops: 4
  slug: paid-webhooks-api
artifact_total: 53
asyncapis:
- description: ''
  name: Paid Webhooks
  slug: paid-webhooks
collections:
- collection_type: open
  name: API Reference agents API
  slug: open-paid-agents-api
- collection_type: open
  name: API Reference agents analyticsExperimental API
  slug: open-paid-analyticsexperimental-api
- collection_type: open
  name: API Reference agents checkouts API
  slug: open-paid-checkouts-api
- collection_type: open
  name: API Reference agents contacts API
  slug: open-paid-contacts-api
- collection_type: open
  name: API Reference agents costs API
  slug: open-paid-costs-api
- collection_type: open
  name: API Reference agents credits API
  slug: open-paid-credits-api
- collection_type: open
  name: API Reference agents customer-groups API
  slug: open-paid-customer-groups-api
- collection_type: open
  name: API Reference agents customer-portals API
  slug: open-paid-customer-portals-api
- collection_type: open
  name: API Reference agents customers API
  slug: open-paid-customers-api
- collection_type: open
  name: API Reference agents customViewsExperimental API
  slug: open-paid-customviewsexperimental-api
- collection_type: open
  name: API Reference agents invoices API
  slug: open-paid-invoices-api
- collection_type: open
  name: API Reference agents orders API
  slug: open-paid-orders-api
- collection_type: open
  name: API Reference agents orders > lines API
  slug: open-paid-orders-lines-api
- collection_type: open
  name: API Reference agents plans API
  slug: open-paid-plans-api
- collection_type: open
  name: API Reference agents pricing API
  slug: open-paid-pricing-api
- collection_type: open
  name: API Reference agents products API
  slug: open-paid-products-api
- collection_type: open
  name: API Reference agents signals API
  slug: open-paid-signals-api
- collection_type: open
  name: API Reference agents traces API
  slug: open-paid-traces-api
- collection_type: open
  name: API Reference agents usage API
  slug: open-paid-usage-api
- collection_type: open
  name: API Reference agents value-models API
  slug: open-paid-value-models-api
- collection_type: open
  name: API Reference agents value-receipts API
  slug: open-paid-value-receipts-api
- collection_type: open
  name: API Reference agents webhooks API
  slug: open-paid-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/paid/plans/paid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paid-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://paid.ai/rss.xml
- group: other
  href: https://artifacts.apis.io/paid/capabilities/paid-capability-edges.yml
  title: Paid Business Capability Map
  type: CapabilityMap
  url: capabilities/paid-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/paid/overlays/paid-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/paid-v1-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://paid.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.paid.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.paid.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.paid.ai/api-reference/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.paid.ai/documentation/getting-started/quickstart
- group: start
  title: ''
  type: SignUp
  url: https://app.paid.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://paid.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://paid.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/paid-ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://paid.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://paid.ai/legal/privacy
- group: auth
  href: https://artifacts.apis.io/paid/authentication/paid-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paid-authentication.yml
- group: auth
  href: https://artifacts.apis.io/paid/security/paid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paid-domain-security.yml
- group: build
  href: https://artifacts.apis.io/paid/packages/paid-packages.yml
  title: ''
  type: Packages
  url: packages/paid-packages.yml
- group: build
  href: https://artifacts.apis.io/paid/packages/paid-packages.yml
  title: ''
  type: SDKs
  url: packages/paid-packages.yml
- group: build
  href: https://artifacts.apis.io/paid/cli/paid-cli.yml
  title: ''
  type: CLI
  url: cli/paid-cli.yml
- group: design
  href: https://artifacts.apis.io/paid/components/paid-components.yml
  title: ''
  type: Components
  url: components/paid-components.yml
- group: agent
  href: https://artifacts.apis.io/paid/well-known/paid-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paid-well-known.yml
- group: agent
  href: https://artifacts.apis.io/paid/mcp/paid-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/paid-mcp.yml
- group: agent
  href: https://artifacts.apis.io/paid/llms/paid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paid-llms.txt
- group: design
  href: https://artifacts.apis.io/paid/conformance/paid-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paid-conformance.yml
- group: design
  href: https://artifacts.apis.io/paid/errors/paid-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/paid-problem-types.yml
- group: design
  href: https://artifacts.apis.io/paid/lifecycle/paid-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/paid-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/paid/conventions/paid-conventions.yml
  title: ''
  type: Conventions
  url: conventions/paid-conventions.yml
- group: design
  href: https://artifacts.apis.io/paid/data-model/paid-data-model.yml
  title: ''
  type: DataModel
  url: data-model/paid-data-model.yml
- group: start
  href: https://artifacts.apis.io/paid/sandbox/paid-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/paid-sandbox.yml
- group: design
  href: https://artifacts.apis.io/paid/asyncapi/paid-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/paid-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/paid/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/paid/terms/paid-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/paid-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/paid/privacy/paid-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/paid-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/paid/eligibility/paid-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/paid-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/paid/ai-preferences/paid-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/paid-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/paid/data-license/paid-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/paid-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/paid-ai/skills
created: '2026-07-17'
description: Paid (paid.ai) is the monetization platform for AI agents. It gives teams that build and sell AI agents the pricing, billing, and margin infrastructure to charge with flexible models — credits, usage-based, seat-based, and outcome-based pricing — while tracking the AI costs and delivered value behind every customer. Paid exposes a REST API (v1 and v2 on api.agentpaid.io), first-party SDKs for Node, Python, Go, and Java, a CLI, embeddable UI components, billing webhooks, an agent skill, and a hosted MCP server. Backed by EQT Ventures, Lightspeed Venture Partners, Seedcamp, and Techstars.
finops:
- has_sources: true
  method: derived
  name: Paid Finops
  primary_unit: subscription
  service_category: ''
  slug: paid-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/paid.png
layout: provider
mcp_servers:
- description: Paid publishes a hosted, remote MCP server over its documentation surface for AI clients (Claude Code, Cursor, etc.); it also drives conversational custom-view generation over the Paid platform.
  name: Paid MCP Server
  slug: paid-mcp-yml
modified: '2026-10-06'
name: Paid
nav: Providers
network: true
overview: 'Paid publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Agents API, Analytics Experimental API, Checkouts API, and 19 more. Tagged areas include Company, Artificial Intelligence, Billing, Monetization, and Payments.


  The Paid catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Paid''s developer surface includes documentation, API reference, getting-started guide, signup flow, pricing, engineering blog, authentication, and 31 more developer resources.'
plans:
- name: Paid Plans Pricing
  plan_count: 5
  slug: paid-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Paid API Rules
  rule_count: 50
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 9
  slug: paid-rules
score:
  band: exemplar
  composite: 67.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 19.5
      score: 16.0
      weight: 0.15
    - against: peer mean
      contribution: 9.29
      facet: upsert
      mean: 7.06
      score: 100.0
      weight: 0.1
    base: 58.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.62
  coverage:
    artifact_dirs: 40
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 77.7
    contract_governance: 18.2
    contract_quality: 60.5
    developer_ergonomics: 81.4
    discoverability: 81.7
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 67.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 18.2
      total: 22
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 100.0
screenshot: https://apis.io/screenshots/paid/paid-2026-08-07T191309.png
security:
- kind: authentication
  name: Paid Authentication
  slug: paid-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Paid Domain Security
  slug: paid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Paid Trust Center
  slug: paid-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 1
skills:
- name: paid-cli
  slug: paid-cli-SKILL
  url: https://artifacts.apis.io/paid/skills/paid-cli-SKILL.md
slug: paid
tags:
- Company
- Artificial Intelligence
- Billing
- Monetization
- Payments
- Usage-Based Pricing
- AI Agents
- FinOps
website: https://paid.ai/
---
