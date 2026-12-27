---
access_model:
  confidence: medium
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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 61.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 116
  human_in_the_loop: 0
  name: Webflow Agentic Access
  operation_count: 212
  slug: webflow-agentic-access
  summary_line: 212 operations · 116 acting
api_count: 16
apis:
- description: The Webflow Designer Extension API allows developers to build extensions that run inside the Webflow Designer, enabling custom UI panels and interactions with the designer canvas and site content.
  name: Webflow Designer Extension API
  slug: designer-extension-api
- baseURL: https://api.webflow.com/v2
  baseurl_source: declared
  description: The Asset Folders API from Webflow — 2 operation(s) for asset folders.
  name: Webflow Asset Folders API
  phrasing_intents:
  - id: list-asset-folders
    intent: List asset folders in a site
    question: What folders hold the assets in my Webflow site?
  - id: create-asset-folder
    intent: Create an asset folder
    question: How do I create a new folder for my site's assets?
  - id: get-asset-folder
    intent: Get an asset folder
    question: What are the details of one asset folder?
  phrasing_ops: 3
  slug: webflow-asset-folders-api
- baseURL: https://api.webflow.com/v2
  baseurl_source: declared
  description: Assets are files that are uploaded to your Webflow account.
  name: Webflow Assets API
  phrasing_intents:
  - id: list-assets
    intent: List a site's uploaded assets
    question: Which images and files have I uploaded to my site?
  - id: create-asset
    intent: Start uploading an asset to a site
    question: How do I upload a new image to my Webflow site?
  - id: get-asset
    intent: Get details of an uploaded asset
    question: What are the details of a specific asset on my site?
  - id: patch-asset
    intent: Rename or relabel an asset
    question: Can I rename an uploaded asset?
  - id: delete-asset
    intent: Delete an asset from a site
    question: How do I remove an image or file from my site?
  phrasing_ops: 5
  slug: webflow-assets-api
- baseURL: https://api.webflow.com/v2
  baseurl_source: declared
  description: Collections are CMS collections of items.
  name: Webflow Collections API
  phrasing_intents:
  - id: list-collections
    intent: List a site's CMS collections
    question: What CMS collections exist on my site?
  - id: create-collection
    intent: Create a CMS collection
    question: How do I add a new collection to a site?
  - id: collection-details
    intent: Get a collection's details
    question: What fields does a particular collection have?
  - id: delete-collection
    intent: Delete a collection
    question: How do I remove a collection from a site?
  - id: create-field
    intent: Add a custom field to a collection
    question: How do I add a custom field to an existing collection?
  - id: update-field
    intent: Update a custom field in a collection
    question: How do I make an existing collection field required?
  - id: delete-field
    intent: Delete a custom field from a collection
    question: How do I remove a custom field from a collection?
  - id: list-collection-items
    intent: List a collection's items
    question: What items are in a collection?
  phrasing_ops: 23
  slug: webflow-collections-api
- baseURL: https://api.webflow.com/v2
  baseurl_source: declared
  description: The Comments API from Webflow — 3 operation(s) for comments.
  name: Webflow Comments API
  phrasing_intents:
  - id: list-comment-threads
    intent: List comment threads on a site
    question: How do I see all the comment threads on a Webflow site?
  - id: get-comment-thread
    intent: Get a comment thread
    question: How do I read the details of one comment thread?
  - id: list-comment-replies
    intent: List replies to a comment thread
    question: How do I see all replies to a comment thread?
  phrasing_ops: 3
  slug: webflow-comments-api
- baseURL: https://api.webflow.com/v2
  baseurl_source: declared
  description: The Components API from Webflow — 3 operation(s) for components.
  name: Webflow Components API
  phrasing_intents:
  - id: list-components
    intent: List a site's components
    question: What components make up a Webflow site?
  - id: get-component-content
    intent: Get static content of a component
    question: How do I read the text and image content inside a component?
  - id: update-component-content
    intent: Update a component's static content
    question: How do I translate a component's text into another language?
  - id: get-component-properties
    intent: Get a component's default property values
    question: What default values does a component definition use?
  - id: update-component-properties
    intent: Update a component's default property values
    question: How do I change a component's default property values in a locale?
  phrasing_ops: 5
  slug: webflow-components-api
- baseURL: https://api.webflow.com/v2
  baseurl_source: declared
  description: Custom code is JavaScript that is added to your Webflow site.
  name: Webflow Custom Code API
  phrasing_intents:
  - id: get-page-custom-code
    intent: Get a page's custom code
    question: Which scripts are applied to a single page?
  - id: delete-page-custom-code
    intent: Remove all custom code from a page
    question: How do I clear every script from a page?
  - id: add-custom-code-to-page
    intent: Apply custom code to a page
    question: How do I add a script to a specific page?
  - id: get-site-custom-code
    intent: Get a site's custom code
    question: What scripts are applied to my whole site?
  - id: delete-site-custom-code
    intent: Remove all custom code from a site
    question: How do I clear every script from my site?
  - id: add-custom-code-tosite
    intent: Apply custom code to a site
    question: How do I add scripts to my entire site?
  - id: get-scripts
    intent: List a site's registered scripts
    question: Which scripts have been registered to my site?
  - id: post-hosted-script
    intent: Register a hosted script to a site
    question: How do I register an externally hosted script?
  phrasing_ops: 10
  slug: webflow-custom-code-api
- baseURL: https://api.webflow.com/v2
  baseurl_source: declared
  description: Forms are forms that are created on your Webflow site.
  name: Webflow Forms API
  phrasing_intents:
  - id: list-forms
    intent: List forms on a site
    question: Which forms are set up on my Webflow site?
  - id: get-form-schema
    intent: Get a form's schema
    question: What fields does a particular form have?
  - id: list-submissions
    intent: List a form's submissions
    question: How do I see all the responses people filled in on a form?
  - id: get-form-submission
    intent: Get one form submission
    question: Can I look up a single form submission by its ID?
  - id: modify-form-submission
    intent: Update hidden fields on a submission
    question: Can I change a hidden field value on a form submission?
  - id: delete-form-submission
    intent: Delete a form submission
    question: How do I delete a form submission?
  - id: list-submissions-by-site
    intent: List all form submissions on a site
    question: How do I see every form submission across a whole site?
  - id: getSitesBySiteIdFormsByFormIdSubmissions
    intent: List a form's submissions on a site
    question: How do I list submissions for one form on a specific site?
  phrasing_ops: 11
  slug: webflow-forms-api
- baseURL: https://api.webflow.com/v2
  baseurl_source: declared
  description: Inventory is the stock of e-commerce items in your Webflow site.
  name: Webflow Inventory API
  phrasing_intents:
  - id: list-inventory
    intent: Get a SKU's current inventory level
    question: How many units of a particular SKU are in stock right now?
  - id: update-inventory
    intent: Update a SKU's inventory level
    question: How do I add a batch of new units to a SKU's stock?
  phrasing_ops: 2
  slug: webflow-inventory-api
- baseURL: https://api.webflow.com/v2
  baseurl_source: declared
  description: Items are the individual e-commerce items in your Webflow site.
  name: Webflow Items API
  slug: webflow-items-api
- baseURL: https://api.webflow.com/v2
  baseurl_source: declared
  description: Meta is the metadata for your Webflow API token.
  name: Webflow Meta API
  phrasing_intents:
  - id: authorized_by
    intent: Get the user behind the data token
    question: Which Webflow user is my data token authorized for?
  - id: introspect
    intent: Inspect the data token itself
    question: What scopes does my data token have?
  phrasing_ops: 2
  slug: webflow-meta-api
- baseURL: https://api.webflow.com/v2
  baseurl_source: declared
  description: Orders are the orders for your Webflow site.
  name: Webflow Orders API
  phrasing_intents:
  - id: list-orders
    intent: List a site's orders
    question: What orders have been placed on my Webflow site?
  - id: get-order
    intent: Get an order
    question: How do I look up one order by its ID?
  - id: update-order
    intent: Update an order's comment or shipping details
    question: How do I add a note to an order?
  - id: fulfill-order
    intent: Mark an order as fulfilled
    question: How do I mark an order as fulfilled?
  - id: unfulfill-order
    intent: Mark an order as unfulfilled
    question: How do I undo fulfilling an order?
  - id: refund-order
    intent: Refund an order
    question: How do I refund a customer's order?
  phrasing_ops: 6
  slug: webflow-orders-api
- baseURL: https://api.webflow.com/v2
  baseurl_source: declared
  description: Pages are the pages in your Webflow site.
  name: Webflow Pages API
  phrasing_intents:
  - id: list-pages
    intent: List a site's pages
    question: Which pages exist on my Webflow site?
  - id: get-page-metadata
    intent: Get a page's metadata
    question: What are the SEO and Open Graph settings of one page?
  - id: update-page-settings
    intent: Update a page's SEO and Open Graph settings
    question: How do I change a page's title or slug?
  - id: get-static-content
    intent: Get a static page's text and component content
    question: What text and component content is on a static page?
  - id: update-static-content
    intent: Update a page's content in a secondary locale
    question: How do I translate the text on a static page in a secondary locale?
  phrasing_ops: 5
  slug: webflow-pages-api
- baseURL: https://api.webflow.com/v2
  baseurl_source: declared
  description: Products & SKUs are the products and SKUs in your Webflow e-commerce site.
  name: Webflow Products & SKUs API
  phrasing_intents:
  - id: list-products
    intent: List a site's products and SKUs
    question: What products and SKUs are on my Webflow site?
  - id: create-product
    intent: Create a product with a default SKU
    question: How do I add a new product with its first SKU to a site?
  - id: get-product
    intent: Get a product and all its SKUs
    question: What are the details of one product and its SKUs?
  - id: update-product
    intent: Update a product's details
    question: How do I change a product's name or price?
  - id: create-skus
    intent: Add more SKUs to a product
    question: How do I add variants like size and colour to a product?
  - id: update-sku
    intent: Update one SKU
    question: How do I change the price of a single SKU?
  phrasing_ops: 6
  slug: webflow-products-skus-api
- baseURL: https://api.webflow.com/v2
  baseurl_source: declared
  description: Settings are the e-commerce settings for your Webflow site.
  name: Webflow Settings API
  phrasing_intents:
  - id: ecommerce-settings
    intent: Get a site's ecommerce settings
    question: What payment and tax settings does a site have?
  phrasing_ops: 1
  slug: webflow-settings-api
- baseURL: https://api.webflow.com/v2
  baseurl_source: declared
  description: The Site Activity API from Webflow — 1 operation(s) for site activity.
  name: Webflow Site Activity API
  phrasing_intents:
  - id: get-site-activity-logs
    intent: Get a site's activity logs
    question: What has changed on my Webflow site recently?
  phrasing_ops: 1
  slug: webflow-site-activity-api
- baseURL: https://api.webflow.com/v2
  baseurl_source: declared
  description: The Site Administration API from Webflow — 1 operation(s) for site administration.
  name: Webflow Site Administration API
  phrasing_intents:
  - id: set-well-known
    intent: Upload a site's well-known file
    question: How do I upload a file like robots.txt to my site?
  - id: delete-well-known
    intent: Delete a site's well-known file
    question: How do I remove a robots.txt file from my site?
  phrasing_ops: 2
  slug: webflow-site-administration-api
- baseURL: https://api.webflow.com/v2
  baseurl_source: declared
  description: Sites are the sites in your Webflow workspace.
  name: Webflow Sites API
  phrasing_intents:
  - id: create-site
    intent: Create a site in a workspace
    question: How do I create a new site in a Webflow workspace?
  - id: list-sites
    intent: List sites I can access
    question: Which sites can my access token see?
  - id: get-site
    intent: Get a site's details
    question: What are the details of a specific site?
  - id: update-site
    intent: Rename or move a site
    question: Can I rename a site?
  - id: delete-site
    intent: Delete a site
    question: How do I delete a site?
  - id: get-custom-domains
    intent: List a site's custom domains
    question: Which custom domains are attached to a site?
  - id: site-publish
    intent: Publish a site to domains
    question: How do I publish a site to its custom domains?
  - id: get-redirects
    intent: List a site's 301 redirects
    question: What 301 redirects are configured on a site?
  phrasing_ops: 16
  slug: webflow-sites-api
- baseURL: https://api.webflow.com/v2
  baseurl_source: declared
  description: Webhooks are the webhooks in your Webflow site.
  name: Webflow Webhooks API
  phrasing_intents:
  - id: list-webhooks
    intent: List a site's webhooks
    question: Which webhooks are registered on my site?
  - id: create-webhook
    intent: Create a webhook
    question: How do I get form submissions sent to my URL as webhooks?
  - id: get-webhook
    intent: Get a webhook
    question: What URL and trigger does a specific webhook use?
  - id: remove-webhook
    intent: Remove a webhook
    question: How do I stop a webhook from firing?
  phrasing_ops: 4
  slug: webflow-webhooks-api
- baseURL: https://api.webflow.com/v2
  baseurl_source: declared
  description: The Workspce Audit Logs API from Webflow — 1 operation(s) for workspce audit logs.
  name: Webflow Workspce Audit Logs API
  phrasing_intents:
  - id: get-workspace-audit-logs
    intent: Get a workspace's audit log
    question: Who changed what in my Webflow workspace recently?
  phrasing_ops: 1
  slug: webflow-workspce-audit-logs-api
arazzos:
- description: Resolve a site, find an existing Collection by slug, then create a new item in it.
  name: Webflow Add Item to an Existing Collection
  slug: webflow-add-item-to-existing-collection-workflow
- description: Resolve a site, pick a form, read its schema, and page through that form's submissions.
  name: Webflow Collect Form Submissions
  slug: webflow-collect-form-submissions-workflow
- description: Resolve a site, register a hosted script, then apply it to the site's header.
  name: Webflow Deploy Custom Code to a Site
  slug: webflow-deploy-site-custom-code-workflow
- description: Find the most recent unfulfilled order on a site, read its detail, and mark it fulfilled.
  name: Webflow Fulfill an Order
  slug: webflow-fulfill-order-workflow
- description: Resolve a site, create a product with its default SKU, then publish the site to go live.
  name: Webflow Launch an Ecommerce Product
  slug: webflow-launch-ecommerce-product-workflow
- description: Create a live Collection item then publish it so it appears on the live site.
  name: Webflow Create and Publish a Collection Item
  slug: webflow-publish-collection-item-workflow
- description: Resolve a site, read its custom domains, and publish to those domains plus the Webflow subdomain.
  name: Webflow Publish a Site
  slug: webflow-publish-site-workflow
- description: Resolve a site, confirm it has at least one form, then register a form_submission webhook.
  name: Webflow Register a Form-Submission Webhook
  slug: webflow-register-form-webhook-workflow
- description: Pick a site, create a Collection, add a custom field, then seed it with a first item.
  name: Webflow Scaffold a CMS Collection
  slug: webflow-scaffold-cms-collection-workflow
artifact_total: 155
asyncapis:
- description: AsyncAPI specification for Webflow webhook events. Webflow delivers webhook payloads via HTTP POST to a URL you register through the Webflow API. Each payload includes a signature header (`X-Webflow-S
  name: Webflow Webhooks
  slug: webflow-webhooks-asyncapi
collections:
- collection_type: postman
  name: Webflow Assets API
  slug: postman-webflow-assets
- collection_type: postman
  name: Webflow Collections API
  slug: postman-webflow-collections
- collection_type: postman
  name: Webflow Comments API
  slug: postman-webflow-comments
- collection_type: postman
  name: Webflow Components API
  slug: postman-webflow-components
- collection_type: postman
  name: Webflow Custom Code API
  slug: postman-webflow-custom-code
- collection_type: postman
  name: Webflow Data API
  slug: postman-webflow-data-api
- collection_type: postman
  name: Webflow Ecommerce Settings API
  slug: postman-webflow-ecommerce-settings
- collection_type: postman
  name: Webflow Forms API
  slug: postman-webflow-forms
- collection_type: postman
  name: Webflow Inventory API
  slug: postman-webflow-inventory
- collection_type: postman
  name: Webflow CMS Items API
  slug: postman-webflow-items
- collection_type: postman
  name: Webflow Meta API
  slug: postman-webflow-meta
- collection_type: postman
  name: Webflow Orders API
  slug: postman-webflow-orders
- collection_type: postman
  name: Webflow Pages API
  slug: postman-webflow-pages
- collection_type: postman
  name: Webflow Products and SKUs API
  slug: postman-webflow-products
- collection_type: postman
  name: Webflow Sites API
  slug: postman-webflow-sites
- collection_type: postman
  name: Webflow Webhooks API
  slug: postman-webflow-webhooks
- collection_type: open
  name: Webflow Assets Asset Folders API
  slug: open-webflow-asset-folders-api
- collection_type: open
  name: Webflow Asset Folders Assets API
  slug: open-webflow-assets-api
- collection_type: open
  name: Webflow Assets API
  slug: open-webflow-assets
- collection_type: open
  name: Webflow Assets Asset Folders Collections API
  slug: open-webflow-collections-api
- collection_type: open
  name: Webflow Collections API
  slug: open-webflow-collections
- collection_type: open
  name: Webflow Assets Asset Folders Comments API
  slug: open-webflow-comments-api
- collection_type: open
  name: Webflow Comments API
  slug: open-webflow-comments
- collection_type: open
  name: Webflow Assets Asset Folders Components API
  slug: open-webflow-components-api
- collection_type: open
  name: Webflow Components API
  slug: open-webflow-components
- collection_type: open
  name: Webflow Assets Asset Folders Custom Code API
  slug: open-webflow-custom-code-api
- collection_type: open
  name: Webflow Assets Asset Folders Custom Code - Pages API
  slug: open-webflow-custom-code-pages-api
- collection_type: open
  name: Webflow Assets Asset Folders Custom Code - Sites API
  slug: open-webflow-custom-code-sites-api
- collection_type: open
  name: Webflow Custom Code API
  slug: open-webflow-custom-code
- collection_type: open
  name: Webflow Data API
  slug: open-webflow-data-api
- collection_type: open
  name: Webflow Ecommerce Settings API
  slug: open-webflow-ecommerce-settings
- collection_type: open
  name: Webflow Assets Asset Folders Forms API
  slug: open-webflow-forms-api
- collection_type: open
  name: Webflow Forms API
  slug: open-webflow-forms
- collection_type: open
  name: Webflow Assets Asset Folders Inventory API
  slug: open-webflow-inventory-api
- collection_type: open
  name: Webflow Inventory API
  slug: open-webflow-inventory
- collection_type: open
  name: Webflow Assets Asset Folders Items API
  slug: open-webflow-items-api
- collection_type: open
  name: Webflow CMS Items API
  slug: open-webflow-items
- collection_type: open
  name: Webflow Assets Asset Folders Meta API
  slug: open-webflow-meta-api
- collection_type: open
  name: Webflow Meta API
  slug: open-webflow-meta
- collection_type: open
  name: Webflow Assets Asset Folders Orders API
  slug: open-webflow-orders-api
- collection_type: open
  name: Webflow Orders API
  slug: open-webflow-orders
- collection_type: open
  name: Webflow Assets Asset Folders Pages API
  slug: open-webflow-pages-api
- collection_type: open
  name: Webflow Pages API
  slug: open-webflow-pages
- collection_type: open
  name: Webflow Assets Asset Folders Products & SKUs API
  slug: open-webflow-products-skus-api
- collection_type: open
  name: Webflow Products and SKUs API
  slug: open-webflow-products
- collection_type: open
  name: Webflow Assets Asset Folders Registered Scripts API
  slug: open-webflow-registered-scripts-api
- collection_type: open
  name: Webflow Assets Asset Folders Settings API
  slug: open-webflow-settings-api
- collection_type: open
  name: Webflow Assets Asset Folders Site Activity API
  slug: open-webflow-site-activity-api
- collection_type: open
  name: Webflow Assets Asset Folders Site Administration API
  slug: open-webflow-site-administration-api
- collection_type: open
  name: Webflow Assets Asset Folders Sites API
  slug: open-webflow-sites-api
- collection_type: open
  name: Webflow Sites API
  slug: open-webflow-sites
- collection_type: open
  name: Webflow Assets Asset Folders Webhooks API
  slug: open-webflow-webhooks-api
- collection_type: open
  name: Webflow Webhooks API
  slug: open-webflow-webhooks
- collection_type: open
  name: Webflow Assets Asset Folders Workspce Audit Logs API
  slug: open-webflow-workspce-audit-logs-api
common:
- group: commercial
  href: https://artifacts.apis.io/webflow/plans/webflow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/webflow-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/webflow/finops/webflow-finops.yml
  title: ''
  type: FinOps
  url: finops/webflow-finops.yml
- group: other
  href: https://artifacts.apis.io/webflow/capabilities/webflow-capability-edges.yml
  title: Webflow Business Capability Map
  type: CapabilityMap
  url: capabilities/webflow-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/webflow/vendor-facets/webflow-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/webflow-vendor-facets.yml
- group: agent
  href: https://artifacts.apis.io/webflow/agentic-access/webflow-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/webflow-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/webflow/security/webflow-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/webflow-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/webflow/security/webflow-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/webflow-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/webflow/security/webflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/webflow-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/webflow/authentication/webflow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/webflow-authentication.yml
- group: auth
  href: https://artifacts.apis.io/webflow/scopes/webflow-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/webflow-scopes.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/webflow/overview
- group: design
  href: https://artifacts.apis.io/webflow/arazzo/webflow-add-item-to-existing-collection-workflow.yml
  title: Webflow Add Item to an Existing Collection
  type: Arazzo
  url: arazzo/webflow-add-item-to-existing-collection-workflow.yml
- group: design
  href: https://artifacts.apis.io/webflow/arazzo/webflow-collect-form-submissions-workflow.yml
  title: Webflow Collect Form Submissions
  type: Arazzo
  url: arazzo/webflow-collect-form-submissions-workflow.yml
- group: design
  href: https://artifacts.apis.io/webflow/arazzo/webflow-deploy-site-custom-code-workflow.yml
  title: Webflow Deploy Custom Code to a Site
  type: Arazzo
  url: arazzo/webflow-deploy-site-custom-code-workflow.yml
- group: design
  href: https://artifacts.apis.io/webflow/arazzo/webflow-fulfill-order-workflow.yml
  title: Webflow Fulfill an Order
  type: Arazzo
  url: arazzo/webflow-fulfill-order-workflow.yml
- group: design
  href: https://artifacts.apis.io/webflow/arazzo/webflow-launch-ecommerce-product-workflow.yml
  title: Webflow Launch an Ecommerce Product
  type: Arazzo
  url: arazzo/webflow-launch-ecommerce-product-workflow.yml
- group: design
  href: https://artifacts.apis.io/webflow/arazzo/webflow-publish-collection-item-workflow.yml
  title: Webflow Create and Publish a Collection Item
  type: Arazzo
  url: arazzo/webflow-publish-collection-item-workflow.yml
- group: design
  href: https://artifacts.apis.io/webflow/arazzo/webflow-publish-site-workflow.yml
  title: Webflow Publish a Site
  type: Arazzo
  url: arazzo/webflow-publish-site-workflow.yml
- group: design
  href: https://artifacts.apis.io/webflow/arazzo/webflow-register-form-webhook-workflow.yml
  title: Webflow Register a Form-Submission Webhook
  type: Arazzo
  url: arazzo/webflow-register-form-webhook-workflow.yml
- group: design
  href: https://artifacts.apis.io/webflow/arazzo/webflow-scaffold-cms-collection-workflow.yml
  title: Webflow Scaffold a CMS Collection
  type: Arazzo
  url: arazzo/webflow-scaffold-cms-collection-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/webflow-inc-
- group: start
  title: Webflow Developer Documentation
  type: Portal
  url: https://developers.webflow.com/
- group: docs
  title: Working with the Data API
  type: Documentation
  url: https://developers.webflow.com/data/docs/data-clients
- group: start
  title: Getting Started | Webflow Developer Documentation
  type: GettingStarted
  url: https://developers.webflow.com/data/reference/rest-introduction/quick-start
- group: company
  title: Webflow - Website Builder
  type: Website
  url: https://webflow.com/
- group: company
  title: Webflow Blog
  type: Blog
  url: https://webflow.com/blog
- group: operate
  title: Webflow Help Center
  type: Support
  url: https://help.webflow.com/
- group: operate
  title: Webflow Forum
  type: Community
  url: https://forum.webflow.com/
- group: learn
  title: Webflow University
  type: LearningCenter
  url: https://university.webflow.com/
- group: build
  title: Webflow GitHub Organization
  type: GitHubOrganization
  url: https://github.com/webflow
- group: commercial
  title: Terms of Service | Webflow
  type: TermsOfService
  url: https://webflow.com/legal/terms
- group: commercial
  title: Privacy Policy | Webflow
  type: PrivacyPolicy
  url: https://webflow.com/legal/privacy
- group: operate
  title: Webflow Status
  type: StatusPage
  url: https://status.webflow.com/
- group: start
  title: Webflow Login
  type: Login
  url: https://webflow.com/login
- group: start
  title: Webflow Sign Up
  type: Signup
  url: https://webflow.com/signup
- group: other
  title: Webflow Marketplace
  type: Marketplace
  url: https://webflow.com/marketplace
- group: start
  title: Register an App
  type: GettingStarted
  url: https://developers.webflow.com/apps/data/docs/register-an-app
- group: auth
  title: Webflow Authentication
  type: Authentication
  url: https://developers.webflow.com/data/reference/authentication
- group: operate
  title: Webflow Rate Limits
  type: RateLimits
  url: https://developers.webflow.com/data/reference/rate-limits
- group: operate
  title: Webflow API Changelog
  type: ChangeLog
  url: https://developers.webflow.com/data/v2.0.0/changelog
- group: build
  title: Webflow SDKs
  type: SDKs
  url: https://developers.webflow.com/data/reference/sdks
- group: design
  title: Working with Webhooks
  type: Webhooks
  url: https://developers.webflow.com/data/docs/working-with-webhooks
- group: docs
  href: https://artifacts.apis.io/webflow/json-schema/webflow-site-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/webflow-site-schema.json
- group: docs
  href: https://artifacts.apis.io/webflow/json-schema/webflow-collection-item-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/webflow-collection-item-schema.json
- group: docs
  href: https://artifacts.apis.io/webflow/json-schema/webflow-order-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/webflow-order-schema.json
- group: docs
  href: https://artifacts.apis.io/webflow/json-schema/webflow-webhook-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/webflow-webhook-schema.json
- group: design
  href: https://artifacts.apis.io/webflow/json-ld/webflow-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/webflow-context.jsonld
- group: design
  href: https://artifacts.apis.io/webflow/rules/webflow-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/webflow-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/webflow/vocabulary/webflow-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/webflow-vocabulary.yml
- group: build
  title: ''
  type: Integrations
  url: https://webflow.com/integrations
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/webflow/mcp-server
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/webflow/webflow-skills
- group: agent
  title: ''
  type: LlmsText
  url: https://webflow.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/webflow/terms/webflow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/webflow-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/webflow/privacy/webflow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/webflow-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/webflow/eligibility/webflow-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/webflow-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/webflow/data-license/webflow-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/webflow-data-license.yml
created: '2026-03-16'
description: Webflow provides a visual web development platform with a comprehensive REST API for programmatically managing sites, CMS collections, ecommerce, assets, users, and forms. The Data API enables developers to build integrations, automate workflows, and extend Webflow's core functionality.
examples:
- key_count: 7
  name: Webflow Collection Item Example
  slug: webflow-collection-item-example
- key_count: 10
  name: Webflow Order Example
  slug: webflow-order-example
- key_count: 13
  name: Webflow Site Example
  slug: webflow-site-example
- key_count: 7
  name: Webflow Webhook Example
  slug: webflow-webhook-example
features:
- description: Drag-and-drop visual design with clean, production-ready HTML/CSS/JS output.
  name: Visual Web Builder
- description: Programmatic management of CMS collections and items for dynamic content publishing.
  name: CMS API
- description: Complete ecommerce API for products, SKUs, orders, inventory, and payment integration.
  name: Ecommerce API
- description: Secure OAuth 2.0 authorization for building Webflow App integrations.
  name: OAuth 2.0
- description: Real-time event notifications for form submissions, publishing, ecommerce events, and CMS changes.
  name: Webhooks
- description: AsyncAPI specification documenting all Webflow webhook event schemas.
  name: AsyncAPI Webhooks
- description: Build custom panels and tools that run inside the Webflow Designer application.
  name: Designer Extensions
- description: Programmatically publish Webflow sites to staging or custom production domains.
  name: Site Publishing API
finops:
- has_sources: true
  method: generated
  name: Webflow Finops
  primary_unit: ''
  service_category: Web Publishing / CMS
  slug: webflow-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/webflow.png
integrations:
- description: No-code Webflow integration for automating workflows with 5,000+ apps.
  name: Zapier
- description: Visual automation platform for complex Webflow workflow automation.
  name: Make (Integromat)
- description: Connect Airtable as a data source for Webflow CMS content.
  name: Airtable
- description: Sync Webflow form submissions and data with HubSpot CRM.
  name: HubSpot
- description: Import Shopify product catalog into Webflow ecommerce.
  name: Shopify
- description: Add membership and authentication features to Webflow sites.
  name: Memberstack
json_schemas:
- name: Webflow Collection Item
  property_count: 8
  slug: webflow-collection-item
- name: Webflow Ecommerce Order
  property_count: 32
  slug: webflow-order
- name: Webflow Site
  property_count: 14
  slug: webflow-site
- name: Webflow Webhook
  property_count: 8
  slug: webflow-webhook
json_structures:
- name: Webflow Collection Item Structure
  property_count: 8
  slug: webflow-collection-item-structure
- name: Webflow Order Structure
  property_count: 32
  slug: webflow-order-structure
- name: Webflow Site Structure
  property_count: 14
  slug: webflow-site-structure
- name: Webflow Webhook Structure
  property_count: 8
  slug: webflow-webhook-structure
jsonld:
- class_count: 18
  name: Webflow Context
  property_count: 7
  slug: webflow-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
- description: Remote MCP server at mcp.webflow.com over HTTP.
  name: Webflow MCP Server
  slug: webflow
modified: '2026-05-19'
name: Webflow
nav: Providers
network: true
overview: 'Webflow publishes 16 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Asset Folders API, Assets API, Collections API, and 17 more. Tagged areas include CMS, E-Commerce, No-Code, and Web Development.


  The Webflow catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Webflow''s developer surface includes authentication, developer portal, documentation, getting-started guide, engineering blog, support, signup flow, and 50 more developer resources.'
plans:
- name: Webflow Plans Pricing
  plan_count: 14
  slug: webflow-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 5
  name: Webflow Rate Limits
  slug: webflow-rate-limits
rules:
- authorship: generated
  effective_rule_count: 37
  extends:
  - spectral:asyncapi
  name: Webflow — asyncapi rules
  rule_count: 10
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 8
  slug: webflow-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Webflow — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: webflow-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 26
  extends: []
  name: Webflow API Rules
  rule_count: 26
  severity_counts:
    error: 8
    hint: 0
    info: 8
    warn: 10
  slug: webflow-spectral-rules
scopes:
- name: Webflow Scopes
  scope_count: 29
  slug: webflow-scopes
  summary_line: 29 scopes · authorizationCode
score:
  band: strong
  composite: 60.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.65
  coverage:
    artifact_dirs: 38
    catalog_earned: 53.0
    catalog_earned_first_party: 0.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 27.3
    contract_quality: 66.3
    developer_ergonomics: 63.3
    discoverability: 63.3
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 60.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/webflow/webflow-2026-06-20T201330.png
security:
- kind: authentication
  name: Webflow Authentication
  slug: webflow-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Webflow Domain Security
  slug: webflow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Webflow Vulnerability Disclosure
  slug: webflow-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Webflow Trust Center
  slug: webflow-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, GDPR
skill_count: 25
skills:
- name: webflow-cli:cloud
  slug: webflow-cli-cloud
- name: webflow-cli:code-component
  slug: webflow-cli-code-component
- name: webflow-cli:designer-extension
  slug: webflow-cli-designer-extension
- name: webflow-cli:devlink
  slug: webflow-cli-devlink
- name: webflow-cli:troubleshooter
  slug: webflow-cli-troubleshooter
- name: webflow-code-component:component-audit
  slug: webflow-code-component-component-audit
- name: webflow-code-component:component-scaffold
  slug: webflow-code-component-component-scaffold
- name: webflow-code-component:convert-component
  slug: webflow-code-component-convert-component
- name: webflow-code-component:deploy-guide
  slug: webflow-code-component-deploy-guide
- name: webflow-code-component:local-dev-setup
  slug: webflow-code-component-local-dev-setup
- name: webflow-code-component:pre-deploy-check
  slug: webflow-code-component-pre-deploy-check
- name: webflow-code-component:troubleshoot-deploy
  slug: webflow-code-component-troubleshoot-deploy
- name: webflow-mcp:accessibility-audit
  slug: webflow-mcp-accessibility-audit
- name: webflow-mcp:asset-audit
  slug: webflow-mcp-asset-audit
- name: webflow-mcp:bulk-cms-update
  slug: webflow-mcp-bulk-cms-update
- name: webflow-mcp:cms-best-practices
  slug: webflow-mcp-cms-best-practices
- name: webflow-mcp:cms-collection-setup
  slug: webflow-mcp-cms-collection-setup
- name: webflow-mcp:custom-code-management
  slug: webflow-mcp-custom-code-management
- name: webflow-mcp:designer-tools
  slug: webflow-mcp-designer-tools
- name: webflow-mcp:flowkit-naming
  slug: webflow-mcp-flowkit-naming
- name: webflow-mcp:link-checker
  slug: webflow-mcp-link-checker
- name: webflow-mcp:review-comments
  slug: webflow-mcp-review-comments
- name: webflow-mcp:safe-publish
  slug: webflow-mcp-safe-publish
- name: webflow-mcp:site-activity
  slug: webflow-mcp-site-activity
slug: webflow
tags:
- CMS
- E-Commerce
- No-Code
- Web Development
use_cases:
- description: Use Webflow as a headless CMS, managing content via the API with any frontend framework.
  name: Headless CMS
- description: Automatically create, update, and publish CMS items from external databases or APIs.
  name: Content Automation
- description: Sync Webflow product catalog and orders with ERP, PIM, or inventory management systems.
  name: Ecommerce Integration
- description: Manage content and publishing across multiple Webflow sites from a centralized platform.
  name: Multi-Site Management
- description: Process form submissions via webhooks to integrate with CRM or marketing automation.
  name: Form Processing
- description: Trigger Webflow site publishing as part of automated content approval or CI/CD workflows.
  name: Site Deployment Pipeline
website: https://webflow.com/
---
