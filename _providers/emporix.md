---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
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
    auth_clarity: negotiable
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: templated
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 47.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 400
  human_in_the_loop: 4
  name: Emporix Agentic Access
  operation_count: 670
  slug: emporix-agentic-access
  summary_line: 670 operations · 400 acting · 4 human-in-the-loop
api_count: 44
apis:
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Access Control Templates API from Emporix — 1 operation(s) for access control templates.
  name: Emporix Access Control Templates API
  phrasing_intents:
  - id: GET-iam-list-access-control-templates
    intent: List access control templates
    question: What access control templates are available for my tenant?
  phrasing_ops: 1
  slug: emporix-access-control-templates-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Access Controls API from Emporix — 2 operation(s) for access controls.
  name: Emporix Access Controls API
  phrasing_intents:
  - id: GET-iam-list-tenant-access-controls
    intent: List a tenant's access controls
    question: Which access controls exist for my tenant?
  - id: GET-iam-retrieve-access-control
    intent: Get one access control
    question: What scopes and domains does a specific access control have?
  - id: PUT-iam-upsert-access-control
    intent: Create or update an access control
    question: How do I create a new access control with scopes?
  - id: DELETE-iam-delete-access-control
    intent: Delete an access control
    question: Can I delete a predefined access control?
  phrasing_ops: 4
  slug: emporix-access-controls-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Manage customer account details.
  name: Emporix Account and profile API
  phrasing_intents:
  - id: PATCH-customer-update-customer
    intent: Update my customer profile
    question: How do I change the contact email on my customer profile?
  - id: GET-customer-retrieve-customer-profile
    intent: Get my own customer profile
    question: How do I see the profile of the customer I'm signed in as?
  - id: GET-customer-tenant-list-customers
    intent: List customers in my tenant
    question: How do I list all customers in my tenant?
  - id: POST-customer-tenant-create-customer
    intent: Create a customer in my tenant
    question: How do I create a new customer profile in my tenant?
  - id: POST-customer-tenant-search
    intent: Search customers across tenants
    question: How do I search customer profiles across my account tenant?
  - id: PUT-customer-tenant-update-customer
    intent: Upsert a customer profile
    question: How do I update a customer profile or create it if it doesn't exist?
  - id: PATCH-customer-tenant-update-customer
    intent: Update a customer profile by number
    question: How do I change a customer's contact email by customer number?
  - id: GET-customer-tenant-retrieve-customer
    intent: Get a customer profile by number
    question: How do I look up a customer profile by its customer number?
  phrasing_ops: 9
  slug: emporix-account-and-profile-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Manage customer address information.
  name: Emporix Addresses API
  phrasing_intents:
  - id: POST-customer-add-address
    intent: Add an address to my customer profile
    question: How do I add a shipping address to my own customer profile?
  - id: GET-customer-list-customer-addresses
    intent: List my own addresses
    question: What addresses are on my customer profile?
  - id: PATCH-customer-update-customer-address
    intent: Set the default flag on my address
    question: How do I mark one of my saved addresses as my default?
  - id: GET-customer-retrieve-address-by-id
    intent: Get one address from my customer profile
    question: What is stored for a given address ID on my own profile?
  - id: DELETE-customer-remove-customer-address-by-id
    intent: Delete an address from my customer profile
    question: How do I remove a shipping address from my own customer profile?
  - id: POST-customer-add-address-tags
    intent: Tag an address on my customer profile
    question: How do I tag an address on my own customer profile?
  - id: DELETE-customer-remove-address-tags
    intent: Remove tags from my address
    question: How do I remove a tag from an address on my own account?
  - id: GET-customer-tenant-list-customer-addresses
    intent: List addresses for a customer
    question: How do I list the addresses on a customer profile by customer number?
  phrasing_ops: 15
  slug: emporix-addresses-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Agent analytics and execution metrics
  name: Emporix Agent Analytics API
  phrasing_intents:
  - id: GET-ai-agentic-analytics
    intent: Get agent analytics for the last four weeks
    question: How has my AI agent's resolution efficiency been over the last four weeks?
  - id: GET-ai-agentic-analytics-executions
    intent: Get per-agent execution counts over time
    question: How many sessions has each of my agents run this month?
  phrasing_ops: 2
  slug: emporix-agent-analytics-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Manage Agents
  name: Emporix Agent API
  phrasing_intents:
  - id: GET-ai-list-agents
    intent: List agent templates
    question: Which agent templates are available in my tenant?
  - id: POST-ai-search-agents
    intent: Search agents
    question: How do I find agents by a search query?
  - id: GET-ai-retrieve-agent
    intent: Get an agent by ID
    question: What is the configuration of a specific agent?
  - id: PUT-ai-agent
    intent: Create or replace an agent
    question: How do I create a new agent with an LLM and MCP servers?
  - id: PATCH-ai-update-agent
    intent: Partially update an agent
    question: Can I change just an agent's LLM config without resending everything?
  - id: DELETE-ai-delete-agent
    intent: Delete an agent
    question: How do I delete an agent that another agent depends on?
  phrasing_ops: 6
  slug: emporix-agent-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Chat With Agents
  name: Emporix Agent Chat API
  phrasing_intents:
  - id: POST-ai-agents-chat
    intent: Start a chat with an agent
    question: How do I send a message to an agent and keep the conversation in the same session?
  - id: POST-ai-agents-chat-stream
    intent: Stream a chat with an agent
    question: Can I stream an agent's response as it's generated?
  - id: POST-ai-agents-chat-async
    intent: Send an agent chat asynchronously
    question: Can I send a message to an agent and get the response later?
  - id: POST-ai-agents-upload-attachment
    intent: Attach a media asset to an agent
    question: How do I assign an existing media asset to an agent in Emporix?
  phrasing_ops: 4
  slug: emporix-agent-chat-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Read Agent Logs
  name: Emporix Agent Logs API
  phrasing_intents:
  - id: GET-ai-list-requests
    intent: List agent requests
    question: How do I see the requests my agents made?
  - id: GET-ai-retrieve-request
    intent: Get one agent request
    question: How do I look up a single agent request by its ID?
  - id: POST-ai-search-requests
    intent: Search agent requests
    question: How do I search agent requests with a complex query?
  - id: GET-ai-list-sessions
    intent: List agent sessions
    question: How do I list the sessions my agents ran?
  - id: GET-ai-retrieve-session
    intent: Get one agent session
    question: How do I look up a single agent session by its ID?
  - id: POST-ai-search-sessions
    intent: Search agent sessions
    question: How do I search agent sessions with a complex query?
  phrasing_ops: 6
  slug: emporix-agent-logs-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Manage Agent Templates
  name: Emporix Agent Template API
  phrasing_intents:
  - id: GET-ai-list-templates
    intent: List agent templates
    question: Which agent templates can I base custom agents on?
  - id: POST-ai-search-templates
    intent: Search agent templates
    question: Can I search agent templates with a full-text query?
  - id: POST-ai-clone-template
    intent: Create an agent from a template
    question: How do I create a custom agent from an existing template?
  phrasing_ops: 3
  slug: emporix-agent-template-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: AI Completions
  name: Emporix AI Completions API
  phrasing_intents:
  - id: POST-ai-completions
    intent: Generate an AI completion from chat history
    question: How do I get an AI response to a chat history?
  phrasing_ops: 1
  slug: emporix-ai-completions-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Read aggregated import statistics, health, and the settings behind them.
  name: Emporix Analytics API
  phrasing_intents:
  - id: GET-importtool-stats
    intent: Get import statistics for a tenant
    question: How many streams failed to import in the last week?
  - id: GET-importtool-list-job-groups
    intent: List import job groups
    question: What job groups are defined for my tenant?
  - id: GET-importtool-health-thresholds
    intent: Get the tenant's stream health thresholds
    question: What level of health does a stream need to turn AMBER rather than RED?
  phrasing_ops: 3
  slug: emporix-analytics-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Approval API from Emporix — 1 operation(s) for approval.
  name: Emporix Approval API
  phrasing_intents:
  - id: POST-approval-check-approval
    intent: Check whether a user is approved to act on a resource
    question: Is a given user allowed to perform an action on a resource within a tenant?
  phrasing_ops: 1
  slug: emporix-approval-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Approvals API from Emporix — 2 operation(s) for approvals.
  name: Emporix Approvals API
  phrasing_intents:
  - id: POST-approval-create-approval
    intent: Create an approval for a cart or quote
    question: How do I create an approval for a shopping cart?
  - id: GET-approval-list-approvals
    intent: List my pending approvals
    question: Which approvals are assigned to me as a requestor or approver?
  - id: GET-approval-retrieve-approval
    intent: Get one approval
    question: What are the details of a specific approval?
  - id: PATCH-approval-update-approval
    intent: Update an approval
    question: Can I add or remove items from an approval?
  - id: DELETE-approval-remove-approval
    intent: Delete an approval
    question: Can I delete an approval I no longer need?
  phrasing_ops: 5
  slug: emporix-approvals-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Manage Assets
  name: Emporix Assets API
  phrasing_intents:
  - id: POST-media-create-asset
    intent: Create a media asset
    question: How do I upload a video or image to a tenant?
  - id: GET-media-list-assets
    intent: List a tenant's media assets
    question: Which images, videos and documents are assigned to my tenant?
  - id: GET-media-retrieve-asset
    intent: Get a media asset
    question: What are the details of one asset?
  - id: PUT-media-update-asset
    intent: Replace a media asset
    question: How do I replace the file behind an existing asset?
  - id: PATCH-media-update-asset
    intent: Partially update an asset
    question: Can I change which product an asset is assigned to without resending it?
  - id: DELETE-media-remove-asset
    intent: Delete a media asset
    question: How do I delete an asset I no longer need?
  - id: GET-media-download-asset
    intent: Download an asset
    question: How do I download a stored asset to my computer?
  - id: POST-media-start-upload-session
    intent: Start a direct upload session for a blob
    question: How do I upload a large file directly to storage without going through the API?
  phrasing_ops: 9
  slug: emporix-assets-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Manage Assignments
  name: Emporix Assignment Resources API
  phrasing_intents:
  - id: GET-category-tree-list-categories-by-reference-id
    intent: List categories assigned to a reference
    question: Which categories are assigned to a product ID?
  - id: DELETE-category-tree-remove-all-assignments
    intent: Remove all assignments for a reference
    question: How do I clear every category assignment for a product ID?
  phrasing_ops: 2
  slug: emporix-assignment-resources-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Create and manage customer access tokens.
  name: Emporix Authentication and authorization API
  phrasing_intents:
  - id: GET-oauth-generate-anonymous-access-token
    intent: Get an anonymous session token
    question: How do I get a temporary anonymous token for a customer login session?
  - id: GET-oauth-refresh-anonymous-access-token
    intent: Refresh an anonymous session token
    question: Can I keep the same session ID when refreshing an anonymous token?
  - id: POST-customer-create-customer-account
    intent: Create a customer account
    question: How do I sign up a new customer with an email and password?
  - id: POST-customer-authenticate-customer
    intent: Log in a customer and get tokens
    question: How do I log in a customer and get both a customer access token and SaaS token?
  - id: GET-customer-logout-customer
    intent: Log out a customer and invalidate their token
    question: How do I log out a customer and invalidate their customer token?
  - id: GET-customer-refresh-authtoken
    intent: Refresh a customer access token
    question: How do I get a new customer access token using my refresh token?
  - id: GET-customer-validate-token
    intent: Validate a customer access token
    question: Is this customer access token still valid?
  - id: POST-customer-exchange-authtoken
    intent: Exchange an external token for a customer token
    question: How do I turn an identity provider JWT into an Emporix customer access token?
  phrasing_ops: 9
  slug: emporix-authentication-and-authorization-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Availabilities API from Emporix — 4 operation(s) for availabilities.
  name: Emporix Availabilities API
  phrasing_intents:
  - id: GET-availability-retrieve-availability-site
    intent: Get availability for every product at a site
    question: What is the stock level of all products at one site?
  - id: POST-availability-search-products-site
    intent: Search product availabilities
    question: Can I look up stock for a list of product IDs, optionally limited to one site?
  - id: GET-availability-retrieve-product
    intent: Get one product's availability at a site
    question: Is a specific product available at a site?
  - id: POST-availability-add-product
    intent: Create a product's availability at a site
    question: How do I add availability for a product at a site?
  - id: PUT-availability-update-product
    intent: Update a product's availability at a site
    question: How do I update the stock level of a product at a site?
  - id: DELETE-availability-remove-product
    intent: Delete a product's availability at a site
    question: How do I remove a product's availability at a site?
  - id: POST-availability-tenant-availability-bulk
    intent: Create product availabilities for several products
    question: How do I create availability records for a list of products?
  - id: PUT-availability-tenant-availability-bulk
    intent: Upsert many product availabilities at once
    question: Can I create or update availability for several products in one request?
  phrasing_ops: 9
  slug: emporix-availabilities-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Manage brands
  name: Emporix Brands API
  phrasing_intents:
  - id: GET-brand-list-brands
    intent: List brands
    question: Which brands exist in my tenant?
  - id: POST-brand-create-brand
    intent: Create a brand
    question: How do I add a new brand?
  - id: GET-brand-retrieve-brand
    intent: Get a brand
    question: What are the details of one brand?
  - id: PUT-brand-update-brand
    intent: Replace a brand's data
    question: How do I overwrite all of a brand's data at once?
  - id: PATCH-brand-update-brand
    intent: Partially update a brand
    question: Can I change just a brand's name without resending everything?
  - id: DELETE-brand-remove-brand
    intent: Delete a brand
    question: How do I delete a brand?
  phrasing_ops: 6
  slug: emporix-brands-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Manage Cart items
  name: Emporix Cart items API
  phrasing_intents:
  - id: POST-cart-add-multiple-items-to-cart
    intent: Add many products to a cart at once
    question: Can I add several products to a shopper's cart in a single call?
  - id: PUT-cart-update-multiple-items-in-cart
    intent: Update many items in a cart at once
    question: How do I change several products in a shopper's cart in one request?
  - id: GET-cart-list-cart-items
    intent: List all items in a cart
    question: What products are currently in a shopper's cart?
  - id: POST-cart-add-item-to-cart
    intent: Add one product to a cart
    question: How do I add a single product to a shopper's cart?
  - id: DELETE-cart-remove-items-from-cart
    intent: Empty a cart completely
    question: How do I clear every product out of a shopper's cart?
  - id: GET-cart-retrieve-item-details
    intent: Get one item in a cart
    question: What product and quantity is a specific item in a shopper's cart?
  - id: PUT-cart-update-item-details
    intent: Update one item in a cart
    question: How do I change the quantity of a single item in a shopper's cart?
  - id: DELETE-cart-remove-item-from-cart
    intent: Remove one item from a cart
    question: How do I remove a single product from a shopper's cart?
  phrasing_ops: 8
  slug: emporix-cart-items-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Manage Carts
  name: Emporix Carts API
  phrasing_intents:
  - id: POST-cart-create-cart
    intent: Create a new cart
    question: How do I create a new shopping cart for a logged-in customer?
  - id: GET-cart-retrieve-cart-by-criteria
    intent: Get a cart by session or customer
    question: How do I fetch the cart for a logged-in customer by their customer ID?
  - id: POST-cart-retrieve-carts-by-search
    intent: Search carts
    question: How do I search all carts in a tenant for a customer?
  - id: GET-cart-retrieve-cart-by-cartId
    intent: Get a cart by ID
    question: How do I fetch the details of one specific cart?
  - id: PUT-cart-update-cart
    intent: Update a cart
    question: How do I change the currency or delivery window of an existing cart?
  - id: DELETE-cart-remove-cart
    intent: Delete a cart
    question: How do I delete a guest cart?
  - id: PUT-cart-refresh-cart
    intent: Refresh a cart's item prices
    question: How do I reprice the items in a cart after prices changed?
  - id: POST-cart-change-cart-site
    intent: Change a cart's site
    question: How do I move a cart to a different shop's language and currency?
  phrasing_ops: 12
  slug: emporix-carts-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Retrieve lists of catalogs and manage catalog details.
  name: Emporix Catalog management API
  phrasing_intents:
  - id: POST-catalog-create-catalog
    intent: Create a catalog
    question: How do I create a new catalog for my tenant?
  - id: GET-catalog-list-catalogs
    intent: List a tenant's catalogs
    question: Which catalogs exist in my tenant?
  - id: GET-catalog-list-catalogs-for-category
    intent: List catalogs that contain a category
    question: Which catalogs include a particular category?
  - id: GET-catalog-retrieve-catalog
    intent: Get a catalog by id
    question: What are the details of one catalog?
  - id: PUT-catalog-update-catalog
    intent: Create or replace a catalog
    question: How do I create a catalog that doesn't exist yet?
  - id: DELETE-catalog-remove-catalog
    intent: Remove a catalog
    question: How do I delete a catalog?
  - id: PATCH-catalog-update-catalog-properties
    intent: Partially update a catalog
    question: Can I change just a catalog's visibility without resending everything?
  phrasing_ops: 7
  slug: emporix-catalog-management-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Manage Category Assignments
  name: Emporix Category Assignment Resources API
  phrasing_intents:
  - id: PUT-category-tree-update-category-assignments
    intent: Bulk update category assignments
    question: How do I bulk update which resources are assigned to a category?
  - id: POST-category-tree-assign-category-resources
    intent: Assign resources to a category
    question: How do I add several products to a category at once?
  - id: GET-category-tree-retrieve-category-assignments
    intent: List resources assigned to a category
    question: Which products are assigned to a category?
  - id: POST-category-tree-assign-resource
    intent: Assign one resource to a category
    question: How do I add a single product to a category?
  - id: DELETE-category-tree-remove-all-category-assignments
    intent: Remove all assignments from a category
    question: How do I clear every resource assignment from a category?
  - id: DELETE-category-tree-remove-category-assignment
    intent: Remove one category assignment
    question: How do I remove a single resource assignment from a category?
  - id: PUT-category-tree-assign-resource
    intent: Upsert a resource assignment by reference id
    question: How do I create or update a category assignment using a reference id?
  - id: DELETE-category-tree-remove-category-assignment-by-reference-id
    intent: Remove one product reference from a category
    question: How do I take a single product out of a category without deleting the category?
  phrasing_ops: 8
  slug: emporix-category-assignment-resources-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Manage Categories
  name: Emporix Category Resources API
  phrasing_intents:
  - id: GET-category-tree-list-categories
    intent: List a tenant's categories
    question: What categories exist in my Emporix tenant?
  - id: POST-category-tree-create-category
    intent: Create a category
    question: How do I add a new category to my tenant?
  - id: POST-category-tree-search-categories
    intent: Search categories with a query
    question: Can I search categories with a full-text query instead of listing them?
  - id: GET-category-tree-retrieve-category
    intent: Get a category's details
    question: How do I look up one category by its ID?
  - id: PUT-category-tree-update-category
    intent: Replace a category's details
    question: How do I fully replace a category's name and description?
  - id: DELETE-category-tree-remove-category
    intent: Delete a category
    question: How do I delete a category from my tenant?
  - id: PATCH-category-tree-update-category
    intent: Partially update a category
    question: Can I change just a category's description without resending everything?
  - id: GET-category-tree-retrieve-category-parents
    intent: List a category's parents
    question: Which parent categories sit above a given category?
  phrasing_ops: 9
  slug: emporix-category-resources-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Read Category Trees
  name: Emporix Category Tree Resources API
  phrasing_intents:
  - id: GET-category-tree-retrieve-category-tree-deprecated
    intent: Get the category tree for a tenant
    question: How do I get the category tree for my tenant?
  - id: GET-category-tree-retrieve-category-tree
    intent: List category trees
    question: What category trees exist for my tenant?
  - id: POST-category-tree-search-category-trees
    intent: Search category trees by category IDs
    question: How do I find category trees that contain certain categories?
  - id: GET-category-tree-retrieve-category-tree-by-id
    intent: Get a category tree by root category
    question: How do I get the category tree starting from a root category?
  - id: POST-category-tree-rebuild-category-tree
    intent: Rebuild a category tree
    question: How do I rebuild a category tree after changes?
  phrasing_ops: 5
  slug: emporix-category-tree-resources-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Query tenant change history.
  name: Emporix Changelogs API
  phrasing_intents:
  - id: GET-changelog-retrieve-tenant-changelogs
    intent: List a tenant's change logs
    question: Who changed what in my tenant and when?
  phrasing_ops: 1
  slug: emporix-changelogs-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Checkouts API from Emporix — 1 operation(s) for checkouts.
  name: Emporix Checkouts API
  phrasing_intents:
  - id: POST-checkout-trigger-checkout
    intent: Start a checkout for a cart or quote
    question: How do I start a checkout for a customer's cart?
  phrasing_ops: 1
  slug: emporix-checkouts-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Manage Client Configurations
  name: Emporix Client configurations API
  phrasing_intents:
  - id: GET-configuration-list-clients
    intent: List a tenant's clients
    question: Which clients exist in my tenant?
  - id: GET-configuration-list-client-config
    intent: List a client's configurations
    question: What configurations are set for a client?
  - id: POST-configuration-create-client-config
    intent: Create a client configuration
    question: How do I add a new configuration for a client?
  - id: GET-configuration-retrieve-client-config
    intent: Get one client configuration
    question: What value does a specific client configuration hold?
  - id: PUT-configuration-update-client-config
    intent: Update a client configuration
    question: How do I change the value of an existing client configuration?
  - id: DELETE-configuration-remove-client-config
    intent: Delete a client configuration
    question: How do I remove a configuration from a client?
  phrasing_ops: 6
  slug: emporix-client-configurations-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Read Commerce Events
  name: Emporix Commerce Events API
  phrasing_intents:
  - id: GET-ai-commerce-events
    intent: List commerce events for agents
    question: Which commerce events are available for my agent triggers?
  phrasing_ops: 1
  slug: emporix-commerce-events-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Config API from Emporix — 2 operation(s) for config.
  name: Emporix Config API
  phrasing_intents:
  - id: POST-webhook-create-config
    intent: Create a webhook configuration
    question: How do I set up a new webhook for my tenant?
  - id: GET-webhook-list-configs
    intent: List a tenant's webhook configurations
    question: Which webhook providers are configured for my tenant?
  - id: PUT-webhook-update-config
    intent: Replace a webhook configuration
    question: How do I fully replace a webhook config's provider and settings?
  - id: PATCH-webhook-update-config
    intent: Partially update a webhook config
    question: Can I add or remove an event type from an HTTP webhook config?
  - id: GET-webhook-retrieve-config
    intent: Get one webhook configuration
    question: What provider and events does a specific webhook config use?
  - id: DELETE-webhook-remove-config
    intent: Delete a webhook configuration
    question: How do I remove a webhook config from my tenant?
  phrasing_ops: 6
  slug: emporix-config-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Configuration API from Emporix — 2 operation(s) for configuration.
  name: Emporix Configuration API
  phrasing_intents:
  - id: POST-indexing-create-config
    intent: Create an indexing configuration
    question: How do I point my tenant at a new Algolia index?
  - id: GET-indexing-list-configs
    intent: List indexing configurations for a tenant
    question: Which Algolia and Battery Included configurations exist for my tenant?
  - id: GET-indexing-retrieve-config
    intent: Get an indexing configuration
    question: What is the indexing configuration for a provider on my tenant?
  - id: PUT-indexing-update-config
    intent: Update an indexing configuration
    question: How do I switch my tenant's active index to a different provider?
  - id: DELETE-indexing-remove-config
    intent: Delete an indexing configuration
    question: How do I remove an index configuration I no longer use?
  phrasing_ops: 5
  slug: emporix-configuration-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Read import configurations.
  name: Emporix Configurations API
  phrasing_intents:
  - id: GET-importtool-list-configs
    intent: List import configurations
    question: What import configurations are defined for my tenant?
  - id: GET-importtool-get-config
    intent: Get one import configuration
    question: How do I look up a single import configuration by ID?
  phrasing_ops: 2
  slug: emporix-configurations-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Contact Assignments API from Emporix — 2 operation(s) for contact assignments.
  name: Emporix Contact Assignments API
  phrasing_intents:
  - id: POST-customer-mgmt-create-contact-assignment
    intent: Assign an employee to a legal entity
    question: How do I assign an employee to a legal entity?
  - id: GET-customer-mgmt-list-contact-assignments
    intent: List contact assignments for a tenant
    question: Which employees are assigned to which legal entities in my tenant?
  - id: GET-customer-mgmt-retrieve-contact-assignment
    intent: Get a contact assignment
    question: What customer and legal entity does a specific contact assignment link?
  - id: PUT-customer-mgmt-update-contact-assignment
    intent: Update a contact assignment
    question: How do I change the customer or legal entity on an existing contact assignment?
  - id: DELETE-customer-mgmt-remove-contact-assignment
    intent: Delete a contact assignment
    question: How do I remove an employee's assignment to a legal entity?
  phrasing_ops: 5
  slug: emporix-contact-assignments-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Manage Agent Conversations
  name: Emporix Conversation API
  phrasing_intents:
  - id: GET-ai-list-conversations
    intent: List agent conversations
    question: What agent conversations exist in my tenant?
  - id: POST-ai-search-conversations
    intent: Search agent conversations with a query body
    question: How do I search agent conversations with a query body?
  phrasing_ops: 2
  slug: emporix-conversation-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Countries API from Emporix — 2 operation(s) for countries.
  name: Emporix Countries API
  phrasing_intents:
  - id: GET-country-list-all-countries
    intent: List countries assigned to a tenant
    question: Which countries are assigned to my tenant?
  - id: GET-country-retrieve-country
    intent: Get a country by code
    question: How do I look up one country's details by its code?
  - id: PATCH-country-update-country
    intent: Activate or deactivate a country
    question: How do I make a country visible or hidden in the system?
  phrasing_ops: 3
  slug: emporix-countries-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Coupon Management API from Emporix — 2 operation(s) for coupon management.
  name: Emporix Coupon Management API
  phrasing_intents:
  - id: GET-coupon-list-specified-coupons
    intent: List coupons matching criteria
    question: How do I list coupons that match a search query?
  - id: POST-coupon-create-coupon
    intent: Create a coupon
    question: How do I create a coupon with a discount percentage?
  - id: GET-coupon-retrieve-coupon
    intent: Get a coupon by code
    question: What are the details of a specific coupon?
  - id: PUT-coupon-update-coupon
    intent: Replace a coupon's details
    question: How do I overwrite a coupon's discount percentage?
  - id: PATCH-coupon-update-coupon
    intent: Partially update a coupon
    question: Can I change just a coupon's description without resending everything?
  - id: DELETE-coupon-remove-coupon
    intent: Delete a coupon
    question: How do I delete a coupon?
  phrasing_ops: 6
  slug: emporix-coupon-management-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Coupon Redemption API from Emporix — 2 operation(s) for coupon redemption.
  name: Emporix Coupon Redemption API
  phrasing_intents:
  - id: GET-coupon-list-coupon-redemptions
    intent: List redemptions of a coupon
    question: Which customers have redeemed a particular coupon?
  - id: POST-coupon-invalidate-coupon
    intent: Redeem a coupon
    question: How do I redeem a coupon for a customer?
  - id: GET-coupon-retrieve-coupon-redemption
    intent: Get a coupon redemption
    question: How do I look up one coupon redemption?
  - id: DELETE-coupon-remove-coupon-redemption
    intent: Delete a coupon redemption
    question: How do I undo a coupon redemption?
  phrasing_ops: 4
  slug: emporix-coupon-redemption-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Coupon Validation API from Emporix — 1 operation(s) for coupon validation.
  name: Emporix Coupon Validation API
  phrasing_intents:
  - id: POST-coupon-validate-coupon
    intent: Check whether a coupon can be redeemed
    question: Is this coupon still redeemable before I apply it to an order?
  phrasing_ops: 1
  slug: emporix-coupon-validation-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Manage customer credentials.
  name: Emporix Credentials API
  phrasing_intents:
  - id: POST-customer-change-customer-login-email
    intent: Request an email change
    question: How do I change the login email on a customer account?
  - id: POST-customer-confirm-customer-login-email
    intent: Confirm an email change
    question: How do I confirm a new login email with the token I received?
  - id: POST-customer-request-reset-password
    intent: Request a password reset
    question: How do I send a password reset email to a customer?
  - id: POST-customer-reset-password
    intent: Reset a password with a token
    question: How do I set a new password after receiving a reset token?
  - id: POST-customer-change-account-password
    intent: Change a customer password
    question: How do I change my own customer account password?
  phrasing_ops: 5
  slug: emporix-credentials-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Currencies API from Emporix — 2 operation(s) for currencies.
  name: Emporix Currencies API
  phrasing_intents:
  - id: POST-currency-create-currency
    intent: Create a currency
    question: How do I add a new currency to my tenant?
  - id: GET-currency-retrieve-currencies
    intent: List all currencies
    question: Which currencies are available in my tenant?
  - id: GET-currency-retrieve-currency
    intent: Get a currency by code
    question: What are the details of one currency?
  - id: PUT-currency-update-currency
    intent: Update a currency
    question: Can I rename an existing currency?
  - id: DELETE-currency-remove-currency
    intent: Delete a currency
    question: How do I remove a currency from my tenant?
  phrasing_ops: 5
  slug: emporix-currencies-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Currency exchange API from Emporix — 2 operation(s) for currency exchange.
  name: Emporix Currency exchange API
  phrasing_intents:
  - id: POST-currency-create-exchange-rate
    intent: Create a currency exchange rate
    question: How do I add a new exchange rate between two currencies?
  - id: GET-currency-retrieve-exchange-rates
    intent: List currency exchange rates
    question: What is the exchange rate from USD to EUR?
  - id: GET-currency-retrieve-exchange-rate
    intent: Get one exchange rate by its code
    question: Which rate is stored under a specific code like USD_EUR in my tenant?
  - id: PUT-currency-update-exchange-rate
    intent: Update a currency exchange rate
    question: Can I change the rate on an existing exchange rate?
  - id: DELETE-currency-remove-exchange-rate
    intent: Delete a currency exchange rate
    question: How do I remove an exchange rate definition?
  phrasing_ops: 5
  slug: emporix-currency-exchange-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Custom Instance API from Emporix — 4 operation(s) for custom instance.
  name: Emporix Custom Instance API
  phrasing_intents:
  - id: POST-schema-create-custom-instance
    intent: Create a custom instance
    question: How do I create a new custom entity instance?
  - id: GET-schema-retrieve-custom-instances
    intent: List all custom instances of a type
    question: How do I list every custom entity instance of a given type?
  - id: GET-schema-retrieve-custom-instance
    intent: Get one custom instance
    question: How do I fetch a single custom entity instance by ID?
  - id: DELETE-schema-remove-custom-instance
    intent: Delete a custom instance
    question: How do I delete one custom entity instance?
  - id: PUT-schema-upsert-custom-instance
    intent: Upsert a custom instance
    question: How do I create a custom instance if it doesn't exist, or update it if it does?
  - id: PATCH-schema-patch-custom-instance
    intent: Patch a custom instance
    question: How do I partially update a custom entity instance?
  - id: POST-schema-search-custom-instances
    intent: Search custom instances
    question: How do I search custom entity instances by a query?
  - id: PATCH-schema-bulk-patch-custom-instances
    intent: Patch custom instances in bulk
    question: How do I patch many custom entity instances in one request?
  phrasing_ops: 11
  slug: emporix-custom-instance-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Custom Schema Type API from Emporix — 2 operation(s) for custom schema type.
  name: Emporix Custom Schema Type API
  phrasing_intents:
  - id: POST-schema-create-custom-schema-type
    intent: Create a custom schema type
    question: How do I define a new custom entity type for my schemas?
  - id: GET-schema-retrieve-custom-schema-types
    intent: List custom schema types
    question: What custom entity types have I defined in my tenant?
  - id: GET-schema-retrieve-custom-schema-type
    intent: Get one custom schema type
    question: What are the details of a specific custom schema type?
  - id: DELETE-schema-remove-custom-schema-type
    intent: Delete a custom schema type
    question: How do I delete a custom schema type?
  - id: PUT-schema-upsert-custom-schema-type
    intent: Create or update a custom schema type
    question: Can I update an existing custom schema type in one call?
  phrasing_ops: 5
  slug: emporix-custom-schema-type-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Manage shipping customer groups
  name: Emporix Customer Group Relations API
  phrasing_intents:
  - id: POST-shipping-create-customer-group-relation
    intent: Create a customer-group relation
    question: How do I assign a customer to a group at a site?
  - id: GET-shipping-list-customer-group-relations
    intent: List customer-group relations for a site
    question: Which customer groups are set up for a site?
  - id: GET-shipping-retrieve-customer-group-relations
    intent: Get a customer's customer-group relations
    question: Which groups is a particular customer assigned to?
  - id: PUT-shipping-update-customer-group-relations
    intent: Update a customer's customer-group relations
    question: How do I change a customer's group assignment?
  - id: DELETE-shipping-remove-customer-group-relation
    intent: Remove a customer's customer-group relation
    question: How do I unassign a customer from a group?
  phrasing_ops: 5
  slug: emporix-customer-group-relations-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Manage customer assignments to segments
  name: Emporix Customers Assignments API
  phrasing_intents:
  - id: GET-customer-segment-retrieve-customers
    intent: List customers assigned to a segment
    question: Which customers are assigned to a given customer segment?
  - id: POST-customer-segment-search-customers
    intent: Search customers in a segment
    question: How do I find customers in a segment that match certain criteria?
  - id: GET-customer-segment-retrieve-customer-by-customerId
    intent: Get one customer's segment assignment
    question: How do I check whether a specific customer is in a segment?
  - id: PUT-customer-segment-update-customer-by-customerId
    intent: Add or update a customer in a segment
    question: How do I add a customer to a segment?
  - id: DELETE-customer-segment-remove-customer-by-customerId
    intent: Remove a customer from a segment
    question: How do I take a customer out of a segment?
  - id: GET-customer-segment-retrieve-customer
    intent: Get a B2B customer's segment assignment
    question: How do I check a B2B customer's assignment to a segment?
  - id: PUT-customer-segment-update-customer
    intent: Assign a customer to a segment
    question: Can I add a customer to a segment?
  - id: DELETE-customer-segment-remove-customer
    intent: Remove a B2B customer from a segment
    question: How do I remove a B2B customer from a segment?
  phrasing_ops: 10
  slug: emporix-customers-assignments-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Read imported records.
  name: Emporix Data API
  phrasing_intents:
  - id: GET-importtool-list-data-types
    intent: List imported data types
    question: Which target data types hold imported records for my tenant?
  - id: GET-importtool-search-data-records
    intent: Search imported records by type
    question: How do I find imported records of a given type for my tenant?
  - id: GET-importtool-search-stream-records
    intent: Search records from one import stream
    question: How do I see the records a specific import stream produced?
  phrasing_ops: 3
  slug: emporix-data-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Generate delivery cycles
  name: Emporix Delivery Cycles API
  phrasing_intents:
  - id: POST-shipping-generate-delivery-cycle
    intent: Generate a delivery cycle for a slot
    question: How do I generate a delivery cycle for a specific delivery slot?
  phrasing_ops: 1
  slug: emporix-delivery-cycles-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Manage delivery times
  name: Emporix Delivery Times Management API
  phrasing_intents:
  - id: GET-shipping-list-delivery-times
    intent: List a tenant's delivery times
    question: Which delivery times are defined for my site?
  - id: POST-shipping-create-delivery-time
    intent: Create a delivery time for a shipping zone
    question: How do I set a delivery window for a specific day and zone?
  - id: POST-shipping-create-delivery-times-bulk
    intent: Create many delivery times at once
    question: Can I bulk-create delivery times for several days?
  - id: GET-shipping-retrieve-delivery-time
    intent: Get one delivery time
    question: What slots and cut-off times does a specific delivery time have?
  - id: PUT-shipping-update-delivery-time
    intent: Replace a delivery time
    question: How do I overwrite a delivery time with new slots?
  - id: PATCH-shipping-update-delivery-time
    intent: Update a delivery time
    question: How do I change an existing delivery time for a zone?
  - id: DELETE-shipping-remove-delivery-time
    intent: Delete a delivery time
    question: How do I delete a delivery time and its slots?
  phrasing_ops: 7
  slug: emporix-delivery-times-management-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Manage delivery time slots
  name: Emporix Delivery Times Slots Management API
  phrasing_intents:
  - id: GET-shipping-retrieve-delivery-time-slots
    intent: List the slots of a delivery time
    question: Which time slots are available for a delivery time?
  - id: POST-shipping-create-delivery-time-slot
    intent: Create a slot on a delivery time
    question: How do I add a new time slot to a delivery time?
  - id: DELETE-shipping-remove-all-delivery-times-slots
    intent: Delete all slots of a delivery time
    question: How do I clear every slot from a delivery time?
  - id: get-tenant-delivery-times-deliveryTimeId-slots-slotId
    intent: Get one delivery time slot
    question: What are the details of a specific delivery time slot?
  - id: PUT-shipping-update-delivery-time-slot
    intent: Replace a delivery time slot
    question: How do I fully replace an existing delivery time slot?
  - id: PATCH-shipping-update-delivery-time-slot
    intent: Partially update a delivery time slot
    question: Can I change only a slot's capacity without touching its range?
  - id: DELETE-shipping-remove-delivery-times-slot
    intent: Delete one delivery time slot
    question: How do I remove a single slot from a delivery time?
  phrasing_ops: 7
  slug: emporix-delivery-times-slots-management-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Manage delivery windows
  name: Emporix Delivery Windows API
  phrasing_intents:
  - id: GET-shipping-retrieve-delivery-times-for-delivery-area
    intent: List delivery windows for a delivery area
    question: What delivery windows are available for a given delivery area and cart?
  - id: GET-shipping-retrieve-actual-delivery-window
    intent: Get the actual delivery window for a cart
    question: What delivery window has been assigned to a cart?
  - id: POST-shipping-increase-orders-number-in-delivery-window
    intent: Count an order in a delivery window
    question: How do I increment the order counter for a delivery window in a custom checkout?
  - id: GET-shipping-validate-delivery-window
    intent: Validate a delivery window
    question: Can I check whether a delivery window is still available before adding an order?
  phrasing_ops: 4
  slug: emporix-delivery-windows-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Manage Discounts
  name: Emporix Discounts API
  phrasing_intents:
  - id: POST-cart-apply-discount
    intent: Apply a discount coupon to a cart
    question: How do I apply a coupon code to a shopper's cart?
  - id: DELETE-cart-remove-all-discounts
    intent: Remove all discounts from a cart
    question: How do I clear every coupon from a shopper's cart at once?
  - id: GET-cart-list-all-discounts
    intent: List discounts on a cart
    question: What discounts have been applied to a shopper's cart?
  - id: DELETE-cart-remove-discount
    intent: Remove one discount from a cart
    question: How do I remove a single coupon from a cart by its index?
  phrasing_ops: 4
  slug: emporix-discounts-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Allow option for double opt-in.
  name: Emporix Double opt-in API
  phrasing_intents:
  - id: GET-customer-signup-customer-optin
    intent: Create a customer account with double opt-in
    question: How do I finish creating a customer account using the double opt-in token?
  - id: POST-customer-refresh-token
    intent: Resend an account activation link
    question: Can I resend the account activation link to a customer who lost it?
  phrasing_ops: 2
  slug: emporix-double-opt-in-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Events API from Emporix — 1 operation(s) for events.
  name: Emporix Events API
  phrasing_intents:
  - id: PATCH-webhook-manage-event-subscriptions
    intent: Subscribe or unsubscribe from events
    question: How do I stop receiving certain event fields?
  - id: GET-webhook-list-all-event-subscriptions
    intent: List webhook event subscriptions
    question: Which events is my tenant subscribed to?
  phrasing_ops: 2
  slug: emporix-events-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Run a chain of existing cart operations in one request.
  name: Emporix Execute API
  phrasing_intents:
  - id: POST-cart-execute
    intent: Run a sequence of cart commands in one request
    question: How do I add an item and apply a discount to a cart in a single request?
  phrasing_ops: 1
  slug: emporix-execute-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Export / Import API from Emporix — 4 operation(s) for export / import.
  name: Emporix Export / Import API
  phrasing_intents:
  - id: POST-schema-export-custom-entities
    intent: Export custom entity schemas
    question: How do I export my custom entity types and their schemas to a file?
  - id: POST-schema-import-custom-entites
    intent: Import custom entity schemas
    question: How do I import custom entity types and schemas from a file?
  - id: POST-search-tenant-indexes-export
    intent: Export search index configurations
    question: How do I export the configuration of my search indexes?
  - id: POST-search-tenant-indexes-import
    intent: Import search index configurations
    question: How do I import search index configurations from a file?
  phrasing_ops: 4
  slug: emporix-export-import-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Fee management API from Emporix — 2 operation(s) for fee management.
  name: Emporix Fee management API
  phrasing_intents:
  - id: GET-fee-list-all-fees
    intent: List fees for a tenant
    question: What fees are set up for my tenant?
  - id: POST-fee-create-fee
    intent: Create a fee
    question: How do I add a new fee to a site?
  - id: GET-fee-retrieve-fee
    intent: Get a fee by id
    question: What are the details of a specific fee?
  - id: PUT-fee-update-fee
    intent: Update a fee
    question: How do I change an existing fee?
  - id: DELETE-fee-remove-fee
    intent: Delete a fee
    question: How do I remove a fee?
  phrasing_ops: 5
  slug: emporix-fee-management-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Read Global Configurations
  name: Emporix Global configurations API
  phrasing_intents:
  - id: GET-global-configuration-list-config
    intent: List global configurations
    question: What global configurations are set for my tenant?
  phrasing_ops: 1
  slug: emporix-global-configurations-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Group Assignments API from Emporix — 4 operation(s) for group assignments.
  name: Emporix Group Assignments API
  phrasing_intents:
  - id: POST-iam-add-user-to-group
    intent: Add a user to a group
    question: How do I give a customer user access to a group by adding them to it?
  - id: DELETE-iam-remove-all-users
    intent: Remove every user from a group
    question: How do I clear all members out of a group?
  - id: PUT-iam-update-user-to-group
    intent: Assign a user to a group
    question: How do I assign a user to a group so they get its scopes?
  - id: DELETE-iam-remove-user-from-group
    intent: Remove a user from a group
    question: How do I take a user out of one group?
  - id: DELETE-iam-remove-user-from-all-groups
    intent: Remove a user from all groups
    question: How do I take a user off every group they belong to?
  phrasing_ops: 5
  slug: emporix-group-assignments-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Groups API from Emporix — 4 operation(s) for groups.
  name: Emporix Groups API
  phrasing_intents:
  - id: GET-iam-list-tenant-user-groups
    intent: List all user groups in a tenant
    question: Which user groups exist in my tenant?
  - id: POST-iam-create-user-group
    intent: Create a user group
    question: How do I create a new user group with access controls?
  - id: GET-iam-retrieve-users-group
    intent: Get a user group's details
    question: What are the details of one user group?
  - id: DELETE-iam-remove-user-group
    intent: Delete a user group
    question: How do I delete a user group?
  - id: PUT-iam-update-user-group
    intent: Update or upsert a user group
    question: How do I update an existing user group?
  - id: GET-iam-list-group-access-controls
    intent: List access controls assigned to a group
    question: Which access controls are assigned to a group?
  - id: GET-iam-list-group-users
    intent: List users assigned to a group
    question: Which users are assigned to a particular group?
  phrasing_ops: 7
  slug: emporix-groups-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Manage IAM group assignments to segments
  name: Emporix Groups Assignments API
  phrasing_intents:
  - id: GET-customer-segment-retrieve-groups
    intent: List IAM group assignments for a segment
    question: Which IAM groups are assigned to a customer segment?
  - id: POST-customer-segment-search-groups
    intent: Search group assignments of a segment via POST
    question: Which IAM groups match my filter on a customer segment's assignments, with paging and sorting?
  - id: GET-customer-segment-retrieve-group
    intent: Get one group assignment for a segment
    question: How do I read a single IAM group assignment on a customer segment?
  - id: PUT-customer-segment-update-group
    intent: Assign or update a group on a segment
    question: How do I assign an IAM group to a customer segment?
  - id: DELETE-customer-segment-remove-group
    intent: Remove a group from a segment
    question: How do I remove an IAM group from a customer segment?
  phrasing_ops: 5
  slug: emporix-groups-assignments-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Import and migration API from Emporix — 2 operation(s) for import and migration.
  name: Emporix Import and migration API
  phrasing_intents:
  - id: GET-customer-tenant-retrieve-password-migration-retention
    intent: Get the password migration retention window
    question: How long will legacy password hashes be kept before I have to reset them?
  - id: POST-customer-tenant-configure-password-migration-retention
    intent: Set the password migration retention window
    question: How do I keep legacy passwords around for a set number of days after import?
  - id: DELETE-customer-tenant-remove-password-migration-retention
    intent: Remove the password migration retention configuration
    question: Can I delete the password migration retention configuration?
  - id: POST-customer-tenant-import-customers
    intent: Import customers with legacy passwords
    question: How do I bulk import customers with legacy password hashes?
  phrasing_ops: 4
  slug: emporix-import-and-migration-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Import & Export Agents
  name: Emporix Import/Export API
  phrasing_intents:
  - id: POST-ai-export-agents
    intent: Export agents by ID
    question: Can I export several agents by their IDs?
  - id: POST-ai-import-agents
    intent: Import agents from base64 data
    question: Can I import agents from base64-encoded data?
  phrasing_ops: 2
  slug: emporix-import-export-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Index Jobs API from Emporix — 2 operation(s) for index jobs.
  name: Emporix Index Jobs API
  phrasing_intents:
  - id: GET-search-tenant-jobs
    intent: List index jobs for a tenant
    question: Which index jobs have been run for my tenant?
  - id: GET-search-tenant-jobs-id
    intent: Get one index job
    question: What state is a specific index job in?
  phrasing_ops: 2
  slug: emporix-index-jobs-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Invoice Jobs API from Emporix — 2 operation(s) for invoice jobs.
  name: Emporix Invoice Jobs API
  phrasing_intents:
  - id: POST-invoice-create-job
    intent: Start an invoice creation job
    question: How do I kick off invoice creation for a batch of orders?
  - id: GET-invoice-retrieve-job-and-order
    intent: Check an invoice creation job's status
    question: Which orders were processed by an invoice creation job?
  phrasing_ops: 2
  slug: emporix-invoice-jobs-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Item fee management API from Emporix — 3 operation(s) for item fee management.
  name: Emporix Item fee management API
  phrasing_intents:
  - id: GET-fee-list-item-fees
    intent: List item fees for a tenant
    question: Which item fees are assigned across my site?
  - id: POST-fee-create-item-fee
    intent: Assign fees to an item
    question: How do I charge a handling fee on a specific item?
  - id: GET-fee-list-item-fees-itemYRN
    intent: List fees assigned to an item
    question: What fees are attached to a particular item?
  - id: PUT-fee-add-item-fees-itemYRN
    intent: Add fees to an item
    question: How do I add another fee to an item?
  - id: DELETE-fee-remove-item-fee-with-itemYRN
    intent: Remove all fees from an item
    question: How do I clear every fee off an item?
  - id: DELETE-fee-remove-item-fee-from-itemYRN
    intent: Remove one fee from an item
    question: How do I take a single fee off an item?
  phrasing_ops: 6
  slug: emporix-item-fee-management-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Item fee search API from Emporix — 3 operation(s) for item fee search.
  name: Emporix Item fee search API
  phrasing_intents:
  - id: POST-fee-search-item-fee-by-ProductId
    intent: Look up the fee for one product
    question: What is the fee charged on a single product?
  - id: POST-fee-search-multiple-item-fees-by-productIds
    intent: Look up fees for several products
    question: Can I fetch item fees for a batch of products at once?
  - id: POST-fee-check-item-fee
    intent: Check whether fees apply to items
    question: Has a fee already been applied to these itemYRNs?
  phrasing_ops: 3
  slug: emporix-item-fee-search-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Manage item assignments to segments
  name: Emporix Items Assignments API
  phrasing_intents:
  - id: GET-customer-segment-retrieve-category-trees
    intent: Get category trees for customer segments
    question: How do I get the category trees built from active customer segments?
  - id: GET-customer-segment-retrieve-segments-items
    intent: List all item assignments across segments
    question: Which items are assigned to all my customer segments?
  - id: GET-customer-segment-retrieve-segment-items
    intent: List item assignments for one segment
    question: Which items are assigned to a single customer segment?
  - id: POST-customer-segment-search-items
    intent: Search item assignments in a segment
    question: How do I search the items assigned to a customer segment?
  - id: GET-customer-segment-retrieve-item
    intent: Get one item assignment
    question: How do I look up a single item assignment to a segment?
  - id: PUT-customer-segment-update-item
    intent: Assign or update an item to a segment
    question: How do I assign a product or category to a customer segment?
  - id: DELETE-customer-segment-remove-item
    intent: Remove an item assignment
    question: How do I unassign an item from a customer segment?
  - id: PUT-customer-segment-update-items-bulk
    intent: Assign many items to a segment in one call
    question: Can I assign a batch of products to a customer segment at once?
  phrasing_ops: 9
  slug: emporix-items-assignments-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Manage Jobs
  name: Emporix Job API
  phrasing_intents:
  - id: GET-ai-list-jobs
    intent: List agent jobs
    question: What agent jobs are available in my tenant?
  - id: POST-ai-search-jobs
    intent: Search agent jobs
    question: How do I search agent jobs with a complex query in the request body?
  - id: GET-ai-job
    intent: Get an agent job
    question: How do I fetch one agent job by its ID?
  - id: DELETE-ai-job
    intent: Delete an agent job
    question: How do I delete an agent job?
  phrasing_ops: 4
  slug: emporix-job-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Label API from Emporix — 2 operation(s) for label.
  name: Emporix Label API
  phrasing_intents:
  - id: GET-label-list-labels
    intent: List labels
    question: Which labels are available for my tenant?
  - id: POST-label-create-label
    intent: Create a label
    question: How do I create a new label for my products?
  - id: GET-label-retrieve-label
    intent: Get a label
    question: How do I look up one label by its ID?
  - id: PUT-label-update-label
    intent: Replace a label
    question: How do I fully replace a label's name and description?
  - id: PATCH-label-update-label
    intent: Partially update a label
    question: Can I change just a label's name or description without resending everything?
  - id: DELETE-label-remove-label
    intent: Delete a label
    question: How do I delete a label I no longer use?
  phrasing_ops: 6
  slug: emporix-label-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Legal Entities API from Emporix — 4 operation(s) for legal entities.
  name: Emporix Legal Entities API
  phrasing_intents:
  - id: POST-customer-mgmt-create-legal-entity
    intent: Create a legal entity
    question: How do I register a new company or subsidiary?
  - id: GET-customer-mgmt-list-legal-entities
    intent: List legal entities
    question: Which companies and subsidiaries are registered under my tenant?
  - id: POST-customer-mgmt-search-legal-entities
    intent: Search legal entities with a body query
    question: Can I search legal entities with a POST body query?
  - id: GET-customer-mgmt-retrieve-legal-entity
    intent: Get a legal entity
    question: How do I look up one legal entity by its ID?
  - id: PUT-customer-mgmt-update-legal-entity
    intent: Update a legal entity
    question: How do I change the name or parent of an existing legal entity?
  - id: DELETE-customer-mgmt-remove-legal-entity
    intent: Delete a legal entity
    question: How do I delete a legal entity and its subordinates?
  - id: GET-customer-mgmt-retrieve-legal-entity-parent-hierarchy
    intent: Get a legal entity and its parents
    question: How do I see a legal entity and every parent above it?
  phrasing_ops: 7
  slug: emporix-legal-entities-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Read the tenant's import limits.
  name: Emporix License API
  phrasing_intents:
  - id: GET-importtool-license
    intent: Get a tenant's import limits
    question: What is the maximum number of records my tenant can import per entity?
  phrasing_ops: 1
  slug: emporix-license-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Locations API from Emporix — 7 operation(s) for locations.
  name: Emporix Locations API
  phrasing_intents:
  - id: GET-availability-retrieve-locations-site
    intent: List the locations at a site
    question: What locations are set up at a particular site?
  - id: POST-availability-add-locations-site
    intent: Add a location to a site
    question: How do I add a new location to a site?
  - id: PUT-availability-update-locations-site
    intent: Update the locations at a site
    question: Can I change the locations configured for a site?
  - id: DELETE-availability-remove-location
    intent: Delete a location
    question: How do I delete a location?
  - id: POST-availability-search-locations
    intent: Find where products are located
    question: Where are specific products stored?
  - id: POST-customer-mgmt-create-location
    intent: Create a customer location
    question: How do I add a new location for a company?
  - id: GET-customer-mgmt-list-all-locations
    intent: List all customer locations
    question: What locations are assigned to my company?
  - id: GET-customer-mgmt-retrieve-location
    intent: Get a customer location
    question: How do I look up one company location by ID?
  phrasing_ops: 15
  slug: emporix-locations-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Management Dashboard Users API from Emporix — 4 operation(s) for management dashboard users.
  name: Emporix Management Dashboard Users API
  phrasing_intents:
  - id: GET-iam-list-users-with-groups
    intent: List users and their groups in a tenant
    question: Which employees and customers belong to which groups in my tenant?
  - id: POST-iam-create-user
    intent: Create an employee user in a tenant
    question: How do I add a new employee to the Management Dashboard?
  - id: GET-iam-retrieve-own-user
    intent: Get the currently authenticated user
    question: Which user am I logged in as in the Management Dashboard?
  - id: GET-iam-retrieve-user-and-groups
    intent: Get an employee user and their groups
    question: How do I look up a single employee user by ID?
  - id: PUT-iam-update-user
    intent: Update an employee user's details
    question: How do I change an employee's preferred site or currency?
  - id: DELETE-iam-remove-user-from-md
    intent: Remove a user from the Management Dashboard
    question: How do I revoke a user's Management Dashboard access?
  - id: GET-iam-list-users-with-groups-vendor
    intent: List a vendor's users with groups
    question: How do I see all users under a vendor and the groups they belong to?
  phrasing_ops: 7
  slug: emporix-management-dashboard-users-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Manage MCP Servers
  name: Emporix MCP Server API
  phrasing_intents:
  - id: GET-ai-list-mcp-servers
    intent: List MCP servers in the agentic tenant
    question: Which MCP servers are available in my agentic tenant?
  - id: POST-ai-search-mcp-servers
    intent: Search MCP servers with a query
    question: How do I find an MCP server by name or ID?
  - id: GET-ai-retrieve-mcp-server
    intent: Get one MCP server by ID
    question: What are the details of a specific MCP server?
  - id: PUT-ai-upsert-mcp-server
    intent: Create or replace an MCP server
    question: How do I create a new MCP server?
  - id: PATCH-ai-update-mcp-server
    intent: Partially update an MCP server
    question: Can I disable an MCP server without deleting it?
  - id: DELETE-ai-delete-mcp-server
    intent: Delete an MCP server
    question: How do I delete an MCP server?
  phrasing_ops: 6
  slug: emporix-mcp-server-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Manage Metadata
  name: Emporix Metadata API
  phrasing_intents:
  - id: GET-ai-rag-indexer-retrieve-rag-metadata
    intent: List fields for RAG search
    question: Which fields can I use to create embeddings for RAG search?
  - id: GET-ai-rag-indexer-retrieve-filter-metadata
    intent: List fields for vector search filtering
    question: Which fields can I filter on before RAG retrieval?
  phrasing_ops: 2
  slug: emporix-metadata-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Mixins API from Emporix — 2 operation(s) for mixins.
  name: Emporix Mixins API
  phrasing_intents:
  - id: GET-site-settings-list-site-mixins
    intent: List a site's mixins
    question: Which mixins are attached to my site?
  - id: POST-site-settings-create-site-mixin
    intent: Add a mixin to a site
    question: How do I attach a new mixin to a site?
  - id: GET-site-settings-retrieve-site-mixin
    intent: Get a site mixin
    question: What does a specific mixin on my site contain?
  - id: DELETE-site-settings-remove-site-mixin
    intent: Remove a mixin from a site
    question: How do I detach a mixin from a site?
  - id: PUT-site-settings-update-site-mixin
    intent: Replace a site mixin
    question: How do I overwrite a site mixin's entire definition?
  - id: PATCH-site-settings-update-site-mixin
    intent: Partially update a site mixin
    question: Can I change just one field of a site mixin?
  phrasing_ops: 6
  slug: emporix-mixins-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Read LLM models from supported providers
  name: Emporix Model API
  phrasing_intents:
  - id: GET-ai-list-models
    intent: List LLM models from supported providers
    question: Which LLM models from OpenAI, Anthropic and Google are available to me?
  phrasing_ops: 1
  slug: emporix-model-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Manage OAuth configurations (Preview)
  name: Emporix OAuth API
  phrasing_intents:
  - id: GET-ai-list-oauths
    intent: List OAuth configurations for an agent tenant
    question: Which OAuth configurations are set up for my agent tenant?
  - id: POST-ai-search-oauths
    intent: Search OAuth configurations for agents
    question: Which OAuth configurations are set up for my agentic AI tenant?
  - id: GET-ai-retrieve-oauth
    intent: Get an agent OAuth configuration
    question: What are the details of one OAuth configuration for my agent?
  - id: PUT-ai-upsert-oauth
    intent: Create or replace an OAuth configuration for an agent tenant
    question: How do I register a client credentials OAuth config for an agent?
  - id: PATCH-ai-update-oauth
    intent: Partially update an OAuth configuration for an agent tenant
    question: Can I disable an agent OAuth config without deleting it?
  - id: DELETE-ai-delete-oauth
    intent: Delete an OAuth configuration for an agent tenant
    question: Can I delete an agent OAuth config that an agent still uses?
  phrasing_ops: 6
  slug: emporix-oauth-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Manage customer orders. **Authentication:** Standard is customer token (Bearer). Alternatively, use access token (client credentials) together with the `saas-token` header.
  name: Emporix Orders (Customer-managed) API
  phrasing_intents:
  - id: getOrderV2ByTenantOrders
    intent: List a customer's orders
    question: What orders has my customer account placed?
  - id: GET-order-retrieve-order-storefront
    intent: Get a customer order
    question: What are the details of one order my customer placed?
  - id: GET-order-retrieve-transitions
    intent: List a customer's order status transitions
    question: Which status changes can I make on my order?
  - id: POST-order-update-order-transition-storefront
    intent: Decline a customer's order
    question: Can a customer decline an order they placed?
  - id: GET-order-retrieve-legal-entity-orders
    intent: List orders for a legal entity
    question: Which orders belong to a particular legal entity of my customer?
  - id: GET-order-retrieve-legal-entity-order
    intent: Get an order for a legal entity
    question: What are the details of one order under a legal entity?
  phrasing_ops: 6
  slug: emporix-orders-customer-managed-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Manage tenant orders.
  name: Emporix Orders (Tenant-managed) API
  phrasing_intents:
  - id: GET-order-retrieve-tenant-orders
    intent: List a tenant's orders
    question: How do I list all orders for a tenant?
  - id: POST-order-create-order-employee
    intent: Create an order on behalf of a customer
    question: How do I create an order for a customer through checkout?
  - id: GET-order-retrieve-specific-orders
    intent: Count orders matching a query
    question: How many orders match a given search?
  - id: POST-order-tenant-orders-search
    intent: Search a tenant's orders
    question: How do I search a tenant's orders by a field?
  - id: GET-order-retrieve-order-employee
    intent: Get a specific order
    question: How do I look up one order by its ID?
  - id: PUT-order-update-order
    intent: Replace an order's entries and totals
    question: How do I replace all entries and totals on an order?
  - id: PATCH-order-partial-update-order
    intent: Change an order's line items or payments
    question: How do I partially update items or payments on an order?
  - id: DELETE-order-remove-order
    intent: Delete an order
    question: How do I delete an order?
  phrasing_ops: 14
  slug: emporix-orders-tenant-managed-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Own session context modification API from Emporix — 2 operation(s) for own session context modification.
  name: Emporix Own session context modification API
  phrasing_intents:
  - id: DELETE-session-context-remove-attribute-sessionId
    intent: Remove an attribute from my session context
    question: Can I clear one custom attribute from my own session context?
  - id: POST-session-context-add-attribute-own-sessionId
    intent: Add an attribute to my session context
    question: How do I attach a custom attribute to my own session context in Emporix?
  phrasing_ops: 2
  slug: emporix-own-session-context-modification-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Own session management API from Emporix — 1 operation(s) for own session management.
  name: Emporix Own session management API
  phrasing_intents:
  - id: GET-session-context-retrieve-session-context-by-sessionId
    intent: Get my own session context
    question: What session context does the storefront use for my current session?
  - id: PATCH-session-context-update-attribute-sessionId-storefront
    intent: Update the own session context
    question: How do I change the currency on my own session?
  phrasing_ops: 2
  slug: emporix-own-session-management-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Payment API from Emporix — 4 operation(s) for payment.
  name: Emporix Payment API
  phrasing_intents:
  - id: POST-payment-gateway-authorize-payment
    intent: Authorize a payment
    question: How do I authorize a customer's card before capturing it?
  - id: POST-payment-gateway-capture-payment
    intent: Capture an authorized payment
    question: How do I capture the funds from a payment I authorized?
  - id: POST-payment-gateway-refund-payment
    intent: Refund a captured payment
    question: How do I refund a customer after capturing their payment?
  - id: POST-payment-gateway-cancel-payment
    intent: Cancel an authorized payment
    question: How do I cancel a payment that was authorized but not captured?
  phrasing_ops: 4
  slug: emporix-payment-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Payment - frontend API from Emporix — 2 operation(s) for payment - frontend.
  name: Emporix Payment - frontend API
  phrasing_intents:
  - id: POST-payment-gateway-initialize-payment-frontend
    intent: Initialize a payment from the frontend
    question: How does the frontend start a payment with a token?
  - id: POST-payment-gateway-authorize-payment-frontend
    intent: Authorize a payment from the frontend
    question: How does the frontend confirm a payment after 3D Secure?
  phrasing_ops: 2
  slug: emporix-payment-frontend-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Payment mode API from Emporix — 2 operation(s) for payment mode.
  name: Emporix Payment mode API
  phrasing_intents:
  - id: POST-payment-gateway-create-payment-mode
    intent: Create a payment mode
    question: How do I add a new payment method like card or bank transfer?
  - id: GET-payment-gateway-list-payment-modes
    intent: List payment modes for a tenant
    question: Which payment methods are configured for my tenant?
  - id: GET-payment-gateway-retrieve-payment-mode
    intent: Get a payment mode
    question: What configuration does one payment mode have?
  - id: PUT-payment-gateway-update-payment-mode
    intent: Update a payment mode
    question: How do I deactivate a payment mode?
  - id: DELETE-payment-gateway-remove-payment-mode
    intent: Delete a payment mode
    question: How do I remove a payment method I no longer accept?
  phrasing_ops: 5
  slug: emporix-payment-mode-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Payment mode - frontend API from Emporix — 2 operation(s) for payment mode - frontend.
  name: Emporix Payment mode - frontend API
  phrasing_intents:
  - id: GET-payment-gateway-list-payment-modes-frontend
    intent: List a tenant's payment modes
    question: Which payment methods are configured for my tenant?
  - id: GET-payment-gateway-retrieve-payment-mode-frontend
    intent: Get one payment mode
    question: How do I fetch a single payment mode's public config?
  phrasing_ops: 2
  slug: emporix-payment-mode-frontend-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Permissions API from Emporix — 2 operation(s) for permissions.
  name: Emporix Permissions API
  phrasing_intents:
  - id: GET-iam-list-all-tenant-permissions
    intent: List all permissions for a tenant
    question: Which permissions are available to my tenant?
  - id: GET-iam-retrieve-permission-by-permissionId
    intent: Get a permission
    question: What does a specific permission allow?
  phrasing_ops: 2
  slug: emporix-permissions-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Price lists API from Emporix — 3 operation(s) for price lists.
  name: Emporix Price lists API
  phrasing_intents:
  - id: GET-price-retrieve-price-lists
    intent: List price lists
    question: Which price lists exist for my tenant?
  - id: POST-price-create-price-list
    intent: Create a price list
    question: How do I create a new price list for my tenant?
  - id: POST-price-search-price-lists
    intent: Search price lists
    question: Can I search price lists by name or country?
  - id: GET-price-retrieve-price-list
    intent: Get a price list
    question: What are the details of one price list?
  - id: PUT-price-update-price-list
    intent: Update or create a price list
    question: Can I create a price list by ID if it doesn't exist yet?
  - id: DELETE-price-remove-price-list
    intent: Delete a price list
    question: What happens to prices when I delete a price list?
  phrasing_ops: 6
  slug: emporix-price-lists-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Price matching API from Emporix — 2 operation(s) for price matching.
  name: Emporix Price matching API
  phrasing_intents:
  - id: POST-price-match-prices
    intent: Match prices for site and location
    question: What is the cheapest price for these items at a specific site and location?
  - id: POST-price-match-prices-by-context
    intent: Match prices from session context
    question: Can I match prices using the customer's session context instead of specifying a site?
  phrasing_ops: 2
  slug: emporix-price-matching-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Price models API from Emporix — 2 operation(s) for price models.
  name: Emporix Price models API
  phrasing_intents:
  - id: POST-price-create-price-model
    intent: Create a price model
    question: How do I define a new way to price products in a market?
  - id: GET-price-list-price-models
    intent: List price models
    question: Which price models are defined for my tenant?
  - id: GET-price-retrieve-price-model
    intent: Get a price model
    question: What tier definition and measurement unit does one price model use?
  - id: PUT-price-update-price-model
    intent: Update or create a price model
    question: Can I create a price model by its ID if it doesn't exist yet?
  - id: DELETE-price-remove-price-model
    intent: Delete a price model
    question: How do I delete a price model that has prices assigned to it?
  phrasing_ops: 5
  slug: emporix-price-models-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Prices API from Emporix — 4 operation(s) for prices.
  name: Emporix Prices API
  phrasing_intents:
  - id: POST-price-create-price
    intent: Create a price for a product
    question: How do I create a price for a product in a tenant?
  - id: GET-price-list-all-prices
    intent: List all prices for a tenant
    question: How do I get every price assigned to my tenant?
  - id: POST-price-create-multiple-prices
    intent: Create many prices at once
    question: How do I bulk create prices for several products?
  - id: PUT-price-update-multiple-prices
    intent: Upsert many prices in one request
    question: Can I update or create several prices in a single request?
  - id: GET-price-retrieve-price
    intent: Get a price's details
    question: What are the details of one price?
  - id: PUT-price-update-price
    intent: Update or create a price
    question: How do I change an existing price or create it if it doesn't exist?
  - id: DELETE-price-remove-price
    intent: Delete a price
    question: How do I delete a price?
  - id: POST-price-search-prices
    intent: Find prices for a list of products
    question: How do I get prices for a list of products?
  phrasing_ops: 8
  slug: emporix-prices-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Prices assigned to price lists API from Emporix — 4 operation(s) for prices assigned to price lists.
  name: Emporix Prices assigned to price lists API
  phrasing_intents:
  - id: GET-price-list-prices-in-price-list
    intent: List prices assigned to a price list
    question: Which prices are assigned to a particular price list?
  - id: POST-price-create-price-in-price-list
    intent: Add a price to a price list
    question: How do I add a new price to a price list?
  - id: DELETE-price-remove-multiple-prices-from-price-list
    intent: Delete many prices from a price list
    question: How do I remove several prices from a price list in one request?
  - id: POST-price-create-multiple-prices-for-price-list
    intent: Create many prices in a price list
    question: How do I add several new prices to a price list at once?
  - id: PUT-price-update-multiple-prices-in-price-list
    intent: Upsert many prices in a price list
    question: Can I update or create several prices in a price list in one request?
  - id: POST-price-search-prices-in-price-list
    intent: Search prices assigned to a price list
    question: Can I search the prices on a price list with a query?
  - id: GET-price-retrieve-prices-from-price-list
    intent: Get a price list's price details
    question: How do I look up one price that belongs to a price list?
  - id: PUT-price-update-price-in-price-list
    intent: Update or create a price in a price list
    question: How do I update an existing price on a price list?
  phrasing_ops: 9
  slug: emporix-prices-assigned-to-price-lists-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Product fees management API from Emporix — 2 operation(s) for product fees management.
  name: Emporix Product fees management API
  phrasing_intents:
  - id: GET-fee-list-product-fees
    intent: List a product's fees
    question: What fees are set on a product?
  - id: PUT-fee-add-product-fees
    intent: Add fees to a product
    question: How do I attach several fees to a product?
  - id: DELETE-fee-remove-all-product-fees
    intent: Remove all fees from a product
    question: How do I clear every fee from a product?
  - id: DELETE-fee-remove-product-fee
    intent: Remove one fee from a product
    question: How do I take a single fee off a product?
  phrasing_ops: 4
  slug: emporix-product-fees-management-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Manage product templates. Product templates define a set of attributes which are common for all product instances based on that template.
  name: Emporix Product Templates API
  phrasing_intents:
  - id: GET-product-list-templates
    intent: List product templates
    question: Which product templates are defined for my tenant?
  - id: POST-product-create-template
    intent: Create a product template
    question: How do I define a reusable set of attributes for products?
  - id: GET-product-retrieve-template
    intent: Get a product template
    question: What attributes does one product template define?
  - id: PUT-product-update-template
    intent: Replace a product template
    question: Does updating a product template create a new version?
  - id: DELETE-product-remove-template
    intent: Delete a product template
    question: Can I delete a product template that is still used in products?
  phrasing_ops: 5
  slug: emporix-product-templates-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: 'Manage products. Supported product types include: - `BASIC` — standalone products - `BUNDLE` — groups of products sold together - `PARENT_VARIANT` — products with automatically generated variants defi'
  name: Emporix Products API
  phrasing_intents:
  - id: POST-product-search-products
    intent: Search a tenant's products
    question: How do I find a product in my tenant's product catalog?
  - id: GET-product-list-products
    intent: List products
    question: What products exist in my tenant?
  - id: POST-product-create-product
    intent: Create a product
    question: How do I add a new product to my tenant?
  - id: POST-product-create-bulk-products
    intent: Create products in bulk
    question: How do I import a batch of new products at once?
  - id: PUT-product-update-bulk-products
    intent: Upsert products in bulk
    question: How do I update or create many products in one request?
  - id: POST-product-trigger-dynamic-variant-recalculation
    intent: Recalculate dynamic variant trees
    question: How do I rebuild variant trees after bulk product ingestion?
  - id: GET-product-list-recalculation-jobs
    intent: List dynamic variant recalculation jobs
    question: Which variant recalculation jobs have run in my tenant?
  - id: GET-product-get-recalculation-job
    intent: Check a variant recalculation job
    question: Has a variant recalculation job finished?
  phrasing_ops: 12
  slug: emporix-products-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Public Configuration API from Emporix — 2 operation(s) for public configuration.
  name: Emporix Public Configuration API
  phrasing_intents:
  - id: GET-indexing-list-public-configs
    intent: List public configurations for a tenant
    question: Which index providers are configured for my tenant?
  - id: GET-indexing-retrieve-public-config
    intent: Get one public configuration
    question: How do I read a single public configuration for a provider?
  phrasing_ops: 2
  slug: emporix-public-configuration-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Quote history API from Emporix — 1 operation(s) for quote history.
  name: Emporix Quote history API
  phrasing_intents:
  - id: GET-quote-retrieve-quote-history
    intent: Get the change history of a quote
    question: What changes were made to a specific quote over time?
  phrasing_ops: 1
  slug: emporix-quote-history-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Quote management API from Emporix — 2 operation(s) for quote management.
  name: Emporix Quote management API
  phrasing_intents:
  - id: GET-quote-list-quotes
    intent: List quotes
    question: Which quotes are available to me in my tenant?
  - id: POST-quote-create-quote
    intent: Create a quote
    question: How do I create a quote from a cart?
  - id: GET-quote-retrieve-quote
    intent: Get a quote
    question: Can I fetch one quote by its ID?
  - id: PATCH-quote-update-quote
    intent: Partially update a quote
    question: Can I add or remove items from an existing quote?
  - id: DELETE-quote-remove-quote
    intent: Delete a quote
    question: Can I delete a quote I no longer need?
  phrasing_ops: 5
  slug: emporix-quote-management-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Quote pdf API from Emporix — 1 operation(s) for quote pdf.
  name: Emporix Quote pdf API
  phrasing_intents:
  - id: POST-quote-generate-quote-pdf
    intent: Generate a quote PDF
    question: How do I download a PDF of a quote for a customer?
  phrasing_ops: 1
  slug: emporix-quote-pdf-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Quote reason API from Emporix — 2 operation(s) for quote reason.
  name: Emporix Quote reason API
  phrasing_intents:
  - id: POST-quote-create-quote-reason
    intent: Create a reason for a quote status change
    question: How do I add a reason a customer can give when declining a quote?
  - id: GET-quote-list-reasons
    intent: List reasons for changing quote status
    question: What reasons can a merchant give when declining a quote?
  - id: GET-quote-retrieve-reason
    intent: Get a quote reason by ID
    question: What code and message does a specific quote reason have?
  - id: PUT-quote-update-reason
    intent: Update a quote reason
    question: Can I change the message on an existing quote reason?
  - id: DELETE-quote-remove-reason
    intent: Remove a reason for a quote status change
    question: How do I remove a reason I gave for changing a quote's status?
  phrasing_ops: 5
  slug: emporix-quote-reason-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Redeem Options Management API from Emporix — 2 operation(s) for redeem options management.
  name: Emporix Redeem Options Management API
  phrasing_intents:
  - id: POST-reward-points-create-redeem-options
    intent: Create a reward points redemption option
    question: How do I let customers exchange points for a coupon?
  - id: GET-reward-points-list-redeem-options
    intent: List reward points redemption options
    question: Which reward points redemption options are available to customers?
  - id: DELETE-reward-points-remove-redeem-option
    intent: Delete a reward points redemption option
    question: How do I remove a redemption option from a tenant's reward program?
  - id: PUT-reward-points-update-redeem-option
    intent: Update a reward points redemption option
    question: Can I change the points cost of an existing redemption option?
  phrasing_ops: 4
  slug: emporix-redeem-options-management-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Reference API from Emporix — 2 operation(s) for reference.
  name: Emporix Reference API
  phrasing_intents:
  - id: POST-schema-create-reference
    intent: Create a reference and upload its file
    question: How do I upload a file and create a reference for it?
  - id: GET-schema-retrieve-references
    intent: List references in a tenant
    question: What references exist in my tenant?
  - id: GET-schema-retrieve-reference
    intent: Get one reference
    question: How do I fetch a single reference by ID?
  - id: DELETE-schema-remove-reference
    intent: Delete a reference
    question: How do I delete a reference?
  - id: PUT-schema-update-reference
    intent: Update a reference and its file
    question: Can I replace the file on an existing reference?
  phrasing_ops: 5
  slug: emporix-reference-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Referral Coupon Management API from Emporix — 1 operation(s) for referral coupon management.
  name: Emporix Referral Coupon Management API
  phrasing_intents:
  - id: GET-coupon-retrieve-referral-coupon
    intent: Get a customer's referral coupon
    question: What discount code has a customer been given for referrals?
  - id: POST-coupon-create-referral-coupon-code
    intent: Create a customer's referral coupon
    question: How do I generate a referral coupon code for a customer?
  phrasing_ops: 2
  slug: emporix-referral-coupon-management-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Regions API from Emporix — 2 operation(s) for regions.
  name: Emporix Regions API
  phrasing_intents:
  - id: GET-country-list-all-regions
    intent: List regions for a tenant
    question: Which regions exist for a given tenant?
  - id: GET-country-retrieve-region
    intent: Get a region by code
    question: How do I look up one region by its code?
  phrasing_ops: 2
  slug: emporix-regions-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Invoke Reindex
  name: Emporix Reindex API
  phrasing_intents:
  - id: GET-ai-rag-indexer-reindex
    intent: Reindex RAG entities for a tenant
    question: How do I reindex all orders or products for RAG in a tenant?
  - id: POST-indexing-reindex
    intent: Reindex products for a tenant
    question: How do I reindex all products for a tenant?
  - id: POST-indexing-reindex-jobs
    intent: Create a reindex job for a tenant
    question: How do I start a reindex job for products or orders?
  - id: GET-indexing-reindex-jobs
    intent: List reindex jobs for a tenant
    question: What reindex jobs have run for my tenant?
  - id: GET-indexing-reindex-jobs-reindex-job-id
    intent: Get a reindex job
    question: How do I check the status of a reindex job?
  phrasing_ops: 5
  slug: emporix-reindex-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Resources API from Emporix — 2 operation(s) for resources.
  name: Emporix Resources API
  phrasing_intents:
  - id: GET-iam-list-tenant-resources
    intent: List a tenant's resources
    question: What resources exist in my tenant?
  - id: GET-iam-retrieve-resource
    intent: Get a resource
    question: How do I look up one resource by ID?
  phrasing_ops: 2
  slug: emporix-resources-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Returns API from Emporix — 2 operation(s) for returns.
  name: Emporix Returns API
  phrasing_intents:
  - id: POST-returns-create-return
    intent: Create a return document
    question: How do I create a return document for a customer?
  - id: GET-returns-list-returns
    intent: List return documents
    question: Which return documents have been submitted in my tenant?
  - id: GET-returns-retrieve-return
    intent: Get a return document
    question: What are the details of one return document?
  - id: PUT-returns-update-return
    intent: Replace a return document
    question: How do I overwrite a return document with new values?
  - id: DELETE-returns-remove-return
    intent: Delete a return document
    question: How do I delete a return document?
  - id: PATCH-returns-update-return
    intent: Partially update a return document
    question: Can I change just the status of a return without resending it?
  phrasing_ops: 6
  slug: emporix-returns-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Reward Points Management API from Emporix — 5 operation(s) for reward points management.
  name: Emporix Reward Points Management API
  phrasing_intents:
  - id: GET-reward-points-retrieve-rewards-summary
    intent: Summarize reward points across all customers
    question: How many reward points have been added and redeemed across the whole tenant?
  - id: GET-reward-points-fetch-customer-reward-points
    intent: Get a customer's reward points balance
    question: How many reward points does a specific customer have?
  - id: POST-reward-points-create-customer-reward-entry
    intent: Create a reward points entry for a customer
    question: How do I add a new reward points entry for a customer?
  - id: DELETE-reward-points-remove-customer-reward-entry
    intent: Delete a customer's reward points entry
    question: How do I remove a reward points entry from a customer?
  - id: GET-reward-points-retrieve-customer-reward-summary
    intent: Summarize a customer's reward points
    question: How many points has a customer added and redeemed?
  - id: POST-reward-points-add-customer-reward-points
    intent: Add reward points to a customer
    question: How do I give a customer more reward points?
  - id: POST-reward-points-redeem-customer-points
    intent: Redeem reward points for a customer
    question: How do I redeem reward points for a customer?
  phrasing_ops: 7
  slug: emporix-reward-points-management-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Roles API from Emporix — 2 operation(s) for roles.
  name: Emporix Roles API
  phrasing_intents:
  - id: GET-iam-list-tenant-roles
    intent: List roles for a tenant
    question: What roles are available to my tenant?
  - id: GET-iam-retrieve-role-by-roleId
    intent: Get a role
    question: What permissions does a specific role grant?
  phrasing_ops: 2
  slug: emporix-roles-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Trigger, monitor, and cancel import runs.
  name: Emporix Runs API
  phrasing_intents:
  - id: POST-importtool-trigger-run
    intent: Trigger an import run
    question: How do I kick off an import run for a configuration?
  - id: GET-importtool-list-runs
    intent: List a configuration's import runs
    question: What runs have been executed for an import configuration?
  - id: GET-importtool-get-run
    intent: Get an import run's status
    question: What is the current status of an import run?
  - id: GET-importtool-stream-run-events
    intent: Stream an import run's progress
    question: Can I watch an import run's progress in real time?
  - id: POST-importtool-cancel-run
    intent: Cancel an import run
    question: How do I stop an import run that is still running?
  - id: GET-importtool-list-run-errors
    intent: List errors from an import run
    question: Which records failed during an import run?
  - id: GET-importtool-list-run-diagnostics
    intent: List feed-quality rows from a run
    question: Which source rows had duplicate keys or unresolved parents in an import run?
  - id: GET-importtool-download-run-diagnostics-csv
    intent: Download feed-quality rows as CSV
    question: Can I download the feed-quality rows from a run as a CSV file?
  phrasing_ops: 9
  slug: emporix-runs-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Saved Searches API from Emporix — 3 operation(s) for saved searches.
  name: Emporix Saved Searches API
  phrasing_intents:
  - id: GET-search-tenant-queries
    intent: List all saved searches across a tenant
    question: What saved searches exist across every custom schema type in my tenant?
  - id: GET-search-tenant-type-queries
    intent: List saved searches for one custom schema type
    question: Which saved searches are defined for a particular custom schema type?
  - id: PUT-search-tenant-type-queries-id
    intent: Create or replace a saved search
    question: How do I save a new search as a named saved search?
  - id: GET-search-tenant-type-queries-id
    intent: Get one saved search
    question: How do I fetch a single saved search by its ID?
  - id: DELETE-search-tenant-type-queries-id
    intent: Delete a saved search
    question: How do I remove a saved search I no longer need?
  phrasing_ops: 5
  slug: emporix-saved-searches-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Read and set a configuration's run schedule.
  name: Emporix Schedules API
  phrasing_intents:
  - id: GET-importtool-get-schedule
    intent: Get a configuration's cron schedule
    question: What cron schedule is set on an import configuration?
  - id: PUT-importtool-schedule-job
    intent: Schedule a configuration to run automatically
    question: How do I make an import configuration run on a cron schedule?
  - id: deleteSchedule
    intent: Remove a configuration's automatic schedule
    question: How do I stop a configuration from running automatically?
  phrasing_ops: 3
  slug: emporix-schedules-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Schema API from Emporix — 3 operation(s) for schema.
  name: Emporix Schema API
  phrasing_intents:
  - id: POST-schema-create-schema
    intent: Create a schema from attributes
    question: How do I create a new schema from its attributes?
  - id: GET-schema-retrieve-schemas
    intent: List a tenant's schemas
    question: What schemas exist in my tenant?
  - id: GET-schema-retrieve-schema
    intent: Get one schema
    question: How do I fetch a single schema by ID?
  - id: DELETE-schema-remove-schema
    intent: Delete a schema
    question: How do I delete a schema from the database?
  - id: PUT-schema-update-schema
    intent: Update a schema
    question: How do I update an existing schema and release a new version?
  - id: POST-schema-parse-schema-file
    intent: Parse a JSON Schema file
    question: How do I validate a JSON Schema file before creating a schema?
  phrasing_ops: 6
  slug: emporix-schema-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Scopes API from Emporix — 2 operation(s) for scopes.
  name: Emporix Scopes API
  phrasing_intents:
  - id: GET-iam-list-tenant-scopes
    intent: List a tenant's scopes
    question: Which scopes are defined for my tenant?
  - id: GET-iam-retrieve-scope
    intent: Get a scope's details
    question: What domain and description does a given scope have?
  - id: PUT-iam-upsert-custom-scope
    intent: Create or update a custom scope
    question: How do I create a custom scope for a domain?
  - id: DELETE-iam-delete-custom-scope
    intent: Delete a custom scope
    question: How do I delete a custom scope?
  phrasing_ops: 4
  slug: emporix-scopes-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Search API from Emporix — 2 operation(s) for search.
  name: Emporix Search API
  phrasing_intents:
  - id: POST-approval-search-users
    intent: Find users who can approve a resource
    question: Which users in my tenant can be assigned as approvers for a purchase order?
  - id: POST-search-tenant-type
    intent: Search documents of a type
    question: How do I search documents of a custom schema type in my tenant?
  phrasing_ops: 2
  slug: emporix-search-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Search Indexes API from Emporix — 3 operation(s) for search indexes.
  name: Emporix Search Indexes API
  phrasing_intents:
  - id: GET-search-tenant-indexes
    intent: List all search indexes on a tenant
    question: Which search indexes exist across every custom schema type on my tenant?
  - id: GET-search-tenant-type-indexes
    intent: List search indexes for one schema type
    question: What search indexes exist for a single custom schema type?
  - id: PUT-search-tenant-type-indexes-id
    intent: Create or update a search index
    question: How do I create a search index for a custom schema type?
  - id: GET-search-tenant-type-indexes-id
    intent: Get one search index
    question: How do I look up a single search index by id?
  - id: DELETE-search-tenant-type-indexes-id
    intent: Delete a search index
    question: How do I delete a search index?
  phrasing_ops: 5
  slug: emporix-search-indexes-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Manage segments
  name: Emporix Segments API
  phrasing_intents:
  - id: POST-customer-segment-create-segment
    intent: Create a customer segment
    question: How do I create a new customer segment?
  - id: GET-customer-segment-retrieve-segments
    intent: List all customer segments
    question: What customer segments exist in my tenant?
  - id: POST-customer-segment-search-segments
    intent: Search customer segments
    question: Which customer segments match a set of criteria?
  - id: GET-customer-segment-retrieve-own-segments
    intent: List segments assigned to me
    question: Which customer segments are assigned to my customer?
  - id: GET-customer-segment-retrieve-segment
    intent: Get one customer segment
    question: What are the details of a specific customer segment?
  - id: PUT-customer-segment-update-segment
    intent: Upsert a customer segment
    question: How do I update a customer segment or create it if it doesn't exist?
  - id: PATCH-customer-segment-update-segment
    intent: Patch a customer segment
    question: Can I partially update a customer segment without resending it all?
  - id: DELETE-customer-segment-remove-segment
    intent: Delete a customer segment
    question: How do I delete a customer segment?
  phrasing_ops: 12
  slug: emporix-segments-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Sequential IDs management API from Emporix — 6 operation(s) for sequential ids management.
  name: Emporix Sequential IDs management API
  phrasing_intents:
  - id: GET-sequential-id-retrieve-tenant-schemas
    intent: List a tenant's sequence schemas
    question: Which sequence schemas exist for my tenant?
  - id: POST-sequential-id-create-tenant-schema
    intent: Create a sequence schema
    question: How do I create a new order number sequence?
  - id: GET-sequential-id-retrieve-schema
    intent: Get one sequence schema
    question: What are the settings of a specific sequence schema?
  - id: DELETE-sequential-id-remove-schema
    intent: Delete a sequence schema
    question: How do I remove an ID format I no longer use?
  - id: POST-sequential-id-activate-schema
    intent: Activate a sequence schema
    question: How do I make a sequence schema active?
  - id: GET-sequential-id-retrieve-schema-types
    intent: List a tenant's sequence schema types
    question: What sequence schema types does my tenant have?
  - id: POST-sequential-id-create-schema-type-nextId
    intent: Get the next ID for a schema type
    question: What is the next order number for a site?
  - id: POST-sequential-id-create-schema-types-nextIds
    intent: Generate a batch of next sequential IDs
    question: Can I get several next IDs for my sequence schemas in a single batch call?
  phrasing_ops: 8
  slug: emporix-sequential-ids-management-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Service Access Token API from Emporix — 1 operation(s) for service access token.
  name: Emporix Service Access Token API
  phrasing_intents:
  - id: POST-oauth-request-client-credentials
    intent: Request a service access token
    question: How do I get a service access token for my client?
  phrasing_ops: 1
  slug: emporix-service-access-token-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Session context modification API from Emporix — 2 operation(s) for session context modification.
  name: Emporix Session context modification API
  phrasing_intents:
  - id: DELETE-session-context-remove-attribute
    intent: Remove an attribute from a session context
    question: How do I clear one custom attribute from a shopper's session context?
  - id: POST-session-context-add-attribute-sessionId
    intent: Add an attribute to a session context
    question: How do I attach custom context to a shopper's session?
  phrasing_ops: 2
  slug: emporix-session-context-modification-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Session management API from Emporix — 1 operation(s) for session management.
  name: Emporix Session management API
  phrasing_intents:
  - id: GET-session-context-retrieve-session-context
    intent: Get a session context
    question: How do I read the session context for a customer's session?
  - id: PUT-session-context-update-session-context
    intent: Update a session context
    question: How do I update a session context with its version number?
  phrasing_ops: 2
  slug: emporix-session-management-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Manage shipping costs
  name: Emporix Shipping Cost API
  phrasing_intents:
  - id: POST-shipping-calculate-shipping-cost
    intent: Calculate the full shipping cost quote
    question: How much will shipping cost to a destination for a given cart total?
  - id: POST-shipping-calculate-min-shipping-cost
    intent: Get the minimum shipping cost for an order
    question: What is the cheapest ship-from and ship-to pairing for my cart?
  - id: POST-shipping-calculate-slot-shipping-cost
    intent: Calculate shipping cost for a delivery slot
    question: How much does shipping cost for a specific delivery slot?
  phrasing_ops: 3
  slug: emporix-shipping-cost-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Manage shipping groups
  name: Emporix Shipping Groups API
  phrasing_intents:
  - id: POST-shipping-create-shipping-group
    intent: Create a shipping group
    question: How do I add a new delivery group to a site?
  - id: GET-shipping-list-shipping-groups
    intent: List shipping groups for a site
    question: Which shipping groups are set up for a site?
  - id: GET-shipping-retrieve-shipping-group
    intent: Get a shipping group
    question: What are the details of one shipping group?
  - id: PUT-shipping-update-shipping-group
    intent: Update a shipping group
    question: How do I rename an existing shipping group?
  - id: DELETE-shipping-remove-shipping-group
    intent: Delete a shipping group
    question: How do I remove a shipping group I no longer use?
  phrasing_ops: 5
  slug: emporix-shipping-groups-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Manage shipping methods
  name: Emporix Shipping Methods API
  phrasing_intents:
  - id: POST-shipping-create-shipping-method
    intent: Create a shipping method
    question: How do I add a new shipping method to a zone?
  - id: GET-shipping-list-all-shipping-methods
    intent: List shipping methods for a zone
    question: Which shipping methods are available in a given shipping zone?
  - id: GET-shipping-retrieve-shipping-method
    intent: Get a shipping method
    question: What are the details of one shipping method?
  - id: PUT-shipping-update-shipping-method
    intent: Replace a shipping method
    question: How do I fully replace a shipping method's fees and name?
  - id: PATCH-shipping-update-shipping-method
    intent: Partially update a shipping method
    question: Can I deactivate a shipping method without replacing it?
  - id: DELETE-shipping-remove-shipping-method
    intent: Delete a shipping method
    question: How do I remove a shipping method from a zone?
  phrasing_ops: 6
  slug: emporix-shipping-methods-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Manage shipping zones
  name: Emporix Shipping Zones API
  phrasing_intents:
  - id: POST-shipping-create-shipping-zone
    intent: Create a shipping zone
    question: How do I add a new shipping zone for a site?
  - id: GET-shipping-list-shipping-zones
    intent: List all shipping zones for a site
    question: Which shipping zones are set up for my site?
  - id: GET-shipping-retrieve-shipping-zone
    intent: Get a shipping zone
    question: What destinations and methods belong to one shipping zone?
  - id: PUT-shipping-update-shipping-zone
    intent: Replace a shipping zone fully
    question: Can I replace every destination and method in a shipping zone at once?
  - id: PATCH-shipping-update-shipping-zone
    intent: Change a shipping zone's destinations
    question: Can I change which countries a shipping zone ships to without rewriting the rest?
  - id: DELETE-shipping-remove-shipping-zone
    intent: Remove a shipping zone
    question: How do I delete a shipping zone?
  phrasing_ops: 6
  slug: emporix-shipping-zones-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Shopping Lists API from Emporix — 2 operation(s) for shopping lists.
  name: Emporix Shopping Lists API
  phrasing_intents:
  - id: POST-shopping-list-create-shopping-list
    intent: Create a shopping list
    question: How do I create a new shopping list for a customer?
  - id: GET-shopping-list-retrieve-shopping-list
    intent: List my shopping lists
    question: How do I see all the shopping lists in my tenant?
  - id: PUT-shopping-list-update-customer-shopping-list
    intent: Update a customer's shopping list
    question: How do I rename a customer's shopping list?
  - id: GET-shopping-list-retrieve-customer-shopping-list
    intent: Get a customer's shopping list
    question: How do I look up a customer's shopping list by customer number?
  - id: DELETE-shopping-list-remove-customer-shopping-list
    intent: Delete a customer's shopping list
    question: How do I delete a customer's shopping list?
  phrasing_ops: 5
  slug: emporix-shopping-lists-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Signed-In Customer Reward Points API from Emporix — 3 operation(s) for signed-in customer reward points.
  name: Emporix Signed-In Customer Reward Points API
  phrasing_intents:
  - id: GET-reward-points-fetch-logged-customer-points
    intent: Get my reward points balance
    question: How many reward points do I have right now?
  - id: GET-reward-points-retrieve-logged-customer-reward-summary
    intent: Get my reward points summary
    question: What is my total added and redeemed reward points?
  - id: POST-reward-points-redeem-logged-customer-reward-points-coupon
    intent: Redeem reward points for a coupon
    question: How do I turn my reward points into a coupon code?
  phrasing_ops: 3
  slug: emporix-signed-in-customer-reward-points-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Site settings API from Emporix — 3 operation(s) for site settings.
  name: Emporix Site settings API
  phrasing_intents:
  - id: GET-site-settings-list-site-configurations
    intent: List site configurations
    question: Which sites are configured in my tenant?
  - id: POST-site-settings-create-site
    intent: Create a site
    question: How do I create a new site for my tenant?
  - id: GET-site-settings-retrieve-site-config
    intent: Get a site configuration
    question: What are the settings of one site?
  - id: PUT-site-settings-update-site-config
    intent: Replace a site's full configuration
    question: How do I fully replace a site's configuration?
  - id: DELETE-site-settings-remove-site
    intent: Delete a site
    question: How do I delete a site?
  - id: PATCH-site-settings-update-site
    intent: Partially update a site
    question: Can I deactivate a site without replacing its whole configuration?
  - id: GET-site-settings-list-site-codes
    intent: List site codes only
    question: Can I get just the site codes without full configurations?
  phrasing_ops: 7
  slug: emporix-site-settings-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Find shipping related sites
  name: Emporix Sites API
  phrasing_intents:
  - id: POST-shipping-find-sites
    intent: Find sites matching a postal code
    question: Which delivery sites cover a given postal code?
  phrasing_ops: 1
  slug: emporix-sites-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Read the streams of a configuration.
  name: Emporix Streams API
  phrasing_intents:
  - id: GET-importtool-list-streams
    intent: List streams in an import configuration
    question: Which streams are part of an import configuration?
  - id: GET-importtool-get-stream
    intent: Get one import stream
    question: What target types does a specific import stream resolve to?
  - id: GET-importtool-stream-order
    intent: Get the run order of a configuration's streams
    question: In what order do the streams of a configuration run?
  phrasing_ops: 3
  slug: emporix-streams-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Svix Emporix Shared Account API from Emporix — 2 operation(s) for svix emporix shared account.
  name: Emporix Svix Emporix Shared Account API
  phrasing_intents:
  - id: GET-webhook-access-tenant-svix
    intent: Get a magic login link to the dashboard
    question: How do I get a magic login link to the consumer application portal for my tenant?
  - id: GET-webhook-retrieve-statistics
    intent: Get webhook statistics for a tenant
    question: How many webhook events has my tenant emitted?
  phrasing_ops: 2
  slug: emporix-svix-emporix-shared-account-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Tax calculation API from Emporix — 1 operation(s) for tax calculation.
  name: Emporix Tax calculation API
  phrasing_intents:
  - id: PUT-tax-calculate-commands
    intent: Calculate net and gross prices
    question: How do I convert a net price to gross in a given country?
  phrasing_ops: 1
  slug: emporix-tax-calculation-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Taxes API from Emporix — 2 operation(s) for taxes.
  name: Emporix Taxes API
  phrasing_intents:
  - id: POST-tax-create-configuration
    intent: Create a tax configuration
    question: How do I set up a new tax rate for a country?
  - id: GET-tax-list-configurations
    intent: List tax configurations
    question: Which tax rates apply in a given country?
  - id: GET-tax-retrieve-configuration-by-location
    intent: Get a tax configuration for a location
    question: What tax rates are configured for a specific country?
  - id: PUT-tax-update-configuration-by-location
    intent: Update a tax configuration
    question: Can I change the tax classes on a configuration I already created?
  - id: DELETE-tax-remove-configuration-by-location
    intent: Delete a tax configuration
    question: How do I remove tax rates for a country I no longer sell in?
  phrasing_ops: 5
  slug: emporix-taxes-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Manage Tenant Configurations
  name: Emporix Tenant configurations API
  phrasing_intents:
  - id: GET-configuration-list-config
    intent: List a tenant's configurations
    question: What configurations are stored for my tenant?
  - id: POST-configuration-create-config
    intent: Create a configuration for a tenant
    question: How do I create a new configuration for one of my tenant's services?
  - id: GET-configuration-retrieve-config
    intent: Get a tenant configuration
    question: What value is stored for a specific configuration key?
  - id: PUT-configuration-update-config
    intent: Update a tenant configuration
    question: How do I change the value of an existing configuration?
  - id: DELETE-configuration-remove-config
    intent: Delete a tenant configuration
    question: How do I remove a configuration key from my tenant?
  phrasing_ops: 5
  slug: emporix-tenant-configurations-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: AI Text Generation
  name: Emporix Text Generation API
  phrasing_intents:
  - id: POST-ai-generate-description
    intent: Generate a description for an object
    question: How do I get an AI-generated description of a product or object?
  phrasing_ops: 1
  slug: emporix-text-generation-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Manage Tokens
  name: Emporix Token API
  phrasing_intents:
  - id: GET-ai-list-tokens
    intent: List agentic tokens
    question: Which agentic tokens exist in my tenant?
  - id: POST-ai-search-tokens
    intent: Search agentic tokens
    question: How do I search agentic tokens by value?
  - id: GET-ai-retrieve-token
    intent: Get an agentic token
    question: What is stored in a specific agentic token?
  - id: PUT-ai-upsert-token
    intent: Create or replace an agentic token
    question: How do I create a new agentic token?
  - id: PATCH-ai-update-token
    intent: Partially update an agentic token
    question: Can I rename an agentic token without replacing it?
  - id: DELETE-ai-delete-token
    intent: Delete an agentic token
    question: How do I delete an agentic token?
  phrasing_ops: 6
  slug: emporix-token-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Manage Tools
  name: Emporix Tool API
  phrasing_intents:
  - id: GET-ai-list-tools
    intent: List agentic tools
    question: Which agentic tools are available in my tenant?
  - id: POST-ai-search-tools
    intent: Search the agentic tool catalog
    question: Can I find tools by keyword in the agentic tool catalog?
  - id: GET-ai-retrieve-tool
    intent: Get an agentic tool
    question: What are the details of one agentic tool?
  - id: PUT-ai-upsert-tool
    intent: Create or replace an agentic tool
    question: How do I create a new agentic tool?
  - id: PATCH-ai-update-tool
    intent: Partially update an agentic tool
    question: Can I rename an agentic tool without replacing it?
  - id: DELETE-ai-delete-tool
    intent: Delete an agentic tool
    question: How do I delete an agentic tool?
  phrasing_ops: 6
  slug: emporix-tool-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Transaction API from Emporix — 2 operation(s) for transaction.
  name: Emporix Transaction API
  phrasing_intents:
  - id: GET-payment-gateway-list-transactions
    intent: List payment transactions
    question: How do I see all the payment transactions for a tenant?
  - id: GET-payment-gateway-retrieve-transaction-by-transactionId
    intent: Get a payment transaction
    question: What events happened on a specific payment transaction?
  phrasing_ops: 2
  slug: emporix-transaction-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Type API from Emporix — 2 operation(s) for type.
  name: Emporix Type API
  phrasing_intents:
  - id: PUT-schema-update-schema-types
    intent: Update the types assigned to a schema
    question: How do I change which types a schema is assigned to?
  - id: GET-schema-retrieve-schema-types
    intent: List types assigned to schemas
    question: Which types are assigned to at least one schema?
  phrasing_ops: 2
  slug: emporix-type-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Read Units
  name: Emporix Type management API
  phrasing_intents:
  - id: GET-unit-handling-list-all-unit-types
    intent: List unit types
    question: What unit types are available for a tenant?
  phrasing_ops: 1
  slug: emporix-type-management-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Convert Units
  name: Emporix Unit conversion API
  phrasing_intents:
  - id: PUT-unit-handling-calculate-conversion-factor
    intent: Calculate a unit conversion factor
    question: What conversion factor do I need to turn one unit into another?
  - id: PUT-unit-handling-convert-unit
    intent: Convert a quantity from one unit to another
    question: How do I convert a quantity from one unit to another?
  phrasing_ops: 2
  slug: emporix-unit-conversion-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: Manage Units
  name: Emporix Unit management API
  phrasing_intents:
  - id: POST-unit-handling-create-unit
    intent: Create a unit
    question: How do I add a new unit of measure?
  - id: GET-unit-handling-list-units
    intent: List units in a tenant
    question: Which units exist in my tenant?
  - id: DELETE-unit-handling-remove-units
    intent: Delete multiple units in bulk by code
    question: How do I remove several units of measure at once by their codes?
  - id: GET-unit-handling-retrieve-unit
    intent: Get a unit by code
    question: What type and symbol does a given unit have?
  - id: DELETE-unit-handling-remove-unit
    intent: Delete a unit
    question: How do I delete one unit?
  - id: PUT-unit-handling-update-unit
    intent: Update a unit
    question: How do I change a unit's symbol or factor?
  phrasing_ops: 6
  slug: emporix-unit-management-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Users API from Emporix — 8 operation(s) for users.
  name: Emporix Users API
  phrasing_intents:
  - id: GET-iam-list-user-access-controls
    intent: List all access controls assigned to a user
    question: Which roles and permissions are assigned to a particular user across my tenant?
  - id: GET-iam-retrieve-user-resource-access-controls
    intent: Get a user's access control on one resource (deprecated)
    question: Can I still read a single user's access control on one resource using the older endpoint?
  - id: GET-iam-retrieve-user-groups
    intent: List all groups a user belongs to
    question: Which groups is a given user assigned to?
  - id: GET-iam-retrieve-user-group
    intent: Get one group a user belongs to
    question: What are the details of a specific group a user is in?
  - id: GET-iam-retrieve-user-resource-permissions
    intent: Get one user's permissions on a resource
    question: Which specific permissions does a user have on one resource?
  - id: GET-iam-retrieve-user-scopes
    intent: List all scopes granted to a user
    question: What scopes are granted to a user based on their group assignments?
  - id: GET-iam-retrieve-user-access-controls
    intent: List access controls for the requesting user
    question: Which access controls are assigned to the user making the request?
  - id: GET-iam-retrieve-own-user-scopes
    intent: List scopes granted to the requesting user
    question: What scopes are granted to the user making the request?
  phrasing_ops: 8
  slug: emporix-users-api
- baseURL: https://api.emporix.io
  baseurl_source: declared
  description: The Vendors API from Emporix — 3 operation(s) for vendors.
  name: Emporix Vendors API
  phrasing_intents:
  - id: POST-vendor-mgmt-create-vendor
    intent: Create a vendor
    question: How do I add a new supplier to my tenant?
  - id: GET-vendor-mgmt-list-vendors
    intent: List vendors
    question: Which suppliers are registered with my tenant?
  - id: POST-vendor-mgmt-search-vendors
    intent: Search vendors with a body query
    question: Can I search vendors with a JSON body query instead of URL parameters?
  - id: GET-vendor-mgmt-retrieve-vendor
    intent: Get a vendor
    question: How do I look up one vendor by ID?
  - id: PUT-vendor-mgmt-update-vendor
    intent: Update or upsert a vendor
    question: How do I update a vendor's details?
  - id: DELETE-vendor-mgmt-remove-vendor
    intent: Delete a vendor
    question: How do I remove a supplier from my tenant?
  phrasing_ops: 6
  slug: emporix-vendors-api
artifact_total: 403
asyncapis:
- description: ''
  name: Emporix Webhooks
  slug: emporix-webhooks
common:
- group: other
  href: https://artifacts.apis.io/emporix/capabilities/emporix-capability-edges.yml
  title: Emporix Business Capability Map
  type: CapabilityMap
  url: capabilities/emporix-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/emporix/changelog/emporix-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/emporix-changelog.yml
- group: build
  href: https://artifacts.apis.io/emporix/integrations/emporix-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/emporix-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/emporix/agentic-access/emporix-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/emporix-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/emporix/rate-limits/emporix-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/emporix-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/emporix/rules/emporix-rules.yml
  title: ''
  type: Spectral
  url: rules/emporix-rules.yml
- group: design
  href: https://artifacts.apis.io/emporix/json-ld/emporix-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/emporix-context.jsonld
- group: design
  href: https://artifacts.apis.io/emporix/vocabulary/emporix-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/emporix-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/emporix/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/emporix/asyncapi/emporix-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/emporix-webhooks.yml
- group: design
  href: https://artifacts.apis.io/emporix/data-model/emporix-data-model.yml
  title: ''
  type: DataModel
  url: data-model/emporix-data-model.yml
- group: design
  href: https://artifacts.apis.io/emporix/components/emporix-components.yml
  title: ''
  type: Components
  url: components/emporix-components.yml
- group: design
  href: https://artifacts.apis.io/emporix/conventions/emporix-conventions.yml
  title: ''
  type: Conventions
  url: conventions/emporix-conventions.yml
- group: start
  href: https://artifacts.apis.io/emporix/sandbox/emporix-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/emporix-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.emporix.com/
- group: operate
  href: https://artifacts.apis.io/emporix/lifecycle/emporix-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/emporix-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.emporix.io
- group: design
  href: https://artifacts.apis.io/emporix/lifecycle/emporix-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/emporix-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/emporix/errors/emporix-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/emporix-problem-types.yml
- group: design
  href: https://artifacts.apis.io/emporix/conformance/emporix-conformance.yml
  title: ''
  type: Conformance
  url: conformance/emporix-conformance.yml
- group: other
  href: https://artifacts.apis.io/emporix/overlays/emporix-ai-rag-indexer-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emporix-ai-rag-indexer-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/emporix/llms/emporix-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emporix-llms.txt
- group: build
  href: https://artifacts.apis.io/emporix/mcp/emporix-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/emporix-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/emporix/mcp/emporix-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/emporix-mcp.yml
- group: agent
  href: https://artifacts.apis.io/emporix/well-known/emporix-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/emporix-well-known.yml
- group: other
  href: https://artifacts.apis.io/emporix/hosts/emporix-hosts.yml
  title: ''
  type: Hosts
  url: hosts/emporix-hosts.yml
- group: other
  href: https://artifacts.apis.io/emporix/vendors/emporix-vendors.yml
  title: ''
  type: Vendors
  url: vendors/emporix-vendors.yml
- group: build
  href: https://artifacts.apis.io/emporix/packages/emporix-packages.yml
  title: ''
  type: Packages
  url: packages/emporix-packages.yml
- group: auth
  href: https://artifacts.apis.io/emporix/authentication/emporix-authentication.yml
  title: ''
  type: Authentication
  url: authentication/emporix-authentication.yml
- group: auth
  href: https://artifacts.apis.io/emporix/scopes/emporix-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/emporix-scopes.yml
- group: auth
  href: https://artifacts.apis.io/emporix/security/emporix-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/emporix-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/emporix/security/emporix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emporix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.emporix.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.emporix.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.emporix.io/user-guides
- group: docs
  title: ''
  type: APIReference
  url: https://developer.emporix.io/api-references
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.emporix.io/user-guides/getting-started/generalconcepts
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.emporix.io/changelog
- group: build
  title: ''
  type: SDKs
  url: https://developer.emporix.io/api-documentation/quickstart/emporix-java-sdk
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/emporix/emporix-commerce-orchestration-platform/overview
- group: agent
  title: ''
  type: LLMsTxt
  url: https://developer.emporix.io/llms.txt
- group: operate
  title: ''
  type: Support
  url: https://support.emporix.com/
- group: operate
  title: ''
  type: Community
  url: https://community.emporix.io/
- group: company
  title: ''
  type: Blog
  url: https://www.emporix.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.emporix.com/company/newsroom
- group: company
  title: ''
  type: AboutUs
  url: https://www.emporix.com/company/about-us
- group: operate
  title: ''
  type: Contact
  url: https://www.emporix.com/get-in-touch
- group: company
  title: ''
  type: Partners
  url: https://www.emporix.com/partners
- group: start
  title: ''
  type: Login
  url: https://app.emporix.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.emporix.io/policies/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.emporix.com/privacy-policy
- group: other
  title: ''
  type: Imprint
  url: https://www.emporix.com/imprint
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/emporix
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/emporix
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@emporixcommerce
- group: other
  href: https://artifacts.apis.io/emporix/privacy/emporix-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/emporix-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/emporix/frontend-ai-rules
created: '2026-10-18'
description: Emporix (Emporix AG) is a German commerce software company offering the Autonomous Commerce Execution (ACE) platform, a composable, API-first digital commerce platform for B2B and B2C that combines core commerce services, commerce orchestration with a no-code value stream modeler, agentic commerce intelligence (AI agents for commerce processes), a headless frontend and an embedded iPaaS. It targets manufacturing, wholesale and distribution, electronics, healthcare and automotive aftermarket businesses, and publishes REST API references, user guides, a changelog, a Java SDK and a Postman collection on its developer portal.
finops:
- has_sources: true
  method: derived
  name: Emporix Finops
  primary_unit: ''
  service_category: ''
  slug: emporix-finops
  template: true
image: https://www.emporix.com/hubfs/EMPORIX%20SQUARE.jpg
json_schemas:
- name: AccessControlQueryDocument
  property_count: 13
  slug: emporix-access-control-query-document
- name: AccessControlUpsertRequest
  property_count: 6
  slug: emporix-access-control-upsert-request
- name: AccessTokenRequest
  property_count: 4
  slug: emporix-access-token-request
- name: AccessToken
  property_count: 7
  slug: emporix-access-token
- name: Collection of actual delivery windows
  property_count: 0
  slug: emporix-actual-delivery-windows
- name: addedPoints
  property_count: 9
  slug: emporix-added-points
- name: Address_2
  property_count: 19
  slug: emporix-address-2
- name: AddressCommonDto
  property_count: 17
  slug: emporix-address-create-dto
- name: Address
  property_count: 19
  slug: emporix-address
- name: AgentAnalyticsResponse
  property_count: 5
  slug: emporix-agent-analytics-response
- name: AgentResponse
  property_count: 21
  slug: emporix-agent-response
- name: AgentTemplateResponse
  property_count: 12
  slug: emporix-agent-template-response
- name: approvalId
  property_count: 1
  slug: emporix-approval-id
- name: Asset Create Link Payload
  property_count: 7
  slug: emporix-asset-create-link
- name: Asset Update Link Payload
  property_count: 6
  slug: emporix-asset-update-link
- name: AssignmentCreateRequest
  property_count: 2
  slug: emporix-assignment-create-request
- name: AssignmentIdResponse
  property_count: 1
  slug: emporix-assignment-id-response
- name: AttachmentResponse
  property_count: 2
  slug: emporix-attachment-response
- name: authorizeFrontendPaymentRequest
  property_count: 6
  slug: emporix-authorize-frontend-payment-request
- name: authorizePaymentRequest
  property_count: 8
  slug: emporix-authorize-payment-request
- name: AvailabilityBulkDto
  property_count: 8
  slug: emporix-availability-bulk-dto
- name: AvailabilityDto
  property_count: 6
  slug: emporix-availability-dto
- name: AvailabilityWithBundle
  property_count: 11
  slug: emporix-availability-with-bundle
- name: Coupon response/update payload
  property_count: 16
  slug: emporix-base-coupon
- name: BaseUnit
  property_count: 6
  slug: emporix-base-unit
- name: Delivery Time
  property_count: 10
  slug: emporix-basic-delivery-time
- name: Brand Response
  property_count: 9
  slug: emporix-brand-response
- name: Brand
  property_count: 5
  slug: emporix-brand
- name: Collection of Brands
  property_count: 0
  slug: emporix-brands
- name: BulkAssignmentResponse
  property_count: 4
  slug: emporix-bulk-assignment-response
- name: BulkResponse
  property_count: 5
  slug: emporix-bulk-response
- name: bundleProductWithId
  property_count: 22
  slug: emporix-bundle-product-with-id
- name: cartItemRequest
  property_count: 16
  slug: emporix-cart-item-request
- name: cartItemResponse
  property_count: 25
  slug: emporix-cart-item-response
- name: cart
  property_count: 38
  slug: emporix-cart
- name: Catalog
  property_count: 8
  slug: emporix-catalog
- name: CategoryCreateRequest
  property_count: 14
  slug: emporix-category-create-request
- name: CategoryDeprecated
  property_count: 11
  slug: emporix-category-deprecated
- name: CategoryPartialUpdateRequest
  property_count: 11
  slug: emporix-category-partial-update-request
- name: Category
  property_count: 18
  slug: emporix-category
- name: CategoryTreeResponse
  property_count: 0
  slug: emporix-category-tree-response
- name: CategoryTree
  property_count: 12
  slug: emporix-category-tree
- name: CategoryUpdateRequest
  property_count: 11
  slug: emporix-category-update-request
- name: Collection of customer-group relation
  property_count: 0
  slug: emporix-cgrelation-list
- name: Customer-group relation
  property_count: 2
  slug: emporix-cgrelation
- name: ChangeEmailRequestDto
  property_count: 4
  slug: emporix-change-email-request-dto
- name: ChangelogHistoryResponse
  property_count: 5
  slug: emporix-changelog-history-response
- name: ChatResponse
  property_count: 4
  slug: emporix-chat-response
- name: ClientConfiguration
  property_count: 10
  slug: emporix-client-configuration
- name: CommerceEventsResponse
  property_count: 1
  slug: emporix-commerce-events-response
- name: Configuration
  property_count: 8
  slug: emporix-configuration
- name: Contact Assignment create payload
  property_count: 7
  slug: emporix-contact-assignment-create
- name: Contact Assignment update payload
  property_count: 6
  slug: emporix-contact-assignment-update
- name: ConversationResponse
  property_count: 7
  slug: emporix-conversation-response
- name: ConversionFactorPayload
  property_count: 2
  slug: emporix-conversion-factor-payload
- name: ConversionFactorResponse
  property_count: 3
  slug: emporix-conversion-factor-response
- name: ConversionPayload
  property_count: 2
  slug: emporix-conversion-payload
- name: ConversionResponse
  property_count: 3
  slug: emporix-conversion-response
- name: Country update
  property_count: 2
  slug: emporix-country-update
- name: Coupon creation payload
  property_count: 17
  slug: emporix-coupon-creation
- name: coupon
  property_count: 20
  slug: emporix-coupon
- name: createCart
  property_count: 13
  slug: emporix-create-cart
- name: CreateCatalogResponse
  property_count: 1
  slug: emporix-create-catalog-response
- name: CreateCatalog
  property_count: 6
  slug: emporix-create-catalog
- name: Price
  property_count: 11
  slug: emporix-create-price
- name: currencyCreation
  property_count: 2
  slug: emporix-currency-creation
- name: currencyRetrieval
  property_count: 3
  slug: emporix-currency-retrieval
- name: currencyUpdate
  property_count: 2
  slug: emporix-currency-update
- name: CustomSchemaTypeCreation
  property_count: 2
  slug: emporix-custom-schema-type-creation
- name: CustomSchemaTypeResponse
  property_count: 4
  slug: emporix-custom-schema-type-response
- name: CustomSchemaTypeUpdate
  property_count: 2
  slug: emporix-custom-schema-type-update
- name: CustomSchemaTypesResponse
  property_count: 0
  slug: emporix-custom-schema-types-response
- name: CustomerAssignmentB2CResponse
  property_count: 4
  slug: emporix-customer-assignment-b2-cresponse
- name: CustomerBulkItemResponse
  property_count: 6
  slug: emporix-customer-bulk-item-response
- name: CustomerForSellerDto
  property_count: 26
  slug: emporix-customer-for-seller-dto
- name: Customer
  property_count: 20
  slug: emporix-customer
- name: CustomerSignup
  property_count: 5
  slug: emporix-customer-signup
- name: Delivery Cycle
  property_count: 3
  slug: emporix-delivery-cycle
- name: DeliveryWindowValidationDto
  property_count: 3
  slug: emporix-delivery-window-validation-dto
- name: discountResponse
  property_count: 16
  slug: emporix-discount-response
- name: Download URL
  property_count: 3
  slug: emporix-download-url
- name: dynamicVariantProductWithId
  property_count: 27
  slug: emporix-dynamic-variant-product-with-id
- name: dynamicVariantRecalculationJobResponse
  property_count: 9
  slug: emporix-dynamic-variant-recalculation-job-response
- name: dynamicVariantRecalculationRequest
  property_count: 1
  slug: emporix-dynamic-variant-recalculation-request
- name: dynamicVariantRecalculationResponse
  property_count: 2
  slug: emporix-dynamic-variant-recalculation-response
- name: employeeShoppingListCreateRequest
  property_count: 5
  slug: emporix-employee-shopping-list-create-request
- name: ExchangeAuthTokenResponse
  property_count: 10
  slug: emporix-exchange-auth-token-response
- name: exchangeRate
  property_count: 3
  slug: emporix-exchange-rate-creation-request
- name: exchangeRateRetrieval
  property_count: 5
  slug: emporix-exchange-rate-retrieval
- name: exchangeRateUpdateRequest
  property_count: 2
  slug: emporix-exchange-rate-update-request
- name: executeRequest
  property_count: 1
  slug: emporix-execute-request
- name: executeResponse
  property_count: 1
  slug: emporix-execute-response
- name: ExportImportRequest
  property_count: 1
  slug: emporix-export-import-request
- name: ExportImportResponse
  property_count: 2
  slug: emporix-export-import-response
- name: ExportResponse
  property_count: 4
  slug: emporix-export-response
- name: Fee
  property_count: 14
  slug: emporix-fee
- name: getShoppingList
  property_count: 2
  slug: emporix-get-shopping-list
- name: getShoppingLists
  property_count: 0
  slug: emporix-get-shopping-lists
- name: GroupAssignmentResponse
  property_count: 4
  slug: emporix-group-assignment-response
- name: GroupCreateRequest
  property_count: 10
  slug: emporix-group-create-request
- name: GroupUpdateRequest
  property_count: 9
  slug: emporix-group-update-request
- name: GroupsQueryDocument
  property_count: 12
  slug: emporix-groups-query-document
- name: Tenant health thresholds
  property_count: 2
  slug: emporix-health-settings
- name: Historical Transitions Response
  property_count: 2
  slug: emporix-historical-transitions-response
- name: IdResponse
  property_count: 1
  slug: emporix-id-response
- name: Import configuration
  property_count: 12
  slug: emporix-import-config
- name: Import limits
  property_count: 4
  slug: emporix-import-license
- name: ImportResponse
  property_count: 4
  slug: emporix-import-response
- name: Run
  property_count: 31
  slug: emporix-import-run
- name: Import statistics
  property_count: 7
  slug: emporix-import-stats
- name: Stream
  property_count: 20
  slug: emporix-import-stream
- name: Imported record page
  property_count: 5
  slug: emporix-imported-record-page
- name: IndexConfiguration
  property_count: 8
  slug: emporix-index-configuration
- name: IndexCreationResponse
  property_count: 1
  slug: emporix-index-creation-response
- name: IndexExportPackage
  property_count: 2
  slug: emporix-index-export-package
- name: IndexImportResult
  property_count: 4
  slug: emporix-index-import-result
- name: IndexJob
  property_count: 7
  slug: emporix-index-job
- name: IndexPublicConfiguration
  property_count: 5
  slug: emporix-index-public-configuration
- name: IndexSelection
  property_count: 2
  slug: emporix-index-selection
- name: initializePaymentRequest
  property_count: 3
  slug: emporix-initialize-payment-request
- name: ItemAssignmentResponse
  property_count: 5
  slug: emporix-item-assignment-response
- name: ItemFeeCreationResponse
  property_count: 2
  slug: emporix-item-fee-creation-response
- name: ItemFee
  property_count: 4
  slug: emporix-item-fee
- name: ItemYRNs
  property_count: 2
  slug: emporix-item-yrns
- name: Job group
  property_count: 5
  slug: emporix-job-group
- name: JobIdResponse
  property_count: 1
  slug: emporix-job-id-response
- name: JobRequest
  property_count: 2
  slug: emporix-job-request
- name: Job
  property_count: 11
  slug: emporix-job
- name: JobStatusResponse
  property_count: 3
  slug: emporix-job-status-response
- name: labelCreation
  property_count: 4
  slug: emporix-label-creation
- name: label
  property_count: 8
  slug: emporix-label
- name: labelUpdate
  property_count: 3
  slug: emporix-label-update
- name: Legal Entity create payload
  property_count: 12
  slug: emporix-legal-entity-create
- name: Legal Entity update payload
  property_count: 11
  slug: emporix-legal-entity-update
- name: Location create payload
  property_count: 6
  slug: emporix-location-create
- name: Location
  property_count: 5
  slug: emporix-location
- name: LocationSearch
  property_count: 2
  slug: emporix-location-search
- name: Location update payload
  property_count: 5
  slug: emporix-location-update
- name: matchResponse
  property_count: 17
  slug: emporix-match-response
- name: Price matching (by criteria) request body
  property_count: 7
  slug: emporix-match
- name: McpServerResponse
  property_count: 0
  slug: emporix-mcp-server-response
- name: MetadataFilter
  property_count: 4
  slug: emporix-metadata-filter
- name: Shipping method
  property_count: 7
  slug: emporix-method
- name: Mixin
  property_count: 0
  slug: emporix-mixin
- name: Mixins
  property_count: 0
  slug: emporix-mixins
- name: newCustomerIn
  property_count: 2
  slug: emporix-new-customer-in
- name: OAuthResponse
  property_count: 8
  slug: emporix-oauth-response
- name: Object
  property_count: 0
  slug: emporix-object
- name: orderEntriesDto
  property_count: 1
  slug: emporix-order-entries-dto
- name: Order
  property_count: 35
  slug: emporix-order
- name: Order Update DTO
  property_count: 35
  slug: emporix-order-update-dto
- name: ownShoppingListCreateRequest
  property_count: 4
  slug: emporix-own-shopping-list-create-request
- name: ownShoppingListUpdateRequest
  property_count: 4
  slug: emporix-own-shopping-list-update-request
- name: parentVariantProductWithId
  property_count: 22
  slug: emporix-parent-variant-product-with-id
- name: PasswordChangeDto
  property_count: 2
  slug: emporix-password-change-dto
- name: PasswordMigrationRetentionConfigRequest
  property_count: 3
  slug: emporix-password-migration-retention-config-request
- name: PasswordMigrationRetentionConfigResponse
  property_count: 3
  slug: emporix-password-migration-retention-config-response
- name: PasswordResetRequestDto
  property_count: 2
  slug: emporix-password-reset-request-dto
- name: PasswordUpdate
  property_count: 2
  slug: emporix-password-update
- name: PatchOperation
  property_count: 3
  slug: emporix-patch-operation
- name: Patch
  property_count: 0
  slug: emporix-patch
- name: paymentMethodUpdateRequest
  property_count: 2
  slug: emporix-payment-method-update-request
- name: paymentModeRequest
  property_count: 4
  slug: emporix-payment-mode-request
- name: PermissionQueryDocument
  property_count: 6
  slug: emporix-permission-query-document
- name: pointsSummaryOut
  property_count: 3
  slug: emporix-points-summary-out
- name: priceBulkResponseEntry
  property_count: 7
  slug: emporix-price-bulk-response-entry
- name: priceListCreation
  property_count: 11
  slug: emporix-price-list-creation
- name: priceListPriceCreation
  property_count: 4
  slug: emporix-price-list-price-creation
- name: priceListPrice
  property_count: 5
  slug: emporix-price-list-price
- name: priceListPriceUpdate
  property_count: 5
  slug: emporix-price-list-price-update
- name: priceList
  property_count: 11
  slug: emporix-price-list
- name: priceListUpdate
  property_count: 11
  slug: emporix-price-list-update
- name: priceModelDefinitionCreation
  property_count: 8
  slug: emporix-price-model-definition-creation
- name: priceModelDefinitionRetrieval
  property_count: 8
  slug: emporix-price-model-definition-retrieval
- name: productTemplateCreation
  property_count: 3
  slug: emporix-product-template-creation
- name: productTemplateResponse
  property_count: 4
  slug: emporix-product-template-response
- name: productTemplateUpdate
  property_count: 3
  slug: emporix-product-template-update
- name: productTemplatesResponse
  property_count: 0
  slug: emporix-product-templates-response
- name: ProviderModelsResponse
  property_count: 2
  slug: emporix-provider-models-response
- name: QuoteCreateFromCartRequest
  property_count: 7
  slug: emporix-quote-create-from-cart-request
- name: QuoteCreateRequest
  property_count: 16
  slug: emporix-quote-create-request
- name: QuoteHistory
  property_count: 0
  slug: emporix-quote-history
- name: Quote request payload
  property_count: 4
  slug: emporix-quote-payload
- name: QuoteReasonResponse
  property_count: 5
  slug: emporix-quote-reason-response
- name: QuoteResponse
  property_count: 25
  slug: emporix-quote-response
- name: Quote slot request schema
  property_count: 6
  slug: emporix-quote-slot
- name: QuoteUpdateRequest
  property_count: 0
  slug: emporix-quote-update-request
- name: RagEmporixNativeToolResponse
  property_count: 6
  slug: emporix-rag-emporix-native-tool-response
- name: CouponCode
  property_count: 1
  slug: emporix-redeem-coupon-out
- name: redeemOption
  property_count: 8
  slug: emporix-redeem-option
- name: redeemedPoints
  property_count: 5
  slug: emporix-redeemed-points
- name: Coupon Redemption Request
  property_count: 5
  slug: emporix-redemption-creation
- name: Coupon Redemption
  property_count: 7
  slug: emporix-redemption
- name: ReferenceCreation
  property_count: 3
  slug: emporix-reference-creation
- name: ReferenceResponse
  property_count: 4
  slug: emporix-reference-response
- name: ReferenceUpdate
  property_count: 3
  slug: emporix-reference-update
- name: ReferencesResponse
  property_count: 0
  slug: emporix-references-response
- name: Coupon
  property_count: 17
  slug: emporix-referral-coupon
- name: RefreshCustomerToken
  property_count: 10
  slug: emporix-refresh-customer-token
- name: refundRequest
  property_count: 3
  slug: emporix-refund-request
- name: ReindexJob
  property_count: 7
  slug: emporix-reindex-job
- name: ReindexRequest
  property_count: 2
  slug: emporix-reindex-request
- name: Reindex
  property_count: 1
  slug: emporix-reindex
- name: requestCheckout
  property_count: 6
  slug: emporix-request-checkout
- name: requestFromQuoteCheckout
  property_count: 3
  slug: emporix-request-from-quote-checkout
- name: Resource created
  property_count: 1
  slug: emporix-resource-created-response
- name: ResourceLocation
  property_count: 1
  slug: emporix-resource-location
- name: responseCheckout
  property_count: 3
  slug: emporix-response-checkout
- name: returnId
  property_count: 1
  slug: emporix-return-id
- name: Order Creation DTO
  property_count: 33
  slug: emporix-sales-order-creation-dto
- name: salesOrder
  property_count: 40
  slug: emporix-sales-order
- name: SearchItemFee
  property_count: 4
  slug: emporix-search-item-fee
- name: SearchItemsFee
  property_count: 4
  slug: emporix-search-items-fee
- name: searchPrices
  property_count: 9
  slug: emporix-search-prices
- name: searchRequest
  property_count: 1
  slug: emporix-search-request
- name: Site
  property_count: 19
  slug: emporix-site-dto
- name: Slot
  property_count: 5
  slug: emporix-slot-creation
- name: taxCalculationRequest
  property_count: 2
  slug: emporix-tax-calculation-request
- name: taxCalculationResponse
  property_count: 3
  slug: emporix-tax-calculation-response
- name: taxCreationResponse
  property_count: 1
  slug: emporix-tax-creation-response
- name: taxCreation
  property_count: 2
  slug: emporix-tax-creation
- name: taxRetrieval
  property_count: 4
  slug: emporix-tax-retrieval
- name: taxUpdate
  property_count: 3
  slug: emporix-tax-update
- name: Brand
  property_count: 5
  slug: emporix-update-brand
- name: updateCart
  property_count: 17
  slug: emporix-update-cart
- name: UpdateCatalogProperties
  property_count: 6
  slug: emporix-update-catalog-properties
- name: UpdateCatalog
  property_count: 6
  slug: emporix-update-catalog
- name: UpdateEmail
  property_count: 1
  slug: emporix-update-email
- name: UpdateUnit
  property_count: 7
  slug: emporix-update-unit
- name: Upload Session Request
  property_count: 8
  slug: emporix-upload-session-request
- name: Upload Session
  property_count: 5
  slug: emporix-upload-session
- name: UserResponse
  property_count: 14
  slug: emporix-user-response
- name: ValidateTokenResponse
  property_count: 6
  slug: emporix-validate-token-response
- name: Vendor create payload
  property_count: 8
  slug: emporix-vendor-create
- name: Vendor update payload
  property_count: 8
  slug: emporix-vendor-update
- name: Webhook subscription update
  property_count: 0
  slug: emporix-webhook-subscription-update
- name: Webhook subscriptions
  property_count: 0
  slug: emporix-webhook-subscriptions
jsonld:
- class_count: 120
  name: Emporix Context
  property_count: 176
  slug: emporix-context
layout: provider
mcp_servers:
- description: Emporix offers a fully managed, cloud-hosted MCP Server (Streamable HTTP) with dedicated predefined servers per business domain (product, order, customer, extensibility, frontend, importtool), plus te
  name: Emporix MCP Server
  slug: emporix-mcp-server
modified: '2026-10-18'
name: Emporix
nav: Providers
network: true
overview: 'Emporix publishes 44 API contracts, indexed on the [APIs.io](https://apis.io/) network as 143 APIs, including Access Control Templates API, Access Controls API, Account and profile API, and 140 more. Tagged areas include Company, Commerce, E-Commerce, B2B Commerce, and Headless Commerce.


  The Emporix catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Emporix''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, support, and 50 more developer resources.'
plans:
- name: Emporix Plans Pricing
  plan_count: 0
  slug: emporix-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 1
  name: Emporix Rate Limits
  slug: emporix-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Emporix API Rules
  rule_count: 16
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 6
  slug: emporix-rules
scopes:
- name: Emporix Scopes
  scope_count: 170
  slug: emporix-scopes
  summary_line: 170 scopes · clientCredentials
score:
  band: exemplar
  composite: 68.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 15.1
      score: 33.7
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 63.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.48
  coverage:
    artifact_dirs: 42
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 35.6
    contract_quality: 75.7
    developer_ergonomics: 73.8
    discoverability: 75.0
    operational_transparency: 66.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 68.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 143
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/emporix/emporix-2026-11-03T131505.png
security:
- kind: authentication
  name: Emporix Authentication
  slug: emporix-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Emporix Domain Security
  slug: emporix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Emporix Trust Center
  slug: emporix-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR
skill_count: 11
skills:
- name: emporix-authenticate
  slug: emporix-authenticate
  url: https://artifacts.apis.io/emporix/skills/emporix-authenticate.md
- name: emporix-create-and-manage-order
  slug: emporix-create-and-manage-order
  url: https://artifacts.apis.io/emporix/skills/emporix-create-and-manage-order.md
- name: emporix-create-update-customer-profile
  slug: emporix-create-update-customer-profile
  url: https://artifacts.apis.io/emporix/skills/emporix-create-update-customer-profile.md
- name: emporix-custom-entities
  slug: emporix-custom-entities
  url: https://artifacts.apis.io/emporix/skills/emporix-custom-entities.md
- name: emporix-import-run
  slug: emporix-import-run
  url: https://artifacts.apis.io/emporix/skills/emporix-import-run.md
- name: emporix-manage-customer-address
  slug: emporix-manage-customer-address
  url: https://artifacts.apis.io/emporix/skills/emporix-manage-customer-address.md
- name: emporix-manage-customer-segment-assignments
  slug: emporix-manage-customer-segment-assignments
  url: https://artifacts.apis.io/emporix/skills/emporix-manage-customer-segment-assignments.md
- name: emporix-product-onboarding
  slug: emporix-product-onboarding
  url: https://artifacts.apis.io/emporix/skills/emporix-product-onboarding.md
- name: emporix-retrieve-and-update-order-status
  slug: emporix-retrieve-and-update-order-status
  url: https://artifacts.apis.io/emporix/skills/emporix-retrieve-and-update-order-status.md
- name: emporix-returns
  slug: emporix-returns
  url: https://artifacts.apis.io/emporix/skills/emporix-returns.md
- name: emporix-storefront-checkout
  slug: emporix-storefront-checkout
  url: https://artifacts.apis.io/emporix/skills/emporix-storefront-checkout.md
slug: emporix
tags:
- Company
- Commerce
- E-Commerce
- B2B Commerce
- Headless Commerce
- Composable Commerce
- Commerce Orchestration
- Agentic Commerce
- iPaaS
- Software-as-a-Service
website: https://www.emporix.com
---
