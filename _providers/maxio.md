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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 42.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 183
  human_in_the_loop: 3
  name: Maxio Agentic Access
  operation_count: 285
  slug: maxio-agentic-access
  summary_line: 285 operations · 183 acting · 3 human-in-the-loop
api_count: 2
apis:
- baseURL: https://{site}.chargify.com
  baseurl_source: declared
  description: Use the Advance Invoice feature to issue, retrieve, or void an invoice for a subscription ahead of its normal billing schedule, collecting an outstanding balance before the next scheduled renewal. For
  name: Maxio Advance Invoice API
  phrasing_intents:
  - id: issueAdvanceInvoice
    intent: Issue an advance invoice for a subscription
    question: How do I bill a subscription for its next renewal date early?
  - id: readAdvanceInvoice
    intent: Read a subscription's advance invoice
    question: What is the amount of the advance invoice for a subscription?
  - id: voidAdvanceInvoice
    intent: Void a subscription's advance invoice
    question: How do I cancel an advance invoice before it's paid?
  phrasing_ops: 3
  slug: maxio-advance-invoice-api
- baseURL: https://{site}.chargify.com
  baseurl_source: declared
  description: API Exports allow you to generate and download bulk exports of subscriptions, invoices, and proforma invoices as asynchronous batch jobs, useful for reporting or migrating data outside the standard pa
  name: Maxio API Exports API
  phrasing_intents:
  - id: listExportedProformaInvoices
    intent: List proforma invoices from an export batch
    question: How do I download the proforma invoices from an export batch?
  - id: listExportedInvoices
    intent: List rows of an invoices export
    question: How do I page through the individual invoice rows in an exported batch?
  - id: listExportedSubscriptions
    intent: List subscriptions from an export batch
    question: How do I download the subscriptions from an export batch?
  - id: exportProformaInvoices
    intent: Export proforma invoices as a batch
    question: How do I export proforma invoices from a Relationship Invoicing site?
  - id: exportInvoices
    intent: Export invoices as a batch
    question: How do I export invoices to a file?
  - id: exportSubscriptions
    intent: Export subscriptions as a batch
    question: How do I export subscriptions to a file?
  - id: readProformaInvoicesExport
    intent: Check a proforma invoice export batch
    question: Has my proforma invoice export finished?
  - id: readInvoicesExport
    intent: Check an invoices export batch
    question: Has my invoices export finished, and when did it start?
  phrasing_ops: 9
  slug: maxio-api-exports-api
- baseURL: https://{site}.chargify.com
  baseurl_source: declared
  description: The Billing Portal object allows you to enable, disable, and manage customer access to the self-service Billing Portal, where customers can view invoices and manage their own payment details. For more
  name: Maxio Billing Portal API
  phrasing_intents:
  - id: enableBillingPortalForCustomer
    intent: Enable the Billing Portal for a customer
    question: How do I let a customer manage their subscription through the Billing Portal?
  - id: readBillingPortalLink
    intent: Get a customer's Billing Portal Management URL
    question: Where can a subscriber go to manage their subscription?
  - id: resendBillingPortalInvitation
    intent: Resend a customer's Billing Portal invitation
    question: Can I send a Billing Portal invitation to a customer again?
  - id: revokeBillingPortalAccess
    intent: Revoke a customer's Billing Portal invitation
    question: How do I stop a customer from accessing the Billing Portal?
  phrasing_ops: 4
  slug: maxio-billing-portal-api
- baseURL: https://{site}.chargify.com
  baseurl_source: declared
  description: The Component Feature object attaches a Feature Template to a Component as a feature catalog item with a concrete value, granting that feature to subscribers through the component. A component feature
  name: Maxio Component Features API
  phrasing_intents:
  - id: listComponentFeatures
    intent: List a component's feature catalog items
    question: Which feature catalog items are attached to a component?
  - id: createComponentFeature
    intent: Attach a feature to a component
    question: How do I give a component a feature template that applies to all its price points?
  - id: readComponentFeature
    intent: Get a component feature catalog item
    question: What value and periodicity does a feature catalog item have?
  - id: updateComponentFeature
    intent: Change a feature catalog item's value or periodicity
    question: Can I change the value of a feature catalog item on a component?
  - id: removeComponentFeature
    intent: Remove a feature catalog item from a component
    question: How do I remove a feature catalog item from a component?
  - id: restoreComponentFeature
    intent: Restore an archived feature catalog item
    question: Can I bring back a feature catalog item I removed from a component?
  phrasing_ops: 6
  slug: maxio-component-features-api
- baseURL: https://{site}.chargify.com
  baseurl_source: declared
  description: The Component Price Point object defines a specific pricing configuration for a Component, including the price point's rate structure and billing interval. A single Component can have multiple price p
  name: 'Maxio Component: Price Points API'
  phrasing_intents:
  - id: promoteComponentPricePointToDefault
    intent: Make a price point the default for a component
    question: How do I make a new price point the default for a component?
  - id: createComponentPricePoint
    intent: Create a price point for a component
    question: How do I add a new price point to a component?
  - id: listComponentPricePoints
    intent: List a component's price points
    question: What price points exist for a component?
  - id: bulkCreateComponentPricePoints
    intent: Create several price points for a component at once
    question: Can I create multiple price points for a component in one request?
  - id: cloneComponentPricePoint
    intent: Clone a component price point
    question: How do I copy an existing price point to a new one?
  - id: updateComponentPricePoint
    intent: Update a component price point
    question: How do I change the pricing tiers on an existing price point?
  - id: readComponentPricePoint
    intent: Get one component price point
    question: What are the details of a specific price point?
  - id: archiveComponentPricePoint
    intent: Archive a component price point
    question: How do I archive a price point so it can't be used for new subscriptions?
  phrasing_ops: 12
  slug: maxio-component-price-points-api
- baseURL: https://{site}.chargify.com
  baseurl_source: declared
  description: The Component object represents an add-on item, such as a metered usage charge, quantity-based feature, or on/off toggle, that can be added to a subscription alongside the subscription's base Product.
  name: Maxio Components API
  phrasing_intents:
  - id: createMeteredComponent
    intent: Create a metered usage component
    question: How do I bill for usage that resets every billing period, like daily ad clicks?
  - id: createQuantityBasedComponent
    intent: Create a recurring quantity-based component
    question: How do I bill for a recurring quantity of something, like user licenses?
  - id: createOnOffComponent
    intent: Create an on/off recurring add-on
    question: How do I charge a flat monthly fee for an add-on like tech support?
  - id: createPrepaidUsageComponent
    intent: Create a prepaid usage component
    question: How do I let customers buy units in advance to use over time?
  - id: createEventBasedComponent
    intent: Create an event-based component
    question: How do I bill for events reported against a metric?
  - id: findComponent
    intent: Look up a component by handle
    question: How do I find a component using its handle instead of its ID?
  - id: readComponent
    intent: Get a component from a product family
    question: How do I read a component's details within a product family?
  - id: updateProductFamilyComponent
    intent: Update a component in a product family
    question: How do I change a component's name or price within a product family?
  phrasing_ops: 12
  slug: maxio-components-api
- baseURL: https://{site}.chargify.com
  baseurl_source: declared
  description: 'The Coupon object defines a discount, either a percentage or a fixed amount, that can be applied to a subscription to reduce the subscription''s billing amount. Coupons can be restricted to a specific '
  name: Maxio Coupons API
  phrasing_intents:
  - id: createCoupon
    intent: Create a coupon in a product family
    question: How do I create a coupon that gives a flat discount on a product family?
  - id: listCouponsForProductFamily
    intent: List coupons for a product family
    question: Which coupons are available in a particular product family?
  - id: findCoupon
    intent: Find a coupon by its code
    question: Is a given coupon code valid across the site?
  - id: readCoupon
    intent: Get a coupon by ID
    question: What are the details of a specific coupon?
  - id: updateCoupon
    intent: Update a coupon
    question: How do I change the amount or percentage of an existing coupon?
  - id: archiveCoupon
    intent: Archive a coupon
    question: How do I stop a coupon from being used on new subscriptions?
  - id: listCoupons
    intent: List all coupons in a site
    question: What coupons exist site-wide?
  - id: readCouponUsage
    intent: Get a coupon's usage per product
    question: How many times has each product used a given coupon?
  phrasing_ops: 14
  slug: maxio-coupons-api
- baseURL: https://{site}.chargify.com
  baseurl_source: declared
  description: Custom Fields let you define Metafields for a resource type and manage the Metadata values attached to individual records, so you can capture and store additional data beyond built-in system fields. F
  name: Maxio Custom Fields API
  phrasing_intents:
  - id: createMetafields
    intent: Create metafields on a resource type
    question: How do I add new metafields to customers or subscriptions?
  - id: listMetafields
    intent: List metafields on a resource type
    question: Which metafields are defined for customers or subscriptions on my site?
  - id: updateMetafield
    intent: Update metafields on a resource type
    question: How do I rename a metafield on customers or subscriptions?
  - id: deleteMetafield
    intent: Delete a metafield from a resource type
    question: How do I remove a metafield from customers or subscriptions?
  - id: createMetadata
    intent: Create metadata on a customer or subscription
    question: How do I add metadata to a customer or subscription?
  - id: listMetadata
    intent: List metadata for a customer or subscription
    question: What metadata is stored on a specific subscription?
  - id: updateMetadata
    intent: Update metadata on a customer or subscription
    question: How do I change the metadata value on a subscription?
  - id: deleteMetadata
    intent: Delete metadata from a customer or subscription
    question: How do I remove a metafield from a subscription?
  phrasing_ops: 9
  slug: maxio-custom-fields-api
- baseURL: https://{site}.chargify.com
  baseurl_source: declared
  description: The Customer object represents the person or organization being billed and is the anchor that subscriptions, payment profiles, and invoices are all attached to. A customer record stores contact and bi
  name: Maxio Customers API
  phrasing_intents:
  - id: createCustomer
    intent: Create a customer
    question: How do I create a customer with a reference from my app?
  - id: listCustomers
    intent: List customers
    question: How do I find a customer by email or reference?
  - id: readCustomer
    intent: Get a customer by ID
    question: How do I look up a customer's details from its Advanced Billing ID?
  - id: updateCustomer
    intent: Update a customer
    question: How do I change a customer's tax or business identifier?
  - id: deleteCustomer
    intent: Delete a customer
    question: How do I delete a customer?
  - id: readCustomerByReference
    intent: Look up a customer by reference
    question: How do I find a customer using the reference ID from my app?
  - id: listCustomerSubscriptions
    intent: List a customer's subscriptions
    question: What subscriptions belong to a customer?
  phrasing_ops: 7
  slug: maxio-customers-api
- baseURL: https://{site}.chargify.com
  baseurl_source: declared
  description: Entitlements report what a subscription is allowed to do, and how much of it, based on the features granted by the subscription's products and components. When more than one product or component grant
  name: Maxio Entitlements API
  phrasing_intents:
  - id: readSubscriptionEntitlements
    intent: List a subscription's entitlements
    question: Which features is a subscription entitled to?
  phrasing_ops: 1
  slug: maxio-entitlements-api
- baseURL: https://{site}.chargify.com
  baseurl_source: declared
  description: The Event object records a discrete occurrence within your account, such as a payment, renewal, or subscription state change. The key identifies which type of event occurred, and event_specific_data c
  name: Maxio Events API
  phrasing_intents:
  - id: listEvents
    intent: List site-wide events
    question: What happened on my site recently, like failed payments or signups?
  - id: listSubscriptionEvents
    intent: List events for one subscription
    question: What events happened on a specific subscription?
  - id: readEventsCount
    intent: Count site-wide events
    question: How many events has my site generated?
  phrasing_ops: 3
  slug: maxio-events-api
- baseURL: https://{site}.chargify.com
  baseurl_source: declared
  description: The Segment object defines a distinct pricing variation within an event-based billing metric, based on one or more property values, such as a specific country or usage category. Each segment carries i
  name: 'Maxio Events-Based Billing: Segments API'
  phrasing_intents:
  - id: createSegment
    intent: Create a segment on a price point
    question: How do I add a new segment to a segmented price point?
  - id: listSegmentsForPricePoint
    intent: List segments of a price point
    question: Which segments are defined for a segmented price point?
  - id: updateSegment
    intent: Update a segment on a price point
    question: Can I change the price of an existing segment?
  - id: deleteSegment
    intent: Delete a segment from a price point
    question: How do I remove a segment from a price point?
  - id: bulkCreateSegments
    intent: Create many segments at once
    question: Can I create multiple segments in a single request?
  - id: bulkUpdateSegments
    intent: Update many segments at once
    question: Can I update several segments in one request?
  phrasing_ops: 6
  slug: maxio-events-based-billing-segments-api
- baseURL: https://{site}.chargify.com
  baseurl_source: declared
  description: The Feature Template object defines a feature once at the site level, such as Single Sign-On, a monthly API call limit, or a support tier. A feature template is not billable on its own. Attach the tem
  name: Maxio Feature Templates API
  phrasing_intents:
  - id: listFeatureTemplates
    intent: List feature templates
    question: Which feature templates are defined on my site?
  - id: createFeatureTemplate
    intent: Define a new feature template
    question: How do I define a new feature template for my site?
  - id: readFeatureTemplate
    intent: Get a feature template
    question: How do I look up one feature template by id?
  - id: updateFeatureTemplate
    intent: Update a feature template
    question: Can I change the default periodicity of an existing feature template?
  - id: archiveFeatureTemplate
    intent: Archive a feature template
    question: How do I archive a feature template I no longer use?
  - id: restoreFeatureTemplate
    intent: Restore an archived feature template
    question: How do I bring back an archived feature template?
  phrasing_ops: 6
  slug: maxio-feature-templates-api
- baseURL: https://{site}.chargify.com
  baseurl_source: declared
  description: The Insights endpoints provide aggregate site-level statistics, such as customer and subscription counts, giving a high-level snapshot of account activity.
  name: Maxio Insights API
  phrasing_intents:
  - id: readSiteStats
    intent: Get basic site-level stats
    question: What are my site's basic usage stats?
  - id: readMrr
    intent: Get current MRR with plan and usage breakouts
    question: What is my site's current MRR, broken down by plan and usage?
  - id: listMrrMovements
    intent: List MRR movements
    question: Which subscription events changed my MRR?
  - id: listMrrPerSubscription
    intent: List MRR per subscription
    question: How much MRR does each subscription contribute?
  phrasing_ops: 4
  slug: maxio-insights-api
- baseURL: https://{site}.chargify.com
  baseurl_source: declared
  description: The Invoice object is the billing document generated for a subscription, itemizing charges, taxes, and payments, and tracking amounts owed. The role indicates what triggered the invoice (signup, renew
  name: Maxio Invoices API
  phrasing_intents:
  - id: refundInvoice
    intent: Refund an invoice
    question: How do I refund a customer's invoice?
  - id: listInvoices
    intent: List invoices
    question: Which invoices have been issued to a customer?
  - id: readInvoice
    intent: Get an invoice
    question: What are the line items and totals on an invoice?
  - id: listInvoiceEvents
    intent: List invoice events
    question: What happened to an invoice over time?
  - id: recordPaymentForInvoice
    intent: Record a payment against an invoice
    question: How do I apply a payment to a specific invoice?
  - id: recordPaymentForMultipleInvoices
    intent: Record a payment across several invoices
    question: How do I apply one payment to several invoices?
  - id: listCreditNotes
    intent: List credit notes for a customer
    question: How do I see the credit notes issued to a customer?
  - id: readCreditNote
    intent: Get a credit note
    question: What line items and totals are on a credit note?
  phrasing_ops: 19
  slug: maxio-invoices-api
- baseURL: https://{site}.chargify.com
  baseurl_source: declared
  description: 'The Offer object packages a combination of products, components, and coupons into a single option that customers can subscribe to, just like a product. Once an offer is defined, the offer can be used '
  name: Maxio Offers API
  phrasing_intents:
  - id: createOffer
    intent: Create an offer
    question: How do I package products and coupons into an offer?
  - id: listOffers
    intent: List offers on a site
    question: What offers are available to package products and coupons into?
  - id: readOffer
    intent: Get an offer
    question: What products and coupons make up a particular offer?
  - id: archiveOffer
    intent: Archive an offer
    question: How do I archive an offer I no longer sell?
  - id: unarchiveOffer
    intent: Unarchive an offer
    question: How do I bring back an archived offer?
  phrasing_ops: 5
  slug: maxio-offers-api
- baseURL: https://{site}.chargify.com
  baseurl_source: declared
  description: The Payment Profile object represents a stored payment method on a customer's account. For more information, see [Managing Payment Methods](https://docs.maxio.com/getting-started/maxio-platform-basics
  name: Maxio Payment Profiles API
  phrasing_intents:
  - id: createPaymentProfile
    intent: Create a payment profile for a customer
    question: How do I add a card or bank account to a customer's profile?
  - id: listPaymentProfiles
    intent: List a customer's payment profiles
    question: Which payment profiles does a customer have on file?
  - id: readPaymentProfile
    intent: Get a payment profile
    question: What details are stored on a customer's payment profile?
  - id: updatePaymentProfile
    intent: Update a payment profile's details
    question: Can I change the billing address on a payment profile?
  - id: deleteUnusedPaymentProfile
    intent: Delete an unused payment profile
    question: How do I remove a payment profile that no subscription uses?
  - id: deleteSubscriptionsPaymentProfile
    intent: Remove a payment profile from a subscription
    question: How do I take a card off a subscription?
  - id: verifyBankAccount
    intent: Verify a bank account by deposit amounts
    question: How do I verify a bank account a customer submitted?
  - id: deleteSubscriptionGroupPaymentProfile
    intent: Remove a payment profile from a subscription group
    question: How do I remove a card from a subscription group by its Chargify id?
  phrasing_ops: 12
  slug: maxio-payment-profiles-api
- baseURL: https://{site}.chargify.com
  baseurl_source: declared
  description: The Product Family object groups related Products, components, and coupons together for organizational purposes, such as products belonging to a single line of business, each sharing a family-level ha
  name: Maxio Product Families API
  phrasing_intents:
  - id: listProductsForProductFamily
    intent: List the products in a product family
    question: Which products belong to a particular product family?
  - id: createProductFamily
    intent: Create a product family
    question: How do I group products into a family?
  - id: listProductFamilies
    intent: List product families
    question: What product families exist on my site?
  - id: readProductFamily
    intent: Get a product family
    question: What are the details of one product family?
  phrasing_ops: 4
  slug: maxio-product-families-api
- baseURL: https://{site}.chargify.com
  baseurl_source: declared
  description: The Product Feature object attaches a Feature Template to a Product as a feature catalog item with a concrete value, granting that feature to subscribers through the product. A product feature applies
  name: Maxio Product Features API
  phrasing_intents:
  - id: listProductFeatures
    intent: List a product's feature catalog items
    question: Which feature catalog items are attached to a product?
  - id: createProductFeature
    intent: Attach a feature template to a product
    question: How do I add a feature template to a product?
  - id: readProductFeature
    intent: Get a product feature catalog item
    question: What value and periodicity does a feature catalog item have?
  - id: updateProductFeature
    intent: Change a product feature's value or periodicity
    question: How do I change the value of a feature catalog item on a product?
  - id: removeProductFeature
    intent: Remove a feature catalog item from a product
    question: How do I remove a feature catalog item from a product?
  - id: restoreProductFeature
    intent: Restore an archived product feature
    question: How do I bring back a feature catalog item I removed from a product?
  phrasing_ops: 6
  slug: maxio-product-features-api
- baseURL: https://{site}.chargify.com
  baseurl_source: declared
  description: 'The Product Price Point object defines a specific pricing configuration for a Product, including price, billing interval, and trial terms. A single Product can have multiple price points, letting you '
  name: 'Maxio Product: Price Points API'
  phrasing_intents:
  - id: createProductPricePoint
    intent: Create a price point on a product
    question: How do I add a new price point to a product?
  - id: listProductPricePoints
    intent: List a product's price points
    question: What price points are set up for one product?
  - id: updateProductPricePoint
    intent: Update a product price point
    question: How do I change the price or name of an existing product price point?
  - id: readProductPricePoint
    intent: Get one product price point
    question: What are the details of a single price point on a product?
  - id: archiveProductPricePoint
    intent: Archive a product price point
    question: How do I archive a price point so it stops showing on the product?
  - id: unarchiveProductPricePoint
    intent: Unarchive an archived price point
    question: How do I bring back a price point I archived?
  - id: promoteProductPricePointToDefault
    intent: Make a price point the default
    question: How do I make one price point the default price for a product?
  - id: bulkCreateProductPricePoints
    intent: Create many price points at once
    question: Can I create several price points on a product in one request?
  phrasing_ops: 11
  slug: maxio-product-price-points-api
- baseURL: https://{site}.chargify.com
  baseurl_source: declared
  description: The Product object defines what you sell, including default pricing, billing interval, and trial configuration. With the new catalog experience, the UI labels products as Plans, while the API keeps th
  name: Maxio Products API
  phrasing_intents:
  - id: createProduct
    intent: Create a product in a product family
    question: How do I add a new product to a product family?
  - id: readProduct
    intent: Get a product's details
    question: What are the current details of a product?
  - id: updateProduct
    intent: Update an existing product
    question: How do I change an existing product's details?
  - id: archiveProduct
    intent: Archive a product
    question: How do I stop new signups for a product without affecting current subscribers?
  - id: readProductByHandle
    intent: Get a product by its API handle
    question: How do I look up a product using its handle?
  - id: listProducts
    intent: List products on the site
    question: Which products exist on my site?
  phrasing_ops: 6
  slug: maxio-products-api
- baseURL: https://{site}.chargify.com
  baseurl_source: declared
  description: The Proforma Invoice object is a preview of an upcoming invoice, showing the charges a customer will be billed before the actual invoice is issued. A proforma invoice is not a finalized billing docume
  name: Maxio Proforma Invoices API
  phrasing_intents:
  - id: createConsolidatedProformaInvoice
    intent: Create a consolidated proforma invoice for a group
    question: How do I generate a consolidated proforma invoice for a subscription group?
  - id: listSubscriptionGroupProformaInvoices
    intent: List a subscription group's proforma invoices
    question: Can I see the proforma invoices for a subscription group?
  - id: readProformaInvoice
    intent: Get a proforma invoice
    question: What line items and totals are on a proforma invoice?
  - id: createProformaInvoice
    intent: Create a proforma invoice for a subscription
    question: How do I generate a proforma invoice for a subscription?
  - id: listProformaInvoices
    intent: List a subscription's proforma invoices
    question: Which proforma invoices exist for a subscription?
  - id: deliverProformaInvoice
    intent: Email a proforma invoice
    question: Can I email a proforma invoice to the customer?
  - id: voidProformaInvoice
    intent: Void a draft proforma invoice
    question: How do I void a draft proforma invoice?
  - id: previewProformaInvoice
    intent: Preview a subscription's proforma invoice
    question: What will a proforma invoice for a subscription contain before I generate it?
  phrasing_ops: 10
  slug: maxio-proforma-invoices-api
- baseURL: https://{site}.chargify.com
  baseurl_source: declared
  description: The Reason Code object defines a churn reason that can be presented to customers when they cancel a subscription, such as "too expensive" or "switching providers." Reason codes give merchants visibili
  name: Maxio Reason Codes API
  phrasing_intents:
  - id: createReasonCode
    intent: Create a churn reason code
    question: How do I add a reason code for customers cancelling subscriptions?
  - id: listReasonCodes
    intent: List churn reason codes
    question: What cancellation reasons are set up for my site?
  - id: readReasonCode
    intent: Get a churn reason code
    question: What are the details of one reason code?
  - id: updateReasonCode
    intent: Update a churn reason code
    question: How do I change an existing reason code?
  - id: deleteReasonCode
    intent: Delete a churn reason code
    question: How do I remove a reason code?
  phrasing_ops: 5
  slug: maxio-reason-codes-api
- baseURL: https://{site}.chargify.com
  baseurl_source: declared
  description: The Referral Code object represents a code attached to a subscription, used to track and validate referrals as part of a referral program. For more information, see [Understand Referrals](https://docs
  name: Maxio Referral Codes API
  phrasing_intents:
  - id: validateReferralCode
    intent: Check whether a referral code is valid
    question: Is this referral code still valid on my site?
  phrasing_ops: 1
  slug: maxio-referral-codes-api
- baseURL: https://{site}.chargify.com
  baseurl_source: declared
  description: Sales Commissions allow sellers with financial access to retrieve commission data for a site with Advanced Analytics enabled. These endpoints use a different, user-level authentication method than the
  name: Maxio Sales Commissions API
  phrasing_intents:
  - id: listSalesCommissionSettings
    intent: List a seller's sales commission settings
    question: What commission settings are configured for each sales rep on a seller account?
  - id: listSalesReps
    intent: List a seller's sales reps
    question: Which sales reps are set up for a seller account?
  - id: readSalesRep
    intent: Get a sales rep and their subscriptions
    question: What commission settings and subscriptions does a specific sales rep have?
  phrasing_ops: 3
  slug: maxio-sales-commissions-api
- baseURL: https://{site}.chargify.com
  baseurl_source: declared
  description: 'The Site object represents a single billing account and holds site-wide configuration, such as default currency, tax settings, net terms, and which billing features are enabled. For more information, '
  name: Maxio Sites API
  phrasing_intents:
  - id: readSite
    intent: Get a site's data
    question: What does my site's data look like?
  - id: clearSite
    intent: Clear all data from a test site
    question: How do I wipe a test site clean?
  - id: listChargifyJsPublicKeys
    intent: List public keys for Maxio.js
    question: What public keys does Maxio.js use?
  phrasing_ops: 3
  slug: maxio-sites-api
- baseURL: https://{site}.chargify.com
  baseurl_source: declared
  description: Use the Subscription Components object to allocate, adjust, and report usage for the components attached to a subscription, including quantity-based, metered, and event-based components. For more info
  name: Maxio Subscription Components API
  phrasing_intents:
  - id: readSubscriptionComponent
    intent: Get one component on a subscription
    question: What are the details of a single component on a subscription?
  - id: listSubscriptionComponents
    intent: List a subscription's components
    question: Which components are applied to a subscription?
  - id: bulkUpdateSubscriptionComponentsPricePoints
    intent: Change price points on several subscription components
    question: How do I change the price point on several components of one subscription at once?
  - id: bulkResetSubscriptionComponentsPricePoints
    intent: Reset all subscription components to default price points
    question: How do I reset every component on a subscription to its default price point?
  - id: allocateComponent
    intent: Allocate a quantity to a component
    question: How do I set a quantity for a component on a subscription?
  - id: listAllocations
    intent: List a component's allocations
    question: What allocations have been made for a component on a subscription?
  - id: allocateComponents
    intent: Allocate several components on a subscription at once
    question: How do I set new quantities for multiple components on a subscription in one call?
  - id: previewAllocations
    intent: Preview component allocations mid-billing period
    question: What would a component allocation change cost if applied mid-billing period?
  phrasing_ops: 17
  slug: maxio-subscription-components-api
- baseURL: https://{site}.chargify.com
  baseurl_source: declared
  description: The Subscription Group Invoice Account object lets you manage prepayments and service credits for the shared invoice account of a Subscription Group, applying at the group level rather than to an indi
  name: Maxio Subscription Group Invoice Account API
  phrasing_intents:
  - id: createSubscriptionGroupPrepayment
    intent: Add a prepayment to a subscription group
    question: How do I add a prepayment to a subscription group?
  - id: listPrepaymentsForSubscriptionGroup
    intent: List a subscription group's prepayments
    question: What prepayments have been made against a subscription group?
  - id: issueSubscriptionGroupServiceCredit
    intent: Issue service credit to a subscription group
    question: How do I give a subscription group a service credit?
  - id: deductSubscriptionGroupServiceCredit
    intent: Deduct service credit from a subscription group
    question: How do I take service credit away from a subscription group?
  phrasing_ops: 4
  slug: maxio-subscription-group-invoice-account-api
- baseURL: https://{site}.chargify.com
  baseurl_source: declared
  description: Use the Subscription Group Status object to manage the lifecycle of a Subscription Group as a whole, such as canceling every subscription within the group together.
  name: Maxio Subscription Group Status API
  phrasing_intents:
  - id: cancelSubscriptionsInGroup
    intent: Cancel all subscriptions in a group immediately
    question: How do I cancel every subscription in a group right now?
  - id: initiateDelayedCancellationForGroup
    intent: Schedule a group's subscriptions to cancel at period end
    question: How do I stop a subscription group at the end of the current billing period?
  - id: cancelDelayedCancellationForGroup
    intent: Cancel a group's scheduled end-of-period cancellation
    question: How do I stop a subscription group from being canceled at period end?
  - id: reactivateSubscriptionGroup
    intent: Reactivate or resume a cancelled subscription group
    question: How do I bring a cancelled subscription group back?
  phrasing_ops: 4
  slug: maxio-subscription-group-status-api
- baseURL: https://{site}.chargify.com
  baseurl_source: declared
  description: The Subscription Group object links multiple subscriptions for a single customer under one shared payment profile and collection method, so you can consolidate billing instead of managing payment deta
  name: Maxio Subscription Groups API
  phrasing_intents:
  - id: signupWithSubscriptionGroup
    intent: Create a subscription group from a signup
    question: How do I create several subscriptions under one customer and group them together?
  - id: createSubscriptionGroup
    intent: Create a subscription group with members
    question: How do I create a subscription group with specific members?
  - id: listSubscriptionGroups
    intent: List subscription groups
    question: Which subscription groups exist on my site?
  - id: readSubscriptionGroup
    intent: Get a subscription group's details
    question: What are the details of a subscription group?
  - id: updateSubscriptionGroupMembers
    intent: Replace the members of a subscription group
    question: How do I change which subscriptions belong to a group?
  - id: deleteSubscriptionGroup
    intent: Delete a subscription group
    question: Can I delete a subscription group?
  - id: findSubscriptionGroup
    intent: Find the group a subscription belongs to
    question: Which subscription group is a given subscription in?
  - id: addSubscriptionToGroup
    intent: Add a subscription to a subscription group
    question: How do I add an existing subscription to a subscription group?
  phrasing_ops: 9
  slug: maxio-subscription-groups-api
- baseURL: https://{site}.chargify.com
  baseurl_source: declared
  description: The Subscription Invoice Account object lets you manage a subscription's account balance, including prepayments, service credits, and refunds. For more information, see [Recording Prepayments](https:/
  name: Maxio Subscription Invoice Account API
  phrasing_intents:
  - id: readAccountBalances
    intent: Get a subscription's account balances
    question: How much is left in a subscription's prepaid account?
  - id: createPrepayment
    intent: Add a prepayment to a subscription
    question: How do I top up a prepaid subscription with a credit card?
  - id: listPrepayments
    intent: List a subscription's prepayments
    question: Which prepayments have been made against a subscription?
  - id: issueServiceCredit
    intent: Issue a service credit to a subscription
    question: How do I give a customer a service credit?
  - id: deductServiceCredit
    intent: Deduct a service credit from a subscription
    question: How do I spend a service credit on a subscription?
  - id: listServiceCredits
    intent: List a subscription's service credits
    question: What service credits have been issued to a subscription?
  - id: refundPrepayment
    intent: Refund a prepayment on a subscription
    question: How do I refund a prepayment made to a subscription?
  phrasing_ops: 7
  slug: maxio-subscription-invoice-account-api
- baseURL: https://{site}.chargify.com
  baseurl_source: declared
  description: The Subscription Note object stores an internal note attached to a subscription, used to record context, decisions, or history for your team. Notes are never exposed to the customer; they exist purely
  name: Maxio Subscription Notes API
  phrasing_intents:
  - id: createSubscriptionNote
    intent: Add a note to a subscription
    question: How do I record a note on a subscription?
  - id: listSubscriptionNotes
    intent: List notes on a subscription
    question: What notes have been written on a subscription?
  - id: readSubscriptionNote
    intent: Get a subscription note
    question: What does a specific note on a subscription say?
  - id: updateSubscriptionNote
    intent: Edit a subscription note
    question: How do I edit an existing note on a subscription?
  - id: deleteSubscriptionNote
    intent: Delete a subscription note
    question: How do I remove a note from a subscription?
  phrasing_ops: 5
  slug: maxio-subscription-notes-api
- baseURL: https://{site}.chargify.com
  baseurl_source: declared
  description: Use the Subscription Products object to migrate a subscription from one product or price point to another, including previewing the effects of a migration before committing to it. For more information
  name: Maxio Subscription Products API
  phrasing_intents:
  - id: migrateSubscriptionProduct
    intent: Move a subscription to a different product
    question: How do I move a customer's subscription to a different product?
  - id: previewSubscriptionProductMigration
    intent: Preview charges from a product migration
    question: What charges would a subscription migration result in?
  phrasing_ops: 2
  slug: maxio-subscription-products-api
- baseURL: https://{site}.chargify.com
  baseurl_source: declared
  description: The Subscription Renewals object lets you schedule, preview, and manage a subscription's upcoming renewal, including locking in specific pricing or canceling a scheduled renewal before it takes effect
  name: Maxio Subscription Renewals API
  phrasing_intents:
  - id: createScheduledRenewalConfiguration
    intent: Schedule a renewal for a subscription
    question: How do I schedule a renewal for a subscription based on its current product setup?
  - id: listScheduledRenewalConfigurations
    intent: List scheduled renewal configurations
    question: Which scheduled renewals are set up for a subscription?
  - id: readScheduledRenewalConfiguration
    intent: Get a scheduled renewal's settings
    question: What are the configuration settings of a scheduled renewal?
  - id: updateScheduledRenewalConfiguration
    intent: Update a scheduled renewal
    question: Can I change the settings of a scheduled renewal?
  - id: scheduleScheduledRenewalLockIn
    intent: Schedule a future lock-in date for a renewal
    question: Can I lock in a scheduled renewal for a future date?
  - id: lockInScheduledRenewalImmediately
    intent: Lock in a scheduled renewal now
    question: Can I lock in a scheduled renewal right away?
  - id: unpublishScheduledRenewalConfiguration
    intent: Restore a scheduled renewal to editable
    question: Can I edit a scheduled renewal after it has been published?
  - id: cancelScheduledRenewalConfiguration
    intent: Cancel a scheduled renewal
    question: Can I cancel a scheduled renewal before it happens?
  phrasing_ops: 11
  slug: maxio-subscription-renewals-api
- baseURL: https://{site}.chargify.com
  baseurl_source: declared
  description: Subscription Status allows you to manage a subscription's lifecycle, including retrying a failed payment, canceling, pausing, resuming, and reactivating a subscription. For more information, see [Unde
  name: Maxio Subscription Status API
  phrasing_intents:
  - id: cancelSubscription
    intent: Cancel a subscription immediately
    question: How do I cancel a subscription right away instead of waiting for the next billing period?
  - id: retrySubscription
    intent: Retry a past-due subscription payment
    question: How do I collect a past-due balance on a subscription before the next scheduled attempt?
  - id: resumeSubscription
    intent: Resume a paused subscription
    question: How do I bring a paused subscription back to active status?
  - id: pauseSubscription
    intent: Place a subscription on hold
    question: How do I stop a subscription from renewing without canceling it?
  - id: updateAutomaticSubscriptionResumption
    intent: Set a paused subscription's auto-resume date
    question: How do I make a paused subscription resume automatically on a specific date?
  - id: reactivateSubscription
    intent: Reactivate a canceled subscription
    question: How do I bring a canceled subscription back to active status?
  - id: initiateDelayedCancellation
    intent: Cancel a subscription at the end of the current period
    question: How do I cancel a subscription at the end of the current billing period?
  - id: cancelDelayedCancellation
    intent: Cancel a delayed subscription cancellation
    question: How do I stop a subscription from being canceled at the end of the current period?
  phrasing_ops: 10
  slug: maxio-subscription-status-api
- baseURL: https://{site}.chargify.com
  baseurl_source: declared
  description: Subscriptions connect a customer to a product and drive all recurring billing for that relationship, including invoice generation, billing start dates, and pricing structure across plan-based and plan
  name: Maxio Subscriptions API
  phrasing_intents:
  - id: createSubscription
    intent: Subscribe a customer to a product
    question: How do I sign a customer up for a product price point?
  - id: listSubscriptions
    intent: List subscriptions
    question: Which subscriptions are on a particular product or price point?
  - id: updateSubscription
    intent: Change a subscription's payment method
    question: How do I change the card a subscriber pays with?
  - id: readSubscription
    intent: Get a subscription's details
    question: What is the current state and next billing date of a subscription?
  - id: overrideSubscription
    intent: Override subscription fields
    question: How do I set a subscription's activation date to match my own historical data?
  - id: findSubscription
    intent: Look up a subscription by reference
    question: How do I find a subscription using its reference?
  - id: purgeSubscription
    intent: Purge a test-mode subscription
    question: How do I delete a subscription in test mode?
  - id: updatePrepaidSubscriptionConfiguration
    intent: Update a prepaid subscription's configuration
    question: How do I change the prepaid configuration of a subscription?
  phrasing_ops: 12
  slug: maxio-subscriptions-api
- baseURL: https://{site}.chargify.com
  baseurl_source: declared
  description: Wallet Adjustments post a signed correction against a specific grant, or against an overdraft, on a wallet's ledger. Adjustments are intended for support and operations corrections, and each adjustmen
  name: Maxio Wallet Adjustments API
  phrasing_intents:
  - id: createWalletAdjustment
    intent: Add or remove units from a grant
    question: How do I increase the units on a grant?
  phrasing_ops: 1
  slug: maxio-wallet-adjustments-api
- baseURL: https://{site}.chargify.com
  baseurl_source: declared
  description: The Wallet Product object is a billing product created specifically to denominate wallets and to price wallet purchases. A Wallet Product does not belong to a product family, and the Wallet Product be
  name: Maxio Wallet Products API
  phrasing_intents:
  - id: listWalletProducts
    intent: List wallet products
    question: Which wallet products are available for billing wallets?
  - id: createWalletProduct
    intent: Create a wallet product
    question: How do I create a wallet product for billing wallets?
  - id: readWalletProduct
    intent: Get a wallet product
    question: What are the details of a particular wallet product?
  - id: updateWalletProduct
    intent: Update a wallet product's catalog fields
    question: How do I change the name or description of a wallet product?
  - id: readWalletProductUsage
    intent: See what uses a wallet product
    question: Which wallet templates and active wallets draw on a given wallet product?
  - id: archiveWalletProduct
    intent: Archive a wallet product
    question: How do I archive a wallet product that's no longer used?
  - id: unarchiveWalletProduct
    intent: Restore an archived wallet product
    question: Can I bring back a wallet product I archived by mistake?
  phrasing_ops: 7
  slug: maxio-wallet-products-api
- baseURL: https://{site}.chargify.com
  baseurl_source: declared
  description: Wallet Purchases let a subscription buy additional prepaid units for a wallet, charged according to the subscription's collection method. A purchase can be previewed to quote the price before anything
  name: Maxio Wallet Purchases API
  phrasing_intents:
  - id: createWalletPurchase
    intent: Buy prepaid units for a wallet
    question: How do I buy prepaid units for a wallet with a subscription?
  - id: previewWalletPurchase
    intent: Preview a wallet purchase price
    question: What would a wallet purchase cost before I buy it?
  phrasing_ops: 2
  slug: maxio-wallet-purchases-api
- baseURL: https://{site}.chargify.com
  baseurl_source: declared
  description: Use Wallet Transactions to fund a wallet with a one-time grant, consume units with a direct debit, and read the wallet's append-only ledger. For more information, see [Understand Wallets](https://docs
  name: Maxio Wallet Transactions API
  phrasing_intents:
  - id: listWalletTransactions
    intent: List a wallet's transaction ledger
    question: What transactions have happened on a wallet?
  - id: createWalletTransaction
    intent: Grant or debit units in a wallet
    question: How do I top up a customer's wallet with units?
  phrasing_ops: 2
  slug: maxio-wallet-transactions-api
- baseURL: https://{site}.chargify.com
  baseurl_source: declared
  description: The Wallet object is a balance, owned by a subscription and denominated in the unit of a Wallet Product, that you can create, fund, drain, and read through the API. Wallets suit prepaid allowances, cr
  name: Maxio Wallets API
  phrasing_intents:
  - id: listWallets
    intent: List wallets on the site
    question: Which wallets exist on my site?
  - id: createWallet
    intent: Create a wallet for a subscription
    question: How do I create a wallet for a subscription?
  - id: readWallet
    intent: Read a wallet's balance and grants
    question: What is the current balance of a wallet?
  - id: archiveWallet
    intent: Archive a wallet
    question: How do I stop a wallet from being spent?
  - id: updateWallet
    intent: Rename a wallet
    question: Can I rename a wallet?
  phrasing_ops: 5
  slug: maxio-wallets-api
- baseURL: https://{site}.chargify.com
  baseurl_source: declared
  description: The Webhook object represents a single notification sent to your configured endpoint when an event occurs. A webhook tracks delivery status, including when it was last sent, whether the merchant endpo
  name: Maxio Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhooks
    question: Which webhooks are configured for my site?
  - id: enableWebhooks
    intent: Enable webhooks
    question: How do I turn on webhooks for my site?
  - id: replayWebhooks
    intent: Replay webhooks
    question: How do I resend webhooks that failed?
  - id: createEndpoint
    intent: Create a webhook endpoint
    question: How do I add a new URL to receive webhooks?
  - id: listEndpoints
    intent: List webhook endpoints
    question: What webhook endpoints are configured for my site?
  - id: updateEndpoint
    intent: Update a webhook endpoint
    question: How do I change the URL of an existing webhook endpoint?
  phrasing_ops: 6
  slug: maxio-webhooks-api
artifact_total: 61
common:
- group: other
  href: https://artifacts.apis.io/maxio/capabilities/maxio-capability-edges.yml
  title: Maxio Business Capability Map
  type: CapabilityMap
  url: capabilities/maxio-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/maxio/agentic-access/maxio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/maxio-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/maxio/rate-limits/maxio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/maxio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/maxio/plans/maxio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/maxio-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/maxio/rules/maxio-rules.yml
  title: ''
  type: Spectral
  url: rules/maxio-rules.yml
- group: design
  href: https://artifacts.apis.io/maxio/json-ld/maxio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/maxio-context.jsonld
- group: design
  href: https://artifacts.apis.io/maxio/vocabulary/maxio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/maxio-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/maxio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/maxio/data-model/maxio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/maxio-data-model.yml
- group: design
  href: https://artifacts.apis.io/maxio/components/maxio-components.yml
  title: ''
  type: Components
  url: components/maxio-components.yml
- group: operate
  href: https://artifacts.apis.io/maxio/changelog/maxio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/maxio-changelog.yml
- group: design
  href: https://artifacts.apis.io/maxio/conventions/maxio-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/maxio-conventions.yml
- group: design
  href: https://artifacts.apis.io/maxio/conventions/maxio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/maxio-conventions.yml
- group: start
  href: https://artifacts.apis.io/maxio/sandbox/maxio-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/maxio-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.maxio.com/security
- group: operate
  href: https://artifacts.apis.io/maxio/lifecycle/maxio-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/maxio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/maxio/lifecycle/maxio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/maxio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/maxio/errors/maxio-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/maxio-error-codes.yml
- group: design
  href: https://artifacts.apis.io/maxio/errors/maxio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/maxio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/maxio/conformance/maxio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/maxio-conformance.yml
- group: other
  href: https://artifacts.apis.io/maxio/overlays/maxio-advanced-billing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/maxio-advanced-billing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/maxio/llms/maxio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maxio-llms.txt
- group: agent
  href: https://artifacts.apis.io/maxio/mcp/maxio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/maxio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/maxio/well-known/maxio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/maxio-well-known.yml
- group: other
  href: https://artifacts.apis.io/maxio/hosts/maxio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/maxio-hosts.yml
- group: build
  href: https://artifacts.apis.io/maxio/integrations/maxio-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/maxio-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/maxio/vendors/maxio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/maxio-vendors.yml
- group: build
  href: https://artifacts.apis.io/maxio/packages/maxio-packages.yml
  title: ''
  type: SDKs
  url: packages/maxio-packages.yml
- group: build
  href: https://artifacts.apis.io/maxio/packages/maxio-packages.yml
  title: ''
  type: Packages
  url: packages/maxio-packages.yml
- group: docs
  title: ''
  type: APIReference
  url: https://developers.maxio.com
- group: auth
  href: https://artifacts.apis.io/maxio/authentication/maxio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/maxio-authentication.yml
- group: start
  title: ''
  type: Sandbox
  url: https://www.maxio.com/sandbox
- group: auth
  title: ''
  type: Security
  url: https://www.maxio.com/security
- group: operate
  title: ''
  type: StatusPage
  url: https://maxio.statuspage.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.maxio.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/maxio/security/maxio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/maxio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/maxio/security/maxio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maxio-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wearemaxio
- group: company
  title: ''
  type: Website
  url: https://www.maxio.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.maxio.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://docs.maxio.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/maxio-com
- group: start
  title: ''
  type: Login
  url: https://www.maxio.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.maxio.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.maxio.com/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.maxio.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.maxio.com/terms-and-conditions
- group: company
  title: ''
  type: Newsroom
  url: https://www.maxio.com/news
- group: commercial
  title: ''
  type: Pricing
  url: https://www.maxio.com/pricing
- group: agent
  title: ''
  type: LlmsText
  url: https://maxio.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.maxio.com/blog
- group: other
  href: https://artifacts.apis.io/maxio/privacy/maxio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/maxio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/maxio/compliance/maxio-compliance.yml
  title: ''
  type: Attestations
  url: compliance/maxio-compliance.yml
created: '2026-05-11'
description: Maxio is a SaaS billing and financial operations platform formed from the merger of Chargify and SaaSOptics, providing subscription management, recurring billing, revenue recognition, and SaaS metrics for B2B software companies; the company operates as Maxio LLC. Maxio Advanced Billing (formerly Chargify) exposes a REST API for managing customers, subscriptions, products, components, invoices, and events. Authentication uses HTTP Basic auth with a per-site API key as the username.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/maxio.png
json_schemas:
- name: Component
  property_count: 37
  slug: maxio-component
- name: CreditNote
  property_count: 27
  slug: maxio-credit-note
- name: FullSubscriptionGroupResponse
  property_count: 12
  slug: maxio-full-subscription-group-response
- name: Invoice
  property_count: 57
  slug: maxio-invoice
- name: SubscriptionGroupSignupResponse
  property_count: 11
  slug: maxio-subscription-group-signup-response
- name: Subscription
  property_count: 62
  slug: maxio-subscription
jsonld:
- class_count: 120
  name: Maxio Context
  property_count: 264
  slug: maxio-context
layout: provider
mcp_servers:
- description: Maxio's official hosted MCP connector. It connects AI clients such as Claude and ChatGPT to Maxio Advanced Billing and Maxio Core data. Maxio Support enables a feature flag, an admin then configures i
  name: Maxio MCP Server
  slug: maxio-mcp-server
modified: '2026-11-10'
name: Maxio
nav: Providers
network: true
overview: 'Maxio publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 42 APIs, including Advance Invoice API, API Exports API, Billing Portal API, and 39 more. Tagged areas include Billing, Subscription, Recurring Billing, Revenue Recognition, and SaaS Metrics.


  The Maxio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Maxio''s developer surface includes changelog, sandbox, API reference, authentication, documentation, getting-started guide, support, and 46 more developer resources.'
plans:
- name: Maxio Plans Pricing
  plan_count: 2
  slug: maxio-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 2
  name: Maxio Rate Limits
  slug: maxio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Maxio API Rules
  rule_count: 63
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 12
  slug: maxio-rules
score:
  band: exemplar
  composite: 69.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 19.5
      score: 27.5
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 66.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.31
  coverage:
    artifact_dirs: 37
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 87.1
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 69.0
  previous_composite: 69.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 42
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/maxio/maxio-2026-06-20T185049.png
security:
- kind: authentication
  name: Maxio Authentication
  slug: maxio-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Maxio Domain Security
  slug: maxio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Maxio Trust Center
  slug: maxio-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
skill_count: 4
skills:
- name: maxio-build-product-catalog
  slug: maxio-build-product-catalog
  url: https://artifacts.apis.io/maxio/skills/maxio-build-product-catalog.md
- name: maxio-change-component-quantity
  slug: maxio-change-component-quantity
  url: https://artifacts.apis.io/maxio/skills/maxio-change-component-quantity.md
- name: maxio-onboard-customer-subscription
  slug: maxio-onboard-customer-subscription
  url: https://artifacts.apis.io/maxio/skills/maxio-onboard-customer-subscription.md
- name: maxio-review-invoices
  slug: maxio-review-invoices
  url: https://artifacts.apis.io/maxio/skills/maxio-review-invoices.md
slug: maxio
tags:
- Billing
- Subscription
- Recurring Billing
- Revenue Recognition
- SaaS Metrics
- Payments
website: https://www.maxio.com
---
