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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 3
  name: Kajabi Agentic Access
  operation_count: 77
  slug: kajabi-agentic-access
  summary_line: 77 operations · 23 acting · 3 human-in-the-loop
api_count: 2
apis:
- description: The primary Kajabi API covering all resources.
  name: Kajabi Main API
  slug: kajabi-main-api
- baseURL: https://api.kajabi.com
  baseurl_source: declared
  description: The Authentication API from Kajabi — 2 operation(s) for authentication.
  name: Kajabi Authentication API
  phrasing_intents:
  - id: postV1OauthToken
    intent: Get an access token
    question: How do I get an access token for the Kajabi API?
  - id: postV1OauthRevoke
    intent: Revoke an access or refresh token
    question: How do I log out of the API by revoking a token?
  phrasing_ops: 2
  slug: kajabi-authentication-api
- baseURL: https://api.kajabi.com
  baseurl_source: declared
  description: The Blog posts API from Kajabi — 2 operation(s) for blog posts.
  name: Kajabi Blog posts API
  phrasing_intents:
  - id: getV1BlogPosts
    intent: List blog posts
    question: What blog posts have I published?
  - id: getV1BlogPostsById
    intent: Get a blog post
    question: How do I read the content of one blog post?
  phrasing_ops: 2
  slug: kajabi-blog-posts-api
- baseURL: https://api.kajabi.com
  baseurl_source: declared
  description: The Contact Notes API from Kajabi — 2 operation(s) for contact notes.
  name: Kajabi Contact Notes API
  phrasing_intents:
  - id: getV1ContactNotes
    intent: List contact notes
    question: How do I see notes left on a contact?
  - id: postV1ContactNotes
    intent: Add a note to a contact
    question: How do I leave a note on a customer's profile?
  - id: getV1ContactNotesById
    intent: Get a contact note
    question: What does a specific contact note say?
  - id: patchV1ContactNotesById
    intent: Edit a contact note
    question: Can I change the text of a note I already left?
  - id: deleteV1ContactNotesById
    intent: Delete a contact note
    question: How do I permanently remove a note from a contact?
  phrasing_ops: 5
  slug: kajabi-contact-notes-api
- baseURL: https://api.kajabi.com
  baseurl_source: declared
  description: The Contact Tags API from Kajabi — 2 operation(s) for contact tags.
  name: Kajabi Contact Tags API
  phrasing_intents:
  - id: getV1ContactTags
    intent: List contact tags
    question: What contact tags exist on my site?
  - id: getV1ContactTagsById
    intent: Get a contact tag
    question: How do I look up one contact tag by ID?
  phrasing_ops: 2
  slug: kajabi-contact-tags-api
- baseURL: https://api.kajabi.com
  baseurl_source: declared
  description: The Contacts API from Kajabi — 4 operation(s) for contacts.
  name: Kajabi Contacts API
  phrasing_intents:
  - id: postV1Contacts
    intent: Create a contact
    question: How do I add a new customer to a site?
  - id: getV1Contacts
    intent: List contacts
    question: How do I get the email addresses of everyone who bought a product?
  - id: getV1ContactsById
    intent: Get a contact's details
    question: What address and phone number does a contact have?
  - id: patchV1ContactsById
    intent: Update a contact
    question: Can I change a contact's phone number?
  - id: deleteV1ContactsById
    intent: Delete a contact
    question: How do I remove a contact from a site?
  - id: getV1ContactsByContactIdRelationshipsOffers
    intent: List a contact's offers
    question: Which offers has a contact been granted?
  - id: postV1ContactsByContactIdRelationshipsOffers
    intent: Grant an offer to a contact
    question: How do I give a contact a course or product?
  - id: deleteV1ContactsByContactIdRelationshipsOffers
    intent: Revoke an offer from a contact
    question: How do I take away a course from a contact?
  phrasing_ops: 13
  slug: kajabi-contacts-api
- baseURL: https://api.kajabi.com
  baseurl_source: declared
  description: The Courses API from Kajabi — 2 operation(s) for courses.
  name: Kajabi Courses API
  phrasing_intents:
  - id: getV1Courses
    intent: List courses
    question: Which courses are available to offer or sell?
  - id: getV1CoursesById
    intent: Get a course
    question: What is the description and thumbnail of a course?
  phrasing_ops: 2
  slug: kajabi-courses-api
- baseURL: https://api.kajabi.com
  baseurl_source: declared
  description: The Custom Fields API from Kajabi — 2 operation(s) for custom fields.
  name: Kajabi Custom Fields API
  phrasing_intents:
  - id: getV1CustomFields
    intent: List custom fields
    question: What custom fields are defined for contacts?
  - id: getV1CustomFieldsById
    intent: Get a custom field
    question: What type and required setting does a custom field have?
  phrasing_ops: 2
  slug: kajabi-custom-fields-api
- baseURL: https://api.kajabi.com
  baseurl_source: declared
  description: The Customers API from Kajabi — 3 operation(s) for customers.
  name: Kajabi Customers API
  phrasing_intents:
  - id: getV1Customers
    intent: List customers
    question: How do I find customers who joined in the last 30 days?
  - id: getV1CustomersById
    intent: Get a customer's details
    question: What is a specific customer's name and email?
  - id: getV1CustomersByCustomerIdRelationshipsOffers
    intent: List a customer's offers
    question: Which offers has a customer been granted?
  - id: postV1CustomersByCustomerIdRelationshipsOffers
    intent: Grant offers to a customer
    question: How do I give a customer a free offer?
  - id: deleteV1CustomersByCustomerIdRelationshipsOffers
    intent: Revoke offers from a customer
    question: How do I take away a customer's offer?
  - id: patchV1CustomersByCustomerIdRelationshipsOffers
    intent: Replace a customer's offers
    question: Can I swap a customer's current offers for new ones?
  phrasing_ops: 6
  slug: kajabi-customers-api
- baseURL: https://api.kajabi.com
  baseurl_source: declared
  description: The Forms API from Kajabi — 5 operation(s) for forms.
  name: Kajabi Forms API
  phrasing_intents:
  - id: getV1FormSubmissions
    intent: List form submissions
    question: How do I pull every submission from a contact form?
  - id: getV1FormSubmissionsById
    intent: Get a form submission
    question: What did a particular person submit in a form?
  - id: getV1Forms
    intent: List contact forms
    question: Which contact forms exist on my site?
  - id: getV1FormsById
    intent: Get a contact form
    question: What fields and settings does a contact form have?
  - id: postV1FormsByIdSubmit
    intent: Submit a contact form
    question: How do I capture a visitor's name and email from a form?
  phrasing_ops: 5
  slug: kajabi-forms-api
- baseURL: https://api.kajabi.com
  baseurl_source: declared
  description: The Kajabi Payments Payouts API from Kajabi — 2 operation(s) for kajabi payments payouts.
  name: Kajabi Payments Payouts API
  phrasing_intents:
  - id: getV1KajabiPaymentsPayouts
    intent: List Kajabi Payments payouts
    question: How do I see payouts sent to my bank account?
  - id: getV1KajabiPaymentsPayoutsById
    intent: Get a Kajabi Payments payout
    question: What transactions made up a particular payout?
  phrasing_ops: 2
  slug: kajabi-kajabi-payments-payouts-api
- baseURL: https://api.kajabi.com
  baseurl_source: declared
  description: The Landing pages API from Kajabi — 2 operation(s) for landing pages.
  name: Kajabi Landing pages API
  phrasing_intents:
  - id: getV1LandingPages
    intent: List landing pages
    question: Which landing pages do I have access to?
  - id: getV1LandingPagesById
    intent: Get a landing page
    question: What is the URL and publish date of one landing page?
  phrasing_ops: 2
  slug: kajabi-landing-pages-api
- baseURL: https://api.kajabi.com
  baseurl_source: declared
  description: The Me API from Kajabi — 1 operation(s) for me.
  name: Kajabi Me API
  phrasing_intents:
  - id: getV1Me
    intent: Get my user profile
    question: What name and email does Kajabi have on file for me?
  phrasing_ops: 1
  slug: kajabi-me-api
- baseURL: https://api.kajabi.com
  baseurl_source: declared
  description: The Offers API from Kajabi — 3 operation(s) for offers.
  name: Kajabi Offers API
  phrasing_intents:
  - id: getV1Offers
    intent: List offers
    question: Which offers are live on my site?
  - id: getV1OffersById
    intent: Get an offer
    question: What are the details of a specific offer?
  - id: getV1OffersByOfferIdRelationshipsProducts
    intent: List an offer's products
    question: Which products are attached to an offer?
  phrasing_ops: 3
  slug: kajabi-offers-api
- baseURL: https://api.kajabi.com
  baseurl_source: declared
  description: The Orders API from Kajabi — 4 operation(s) for orders.
  name: Kajabi Orders API
  phrasing_intents:
  - id: getV1OrderItems
    intent: List items in orders
    question: Which products or offers are in a customer's order?
  - id: getV1OrderItemsById
    intent: Get an order item
    question: How do I see the quantity and price of one item in an order?
  - id: getV1Orders
    intent: List orders
    question: What orders have been placed on my site?
  - id: getV1OrdersById
    intent: Get an order
    question: How do I see all the items and payments in one order?
  phrasing_ops: 4
  slug: kajabi-orders-api
- baseURL: https://api.kajabi.com
  baseurl_source: declared
  description: The Podcasts API from Kajabi — 2 operation(s) for podcasts.
  name: Kajabi Podcasts API
  phrasing_intents:
  - id: getV1Podcasts
    intent: List podcasts
    question: Which podcasts are set up on my Kajabi site?
  - id: getV1PodcastsById
    intent: Get a podcast
    question: How do I see the details of one podcast?
  phrasing_ops: 2
  slug: kajabi-podcasts-api
- baseURL: https://api.kajabi.com
  baseurl_source: declared
  description: The Products API from Kajabi — 2 operation(s) for products.
  name: Kajabi Products API
  phrasing_intents:
  - id: getV1Products
    intent: List products
    question: Which products are available to grant to contacts?
  - id: getV1ProductsById
    intent: Get a product
    question: What are the details of one product?
  phrasing_ops: 2
  slug: kajabi-products-api
- baseURL: https://api.kajabi.com
  baseurl_source: declared
  description: The Purchases API from Kajabi — 5 operation(s) for purchases.
  name: Kajabi Purchases API
  phrasing_intents:
  - id: getV1Purchases
    intent: List customer purchases
    question: Which purchases has a customer made on my site?
  - id: getV1PurchasesById
    intent: Get a purchase
    question: What was the amount and payment type of a specific purchase?
  - id: postV1PurchasesByIdReactivate
    intent: Reactivate a purchase
    question: Can I reactivate a purchase that was deactivated?
  - id: postV1PurchasesByIdDeactivate
    intent: Deactivate a purchase
    question: Can I deactivate a purchase without cancelling its subscription?
  - id: postV1PurchasesByIdCancelSubscription
    intent: Cancel a purchase's subscription
    question: How do I cancel the subscription behind a purchase?
  phrasing_ops: 5
  slug: kajabi-purchases-api
- baseURL: https://api.kajabi.com
  baseurl_source: declared
  description: The Sites API from Kajabi — 4 operation(s) for sites.
  name: Kajabi Sites API
  phrasing_intents:
  - id: getV1Sites
    intent: List sites
    question: Which sites does the current user have access to?
  - id: getV1SitesById
    intent: Get a site's details
    question: What is the title and subdomain of a site?
  - id: getV1WebsitePages
    intent: List website pages
    question: Which website pages can I access across my Kajabi sites?
  - id: getV1WebsitePagesById
    intent: Get a website page
    question: What is the URL of a website page?
  phrasing_ops: 4
  slug: kajabi-sites-api
- baseURL: https://api.kajabi.com
  baseurl_source: declared
  description: The Transactions API from Kajabi — 2 operation(s) for transactions.
  name: Kajabi Transactions API
  phrasing_intents:
  - id: getV1Transactions
    intent: List completed payment transactions
    question: Which payments actually went through on my site last month?
  - id: getV1TransactionsById
    intent: Get a transaction's details
    question: What was the amount and tax on one specific transaction?
  phrasing_ops: 2
  slug: kajabi-transactions-api
- baseURL: https://api.kajabi.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Version API from Kajabi — 1 operation(s) for version.
  name: Kajabi Version API
  phrasing_intents:
  - id: getV1Version
    intent: Check the current API version
    question: Which version of the Kajabi API is currently live?
  phrasing_ops: 1
  slug: kajabi-version-api
- baseURL: https://api.kajabi.com
  baseurl_source: declared
  description: The Webhooks API from Kajabi — 8 operation(s) for webhooks.
  name: Kajabi Webhooks API
  phrasing_intents:
  - id: getV1Hooks
    intent: List webhooks
    question: Which webhooks are subscribed to my site?
  - id: postV1Hooks
    intent: Subscribe a webhook
    question: How do I send a contact tag change to my own server?
  - id: getV1HooksById
    intent: Get a webhook
    question: What URL and event does a specific webhook use?
  - id: deleteV1HooksById
    intent: Delete a webhook
    question: How do I stop a webhook from firing?
  - id: getV1HooksTagAddedSample
    intent: Get a sample tag added payload
    question: What does a contact tag added webhook payload look like?
  - id: getV1HooksTagRemovedSample
    intent: Get a sample tag removed payload
    question: What does a contact tag removed webhook payload look like?
  - id: getV1HooksFormSubmissionSample
    intent: Get a sample form submission payload
    question: What does a form submission webhook payload look like?
  - id: getV1HooksPurchaseSample
    intent: Get a sample purchase payload
    question: What does a purchase webhook payload look like?
  phrasing_ops: 10
  slug: kajabi-webhooks-api
- baseURL: https://api.kajabi.com
  baseurl_source: declared
  description: The Course Progress API from Kajabi, for course progress.
  name: Kajabi Course Progress API
  slug: kajabi-course-progress-api
artifact_total: 87
asyncapis:
- description: ''
  name: Kajabi Webhooks
  slug: kajabi-webhooks
collections:
- collection_type: open
  name: Kajabi API V1 Authentication API
  slug: open-kajabi-authentication-api
- collection_type: open
  name: Kajabi API V1 Authentication Blog posts API
  slug: open-kajabi-blog-posts-api
- collection_type: open
  name: Kajabi API V1 Authentication Contact Notes API
  slug: open-kajabi-contact-notes-api
- collection_type: open
  name: Kajabi API V1 Authentication Contact Tags API
  slug: open-kajabi-contact-tags-api
- collection_type: open
  name: Kajabi API V1 Authentication Contacts API
  slug: open-kajabi-contacts-api
- collection_type: open
  name: Kajabi API V1 Authentication Courses API
  slug: open-kajabi-courses-api
- collection_type: open
  name: Kajabi API V1 Authentication Custom Fields API
  slug: open-kajabi-custom-fields-api
- collection_type: open
  name: Kajabi API V1 Authentication Customers API
  slug: open-kajabi-customers-api
- collection_type: open
  name: Kajabi API V1 Authentication Forms API
  slug: open-kajabi-forms-api
- collection_type: open
  name: Kajabi API V1 Authentication Kajabi Payments Payouts API
  slug: open-kajabi-kajabi-payments-payouts-api
- collection_type: open
  name: Kajabi API V1 Authentication Landing pages API
  slug: open-kajabi-landing-pages-api
- collection_type: open
  name: Kajabi API V1 Authentication Me API
  slug: open-kajabi-me-api
- collection_type: open
  name: Kajabi API V1 Authentication Offers API
  slug: open-kajabi-offers-api
- collection_type: open
  name: Kajabi API V1 Authentication Orders API
  slug: open-kajabi-orders-api
- collection_type: open
  name: Kajabi API V1 Authentication Podcasts API
  slug: open-kajabi-podcasts-api
- collection_type: open
  name: Kajabi API V1 Authentication Products API
  slug: open-kajabi-products-api
- collection_type: open
  name: Kajabi API V1 Authentication Purchases API
  slug: open-kajabi-purchases-api
- collection_type: open
  name: Kajabi API V1 Authentication Sites API
  slug: open-kajabi-sites-api
- collection_type: open
  name: Kajabi API V1 Authentication Transactions API
  slug: open-kajabi-transactions-api
- collection_type: open
  name: Kajabi API V1 Authentication Version API
  slug: open-kajabi-version-api
- collection_type: open
  name: Kajabi API V1 Authentication Webhooks API
  slug: open-kajabi-webhooks-api
common:
- group: docs
  title: ''
  type: Documentation
  url: https://developers.kajabi.com/
- group: design
  href: https://artifacts.apis.io/kajabi/rules/kajabi-rules.yml
  title: ''
  type: Spectral
  url: rules/kajabi-rules.yml
- group: design
  href: https://artifacts.apis.io/kajabi/rules/kajabi-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/kajabi-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/kajabi/json-ld/kajabi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kajabi-context.jsonld
- group: agent
  href: https://artifacts.apis.io/kajabi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kajabi/asyncapi/kajabi-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/kajabi-webhooks.yml
- group: design
  href: https://artifacts.apis.io/kajabi/data-model/kajabi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kajabi-data-model.yml
- group: operate
  href: https://artifacts.apis.io/kajabi/changelog/kajabi-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kajabi-changelog.yml
- group: design
  href: https://artifacts.apis.io/kajabi/errors/kajabi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kajabi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kajabi/conformance/kajabi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kajabi-conformance.yml
- group: other
  href: https://artifacts.apis.io/kajabi/overlays/kajabi-authentication-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kajabi-authentication-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/kajabi/llms/kajabi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kajabi-llms.txt
- group: other
  href: https://artifacts.apis.io/kajabi/a2a/kajabi-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/kajabi-a2a.yml
- group: agent
  href: https://artifacts.apis.io/kajabi/mcp/kajabi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kajabi-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kajabi/well-known/kajabi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kajabi-well-known.yml
- group: other
  href: https://artifacts.apis.io/kajabi/hosts/kajabi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kajabi-hosts.yml
- group: build
  href: https://artifacts.apis.io/kajabi/integrations/kajabi-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/kajabi-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/kajabi/vendors/kajabi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kajabi-vendors.yml
- group: build
  href: https://artifacts.apis.io/kajabi/packages/kajabi-packages.yml
  title: ''
  type: SDKs
  url: packages/kajabi-packages.yml
- group: build
  href: https://artifacts.apis.io/kajabi/packages/kajabi-packages.yml
  title: ''
  type: Packages
  url: packages/kajabi-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kajabi.com/policies/terms
- group: operate
  title: ''
  type: Support
  url: https://help.kajabi.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kajabi.com/policies/privacy
- group: start
  title: ''
  type: Login
  url: https://id.kajabi.com/u/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.kajabi.com/llms.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://help.kajabi.com/en/articles/17174625-kajabi-payments-onboarding-required-documentation-by-region
- group: docs
  title: ''
  type: APIReference
  url: https://developers.kajabi.com/api-reference/introduction
- group: other
  href: https://artifacts.apis.io/kajabi/capabilities/kajabi-capability-edges.yml
  title: Kajabi Business Capability Map
  type: CapabilityMap
  url: capabilities/kajabi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kajabi/agentic-access/kajabi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kajabi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kajabi/security/kajabi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kajabi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kajabi/authentication/kajabi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kajabi-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.kajabi.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Kajabi
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kajabi
- group: company
  title: ''
  type: Blog
  url: https://www.kajabi.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kajabi.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kajabi.com
- group: other
  title: ''
  type: X
  url: https://x.com/Kajabi
- group: commercial
  href: https://artifacts.apis.io/kajabi/plans/kajabi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kajabi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kajabi/rate-limits/kajabi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kajabi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kajabi/finops/kajabi-finops.yml
  title: ''
  type: FinOps
  url: finops/kajabi-finops.yml
created: '2026-06-12'
description: Kajabi is an all-in-one creator platform that enables entrepreneurs and knowledge creators to build, market, and sell digital products including online courses, membership sites, coaching programs, and communities. The Kajabi Public API provides a RESTful interface for managing contacts, products, offers, purchases, orders, transactions, forms, webhooks, and more. API access requires OAuth 2.0 authentication and is available exclusively on the Pro plan. The API base URL is https://api.kajabi.com with versioned endpoints under /v1, and an OpenAPI specification is published in the public_api_docs GitHub repository.
examples:
- key_count: 8
  name: Kajabi Contacts Create Example
  slug: kajabi-contacts-create-example
- key_count: 8
  name: Kajabi Contacts List Example
  slug: kajabi-contacts-list-example
- key_count: 8
  name: Kajabi Offers List Example
  slug: kajabi-offers-list-example
- key_count: 8
  name: Kajabi Orders List Example
  slug: kajabi-orders-list-example
- key_count: 8
  name: Kajabi Products List Example
  slug: kajabi-products-list-example
- key_count: 8
  name: Kajabi Purchases List Example
  slug: kajabi-purchases-list-example
- key_count: 8
  name: Kajabi Transactions List Example
  slug: kajabi-transactions-list-example
- key_count: 8
  name: Kajabi Webhooks List Example
  slug: kajabi-webhooks-list-example
finops:
- has_sources: true
  method: derived
  name: Kajabi Finops
  primary_unit: 500 ai credits
  service_category: ''
  slug: kajabi-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kajabi.png
json_schemas:
- name: Blog Posts
  property_count: 9
  slug: blog_posts_attributes
- name: Contact Notes
  property_count: 3
  slug: contact_notes_attributes
- name: Contact Tags
  property_count: 1
  slug: contact_tags_attributes
- name: Contacts
  property_count: 17
  slug: contacts_attributes
- name: Courses
  property_count: 4
  slug: courses_attributes
- name: Custom Fields
  property_count: 4
  slug: custom_fields_attributes
- name: Customers
  property_count: 14
  slug: customers_attributes
- name: Form
  property_count: 6
  slug: form_attributes
- name: Form Submission
  property_count: 13
  slug: form_submission_attributes
- name: Hooks
  property_count: 5
  slug: hooks_attributes
- name: Landing Pages
  property_count: 5
  slug: landing_pages_attributes
- name: Me
  property_count: 4
  slug: me_attributes
- name: Offers
  property_count: 16
  slug: offers_attributes
- name: Orders
  property_count: 11
  slug: orders_attributes
- name: Podcasts
  property_count: 19
  slug: podcasts_attributes
- name: Products
  property_count: 10
  slug: products_attributes
- name: Purchases
  property_count: 17
  slug: purchases_attributes
- name: Sites
  property_count: 4
  slug: sites_attributes
- name: Transactions
  property_count: 9
  slug: transactions_attributes
- name: Website Pages
  property_count: 4
  slug: website_pages_attributes
jsonld:
- class_count: 69
  name: Kajabi Context
  property_count: 8
  slug: kajabi-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.kajabi.com over HTTP.
  name: Kajabi MCP Server
  slug: kajabi
modified: '2026-09-16'
name: Kajabi
nav: Providers
network: true
overview: 'Kajabi publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Authentication API, Blog posts API, Contact Notes API, and 20 more. Tagged areas include Creator Economy, Online Courses, Membership, E-Commerce, and Digital Products.


  The Kajabi catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Kajabi''s developer surface includes documentation, changelog, support, getting-started guide, API reference, authentication, engineering blog, and 34 more developer resources.'
plans:
- name: Kajabi Plans Pricing
  plan_count: 7
  slug: kajabi-plans-pricing
- name: Kajabi Price Estimates
  plan_count: 0
  slug: kajabi-price-estimates
random_paper: 10
rate_limits:
- limit_count: 0
  name: Kajabi Rate Limits
  slug: kajabi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Kajabi — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: kajabi-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Kajabi API Rules
  rule_count: 63
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 15
  slug: kajabi-rules
score:
  band: strong
  composite: 61.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 19.5
      score: 19.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.17
  coverage:
    artifact_dirs: 40
    catalog_earned: 78.0
    catalog_earned_first_party: 12.0
    catalog_gap: 37.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 31.8
    contract_quality: 82.7
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 40.5
  previous_composite: 61.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 22
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kajabi/kajabi-2026-06-20T183859.png
security:
- kind: authentication
  name: Kajabi Authentication
  slug: kajabi-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Kajabi Domain Security
  slug: kajabi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: kajabi-add-tag-to-contact
  slug: kajabi-add-tag-to-contact
  url: https://artifacts.apis.io/kajabi/skills/kajabi-add-tag-to-contact.md
- name: kajabi-grant-offer-to-customer
  slug: kajabi-grant-offer-to-customer
  url: https://artifacts.apis.io/kajabi/skills/kajabi-grant-offer-to-customer.md
- name: kajabi-submit-form
  slug: kajabi-submit-form
  url: https://artifacts.apis.io/kajabi/skills/kajabi-submit-form.md
slug: kajabi
tags:
- Creator Economy
- Online Courses
- Membership
- E-Commerce
- Digital Products
- Contacts
- Webhook
- Payments
website: https://www.kajabi.com
---
