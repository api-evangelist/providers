---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.8
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 165
  human_in_the_loop: 0
  name: LeafLink Agentic Access
  operation_count: 380
  slug: leaflink-agentic-access
  summary_line: 380 operations · 165 acting
api_count: 2
apis:
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The ActiveEntry API from LeafLink — 2 operation(s) for activeentry.
  name: LeafLink Active Entry API
  slug: leaflink-activeentry-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: The `CompanyActivityEntry` model represents a CRM action taken by a staff member that relates to a customer, with an optional description.
  name: LeafLink Activity Entries API
  slug: leaflink-activity-entries-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The batch API from LeafLink — 2 operation(s) for batch.
  name: LeafLink Batch API
  slug: leaflink-batch-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: The batch-documents API from LeafLink — 2 operation(s) for batch-documents.
  name: LeafLink Batch Documents API
  slug: leaflink-batch-documents-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The batches API from LeafLink — 3 operation(s) for batches.
  name: LeafLink Batches API
  slug: leaflink-batches-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Brand API from LeafLink — 4 operation(s) for brand.
  name: LeafLink Brand API
  slug: leaflink-brand-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The brands API from LeafLink — 3 operation(s) for brands.
  name: LeafLink Brands API
  slug: leaflink-brands-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: The buyer-orders API from LeafLink — 1 operation(s) for buyer-orders.
  name: LeafLink Buyer Orders API
  slug: leaflink-buyer-orders-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Buyer Product Image API from LeafLink — 2 operation(s) for buyer product image.
  name: LeafLink Buyer Product Image API
  slug: leaflink-buyer-product-image-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The chats API from LeafLink — 4 operation(s) for chats.
  name: LeafLink Chats API
  slug: leaflink-chats-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: The companies API from LeafLink — 2 operation(s) for companies.
  name: LeafLink Companies API
  slug: leaflink-companies-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Company API from LeafLink — 1 operation(s) for company.
  name: LeafLink Company API
  slug: leaflink-company-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The company_messages API from LeafLink — 2 operation(s) for company_messages.
  name: LeafLink Company Messages API
  slug: leaflink-company-messages-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: The company-staff API from LeafLink — 2 operation(s) for company-staff.
  name: LeafLink Company Staff API
  slug: leaflink-company-staff-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The compliance API from LeafLink — 4 operation(s) for compliance.
  name: LeafLink Compliance API
  slug: leaflink-compliance-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Contact API from LeafLink — 2 operation(s) for contact.
  name: LeafLink Contact API
  slug: leaflink-contact-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The contacts API from LeafLink — 4 operation(s) for contacts.
  name: LeafLink Contacts API
  slug: leaflink-contacts-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: The Credit model represents credits granted by a seller company to a customer for use in future purchases. Read-only.
  name: LeafLink Credits API
  slug: leaflink-credits-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Customer API from LeafLink — 4 operation(s) for customer.
  name: LeafLink Customer API
  slug: leaflink-customer-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Customer Group API from LeafLink — 4 operation(s) for customer group.
  name: LeafLink Customer Group API
  slug: leaflink-customer-group-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The customer_statuses API from LeafLink — 4 operation(s) for customer_statuses.
  name: LeafLink Customer Statuses API
  slug: leaflink-customer-statuses-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: The `CompanyCustomerTier` represents a set of read only objects depicting a customer's tier in relationship to a company.
  name: LeafLink Customer Tiers API
  slug: leaflink-customer-tiers-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The customers API from LeafLink — 7 operation(s) for customers.
  name: LeafLink Customers API
  slug: leaflink-customers-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Dashboard API from LeafLink — 1 operation(s) for dashboard.
  name: LeafLink Dashboard API
  slug: leaflink-dashboard-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The deliveries API from LeafLink — 1 operation(s) for deliveries.
  name: LeafLink Deliveries API
  slug: leaflink-deliveries-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The distribution-zones API from LeafLink — 2 operation(s) for distribution-zones.
  name: LeafLink Distribution Zones API
  slug: leaflink-distribution-zones-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The express_menus API from LeafLink — 2 operation(s) for express_menus.
  name: LeafLink Express Menus API
  slug: leaflink-express-menus-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The facilities API from LeafLink — 4 operation(s) for facilities.
  name: LeafLink Facilities API
  slug: leaflink-facilities-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The inventory API from LeafLink — 4 operation(s) for inventory.
  name: LeafLink Inventory API
  slug: leaflink-inventory-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The inventory-command API from LeafLink — 13 operation(s) for inventory-command.
  name: LeafLink Inventory Command API
  slug: leaflink-inventory-command-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: The `InventoryItem` model represents items of a particular inventory batch at a given facility.
  name: LeafLink Inventory Items API
  slug: leaflink-inventory-items-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The inventory-query API from LeafLink — 10 operation(s) for inventory-query.
  name: LeafLink Inventory Query API
  slug: leaflink-inventory-query-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The inventory-v2 API from LeafLink — 12 operation(s) for inventory-v2.
  name: LeafLink Inventory V2 API
  slug: leaflink-inventory-v2-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Invoice Recorded Payment API from LeafLink — 1 operation(s) for invoice recorded payment.
  name: LeafLink Invoice Recorded Payment API
  slug: leaflink-invoice-recorded-payment-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: The LicenseType model represents a category of state-issued licenses.
  name: LeafLink License Types API
  slug: leaflink-license-types-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: The License model represents a single state-issued license held by a Company.
  name: LeafLink Licenses API
  slug: leaflink-licenses-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: The LineItem model represents a single entry in an itemized purchase order.
  name: LeafLink Line Items API
  slug: leaflink-line-items-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Logistics Transport API from LeafLink — 8 operation(s) for logistics transport.
  name: LeafLink Logistics Transport API
  slug: leaflink-logistics-transport-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The managed_companies API from LeafLink — 4 operation(s) for managed_companies.
  name: LeafLink Managed Companies API
  slug: leaflink-managed-companies-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Messages API from LeafLink — 1 operation(s) for messages.
  name: LeafLink Messages API
  slug: leaflink-messages-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The notification API from LeafLink — 1 operation(s) for notification.
  name: LeafLink Notification API
  slug: leaflink-notification-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Notification Preferences API from LeafLink — 2 operation(s) for notification preferences.
  name: LeafLink Notification Preferences API
  slug: leaflink-notification-preferences-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: The order-comments API from LeafLink — 1 operation(s) for order-comments.
  name: LeafLink Order Comments API
  slug: leaflink-order-comments-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: The order-event-logs API from LeafLink — 2 operation(s) for order-event-logs.
  name: LeafLink Order Event Logs API
  slug: leaflink-order-event-logs-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: The order-payments API from LeafLink — 3 operation(s) for order-payments.
  name: LeafLink Order Payments API
  slug: leaflink-order-payments-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: The order-sales-reps API from LeafLink — 2 operation(s) for order-sales-reps.
  name: LeafLink Order Sales Reps API
  slug: leaflink-order-sales-reps-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: Access the order object
  name: LeafLink Orders Received API
  slug: leaflink-orders-received-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The package API from LeafLink — 1 operation(s) for package.
  name: LeafLink Package API
  slug: leaflink-package-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Payment Contract API from LeafLink — 2 operation(s) for payment contract.
  name: LeafLink Payment Contract API
  slug: leaflink-payment-contract-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The payments API from LeafLink — 2 operation(s) for payments.
  name: LeafLink Payments API
  slug: leaflink-payments-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The poms API from LeafLink — 1 operation(s) for poms.
  name: LeafLink Poms API
  slug: leaflink-poms-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Pricing API from LeafLink — 2 operation(s) for pricing.
  name: LeafLink Pricing API
  slug: leaflink-pricing-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Product API from LeafLink — 7 operation(s) for product.
  name: LeafLink Product API
  slug: leaflink-product-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The product-assigned-to-buyer API from LeafLink — 1 operation(s) for product-assigned-to-buyer.
  name: LeafLink Product Assigned To Buyer API
  slug: leaflink-product-assigned-to-buyer-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The product-assignment-products API from LeafLink — 1 operation(s) for product-assignment-products.
  name: LeafLink Product Assignment Products API
  slug: leaflink-product-assignment-products-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: Manage assignments.
  name: LeafLink Product Batches API
  slug: leaflink-product-batches-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: The product-categories API from LeafLink — 2 operation(s) for product-categories.
  name: LeafLink Product Categories API
  slug: leaflink-product-categories-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Product Category API from LeafLink — 2 operation(s) for product category.
  name: LeafLink Product Category API
  slug: leaflink-product-category-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Product Dosage Unit API from LeafLink — 2 operation(s) for product dosage unit.
  name: LeafLink Product Dosage Unit API
  slug: leaflink-product-dosage-unit-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Product Grow Operation Type API from LeafLink — 1 operation(s) for product grow operation type.
  name: LeafLink Product Grow Operation Type API
  slug: leaflink-product-grow-operation-type-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Product Image API from LeafLink — 4 operation(s) for product image.
  name: LeafLink Product Image API
  slug: leaflink-product-image-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: Product images for display in the marketplace. Each product may have up to 5 images.
  name: LeafLink Product Images API
  slug: leaflink-product-images-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Product Line API from LeafLink — 2 operation(s) for product line.
  name: LeafLink Product Line API
  slug: leaflink-product-line-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: The product-lines API from LeafLink — 2 operation(s) for product-lines.
  name: LeafLink Product Lines API
  slug: leaflink-product-lines-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Product Listing State API from LeafLink — 1 operation(s) for product listing state.
  name: LeafLink Product Listing State API
  slug: leaflink-product-listing-state-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Product MVP API from LeafLink — 4 operation(s) for product mvp.
  name: LeafLink Product MVP API
  slug: leaflink-product-mvp-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Product Promotion API from LeafLink — 2 operation(s) for product promotion.
  name: LeafLink Product Promotion API
  slug: leaflink-product-promotion-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The product_promotions API from LeafLink — 1 operation(s) for product_promotions.
  name: LeafLink Product Promotions API
  slug: leaflink-product-promotions-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Product Specification API from LeafLink — 2 operation(s) for product specification.
  name: LeafLink Product Specification API
  slug: leaflink-product-specification-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: The product-subcategories API from LeafLink — 2 operation(s) for product-subcategories.
  name: LeafLink Product Subcategories API
  slug: leaflink-product-subcategories-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Product Subcategory API from LeafLink — 2 operation(s) for product subcategory.
  name: LeafLink Product Subcategory API
  slug: leaflink-product-subcategory-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Product Template API from LeafLink — 2 operation(s) for product template.
  name: LeafLink Product Template API
  slug: leaflink-product-template-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The products API from LeafLink — 4 operation(s) for products.
  name: LeafLink Products API
  slug: leaflink-products-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: The Report model represents a report download initiated by a User
  name: LeafLink Reports API
  slug: leaflink-reports-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: Product information for a retailer company.
  name: LeafLink Retailer Inventory API
  slug: leaflink-retailer-inventory-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The sales_invoices API from LeafLink — 2 operation(s) for sales_invoices.
  name: LeafLink Sales Invoices API
  slug: leaflink-sales-invoices-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The settings API from LeafLink — 2 operation(s) for settings.
  name: LeafLink Settings API
  slug: leaflink-settings-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The SplitIO API from LeafLink — 1 operation(s) for splitio.
  name: LeafLink Split IO API
  slug: leaflink-splitio-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The States API from LeafLink — 2 operation(s) for states.
  name: LeafLink States API
  slug: leaflink-states-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Strain API from LeafLink — 3 operation(s) for strain.
  name: LeafLink Strain API
  slug: leaflink-strain-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: The strains API from LeafLink — 2 operation(s) for strains.
  name: LeafLink Strains API
  slug: leaflink-strains-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The taxes API from LeafLink — 2 operation(s) for taxes.
  name: LeafLink Taxes API
  slug: leaflink-taxes-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The traceability API from LeafLink — 22 operation(s) for traceability.
  name: LeafLink Traceability API
  slug: leaflink-traceability-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The transportation API from LeafLink — 5 operation(s) for transportation.
  name: LeafLink Transportation API
  slug: leaflink-transportation-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Unit Denomination API from LeafLink — 2 operation(s) for unit denomination.
  name: LeafLink Unit Denomination API
  slug: leaflink-unit-denomination-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The Unit of Measure API from LeafLink — 2 operation(s) for unit of measure.
  name: LeafLink Unit of Measure API
  slug: leaflink-unit-of-measure-api
- baseURL: https://api.leaflink.com
  baseurl_source: declared
  description: The vendors API from LeafLink — 3 operation(s) for vendors.
  name: LeafLink Vendors API
  slug: leaflink-vendors-api
- baseURL: https://app.leaflink.com/api/v2
  baseurl_source: contract
  description: The Promocode model represents a promotional discount code for a specific Brand.
  name: LeafLink Promo Codes API
  slug: leaflink-promo-codes-api
artifact_total: 103
asyncapis:
- description: ''
  name: Leaflink Webhooks
  slug: leaflink-webhooks
common:
- group: company
  title: ''
  type: Blog
  url: https://www.leaflink.com/press/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.leaflink.com/press/feed/
- group: commercial
  href: https://artifacts.apis.io/leaflink/plans/leaflink-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leaflink-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/leaflink/capabilities/leaflink-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/leaflink-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/leaflink/overlays/leaflink-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/leaflink-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/leaflink/overlays/leaflink-marketplace-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/leaflink-marketplace-v2-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.leaflink.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.leaflink.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.leaflink.com/api/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.leaflink.com/api/ref/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.leaflink.com/api/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://developer.leaflink.com/support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.leaflink.com/
- group: company
  title: ''
  type: Blog
  url: https://www.leaflink.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.leaflink.com/blog/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LeafLink
- group: commercial
  title: ''
  type: Pricing
  url: https://www.leaflink.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.leaflink.com/signup/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.leaflink.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.leaflink.com/privacy-policy/
- group: company
  title: ''
  type: About
  url: https://www.leaflink.com/about-us/
- group: auth
  href: https://artifacts.apis.io/leaflink/authentication/leaflink-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leaflink-authentication.yml
- group: design
  href: https://artifacts.apis.io/leaflink/conventions/leaflink-conventions.yml
  title: ''
  type: Conventions
  url: conventions/leaflink-conventions.yml
- group: design
  href: https://artifacts.apis.io/leaflink/errors/leaflink-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/leaflink-problem-types.yml
- group: design
  href: https://artifacts.apis.io/leaflink/lifecycle/leaflink-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/leaflink-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/leaflink/changelog/leaflink-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/leaflink-changelog.yml
- group: start
  href: https://artifacts.apis.io/leaflink/sandbox/leaflink-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/leaflink-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/leaflink/rate-limits/leaflink-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/leaflink-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/leaflink/conformance/leaflink-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leaflink-conformance.yml
- group: design
  href: https://artifacts.apis.io/leaflink/data-model/leaflink-data-model.yml
  title: ''
  type: DataModel
  url: data-model/leaflink-data-model.yml
- group: build
  href: https://artifacts.apis.io/leaflink/packages/leaflink-packages.yml
  title: ''
  type: Packages
  url: packages/leaflink-packages.yml
- group: design
  href: https://artifacts.apis.io/leaflink/components/leaflink-components.yml
  title: ''
  type: Components
  url: components/leaflink-components.yml
- group: design
  href: https://artifacts.apis.io/leaflink/asyncapi/leaflink-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/leaflink-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/leaflink/mcp/leaflink-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/leaflink-mcp.yml
- group: agent
  href: https://artifacts.apis.io/leaflink/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/leaflink/agentic-access/leaflink-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/leaflink-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/leaflink/llms/leaflink-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leaflink-llms.txt
- group: auth
  href: https://artifacts.apis.io/leaflink/security/leaflink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leaflink-domain-security.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.leaflink.com/
- group: commercial
  href: https://artifacts.apis.io/leaflink/terms/leaflink-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/leaflink-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/leaflink/privacy/leaflink-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/leaflink-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/leaflink/eligibility/leaflink-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/leaflink-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/leaflink/ai-preferences/leaflink-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/leaflink-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/leaflink/data-license/leaflink-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/leaflink-data-license.yml
created: '2026-08-01'
description: LeafLink is the wholesale cannabis marketplace and B2B commerce platform connecting licensed cannabis brands, distributors and retailers across roughly 30 US markets. The platform bundles a wholesale marketplace, order management, payments and net terms (LeafLink Financial), logistics and transportation, inventory management, seed-to-sale traceability integration, compliance and licensing, advertising and market insights into one system of record for regulated cannabis wholesale. LeafLink publishes a public REST API at api.leaflink.com — the current dated version 2022-10-31, authenticated with JWT bearer tokens, spanning 182 paths and 269 operations across products, orders, customers, inventory, payments, logistics, traceability, compliance, taxes and messaging — alongside a legacy Marketplace V2 API at app.leaflink.com/api/v2 with 66 paths and 111 operations. Both are documented with OpenAPI on the LeafLink Developer Hub, and the platform supports HMAC-signed webhooks for order
  and product events.
finops:
- has_sources: true
  method: derived
  name: LeafLink Finops
  primary_unit: ''
  service_category: ''
  slug: leaflink-finops
  template: true
image: https://www.leaflink.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: LeafLink
nav: Providers
network: true
overview: 'LeafLink publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 88 APIs, including Active Entry API, Activity Entries API, Batch API, and 85 more. Tagged areas include Cannabis, Wholesale, B2B Marketplace, Supply Chain, and Payments.


  The LeafLink catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  LeafLink''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, pricing, signup flow, and 37 more developer resources.'
plans:
- name: LeafLink Plans Pricing
  plan_count: 2
  slug: leaflink-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 3
  name: LeafLink Rate Limits
  slug: leaflink-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: LeafLink API Rules
  rule_count: 59
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 12
  slug: leaflink-rules
score:
  band: strong
  composite: 62.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.28
      facet: regulatory
      mean: 19.5
      score: 21.4
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 59.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.23
  coverage:
    artifact_dirs: 40
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 60.5
    developer_ergonomics: 66.1
    discoverability: 73.2
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 88
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/leaflink/leaflink-2026-08-07T171512.png
security:
- kind: authentication
  name: LeafLink Authentication
  slug: leaflink-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: LeafLink Domain Security
  slug: leaflink-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: LeafLink Trust Center
  slug: leaflink-trust-center
  summary_line: trust center published
skill_count: 6
skills:
- name: Dispatch a delivery and manage transportation
  slug: leaflink-dispatch-delivery
- name: Onboard and verify a wholesale customer
  slug: leaflink-onboard-customer
- name: Reconcile payments and invoices
  slug: leaflink-payments-and-invoices
- name: Process orders received
  slug: leaflink-process-received-orders
- name: Reconcile inventory across facilities
  slug: leaflink-reconcile-inventory
- name: Sync a brand product catalog
  slug: leaflink-sync-product-catalog
slug: leaflink
tags:
- Cannabis
- Wholesale
- B2B Marketplace
- Supply Chain
- Payments
- Logistics
- Inventory
- Compliance
- Traceability
- E-Commerce
- Distribution
- Retail
website: https://www.leaflink.com/
---
