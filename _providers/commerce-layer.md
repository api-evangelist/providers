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
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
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
  score: 36.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 354
  human_in_the_loop: 3
  name: Commerce Layer Agentic Access
  operation_count: 1363
  slug: commerce-layer-agentic-access
  summary_line: 1363 operations · 354 acting · 3 human-in-the-loop
api_count: 3
apis:
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Addresses API
  phrasing_intents:
  - id: GET/addresses
    intent: List all addresses
    question: What addresses are stored for my account?
  - id: POST/addresses
    intent: Create an address
    question: How do I add a new billing or shipping address?
  - id: GET/addresses/addressId
    intent: Retrieve an address
    question: What details are stored for one address?
  - id: PATCH/addresses/addressId
    intent: Update an address
    question: How do I correct a typo in an existing address?
  - id: DELETE/addresses/addressId
    intent: Delete an address
    question: How do I remove an address from my account?
  phrasing_ops: 5
  slug: commerce-layer-addresses-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Adjustments API
  phrasing_intents:
  - id: GET/adjustments
    intent: List adjustments
    question: Which adjustments have been applied to my orders?
  - id: POST/adjustments
    intent: Create an adjustment
    question: How do I add a discount adjustment to an order?
  - id: GET/adjustments/adjustmentId
    intent: Retrieve an adjustment
    question: What is the amount and type of one adjustment?
  - id: PATCH/adjustments/adjustmentId
    intent: Update an adjustment
    question: How do I change the amount of an existing adjustment?
  - id: DELETE/adjustments/adjustmentId
    intent: Delete an adjustment
    question: Can I remove an adjustment from an order?
  phrasing_ops: 5
  slug: commerce-layer-adjustments-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Adyen Gateways API
  phrasing_intents:
  - id: GET/adyen_gateways
    intent: List Adyen gateways
    question: Which Adyen gateways are configured for my store?
  - id: POST/adyen_gateways
    intent: Create an Adyen gateway
    question: How do I add a new Adyen gateway to my store?
  - id: GET/adyen_gateways/adyenGatewayId
    intent: Retrieve an Adyen gateway
    question: What are the settings of one Adyen gateway?
  - id: PATCH/adyen_gateways/adyenGatewayId
    intent: Update an Adyen gateway
    question: How do I change the settings of an existing Adyen gateway?
  - id: DELETE/adyen_gateways/adyenGatewayId
    intent: Delete an Adyen gateway
    question: How do I remove an Adyen gateway from my store?
  phrasing_ops: 5
  slug: commerce-layer-adyen-gateways-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Adyen Payments API
  phrasing_intents:
  - id: GET/adyen_payments
    intent: List Adyen payments
    question: Which Adyen payments have been processed for my store?
  - id: POST/adyen_payments
    intent: Create an Adyen payment
    question: How do I create a payment through Adyen?
  - id: GET/adyen_payments/adyenPaymentId
    intent: Retrieve an Adyen payment
    question: What are the details of one Adyen payment?
  - id: PATCH/adyen_payments/adyenPaymentId
    intent: Update an Adyen payment
    question: Can I update an existing Adyen payment?
  - id: DELETE/adyen_payments/adyenPaymentId
    intent: Delete an Adyen payment
    question: Can I delete an Adyen payment?
  phrasing_ops: 5
  slug: commerce-layer-adyen-payments-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: Operations with analysis resource
  name: Commerce Layer Analysis API
  phrasing_intents:
  - id: POST/analysis/fbt
    intent: Run a forecast backtest
    question: Can I run a backtest on my forecast?
  phrasing_ops: 1
  slug: commerce-layer-analysis-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer API Credentials API
  phrasing_intents:
  - id: POST/api_credentials
    intent: Create an API credential
    question: How do I generate a new API key for my application?
  - id: GET/api_credentials
    intent: List API credentials
    question: Which API credentials have been issued to my organization?
  - id: GET/api_credentials/apiCredentialId
    intent: Retrieve an API credential
    question: What are the details of one API credential?
  - id: PATCH/api_credentials/apiCredentialId
    intent: Update an API credential
    question: Can I rename an existing API credential?
  - id: DELETE/api_credentials/apiCredentialId
    intent: Delete an API credential
    question: How do I revoke an API key?
  - id: GET/applicationMembershipId/api_credential
    intent: Get the API credential of a membership
    question: Which API credential does a given application membership have?
  - id: GET/organizationId/api_credentials
    intent: List an organization's API credentials
    question: What API credentials belong to a particular organization?
  - id: GET/roleId/api_credentials
    intent: List API credentials of a role
    question: Which API credentials are assigned to a given role?
  phrasing_ops: 8
  slug: commerce-layer-api-credentials-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Application API
  phrasing_intents:
  - id: GET/application/applicationId
    intent: Get the application
    question: What is the application ID of my Commerce Layer account?
  phrasing_ops: 1
  slug: commerce-layer-application-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Application Memberships API
  phrasing_intents:
  - id: POST/application_memberships
    intent: Create an application membership
    question: How do I add a new application membership?
  - id: GET/application_memberships
    intent: List application memberships
    question: Which application memberships exist in my account?
  - id: GET/application_memberships/applicationMembershipId
    intent: Retrieve an application membership
    question: What are the details of one application membership?
  - id: PATCH/application_memberships/applicationMembershipId
    intent: Update an application membership
    question: Can I change the details of an existing application membership?
  - id: DELETE/application_memberships/applicationMembershipId
    intent: Delete an application membership
    question: How do I remove an application membership?
  - id: GET/membershipId/application_memberships
    intent: List an account's application memberships
    question: Which application memberships belong to a given account?
  - id: GET/membershipProfileId/application_memberships
    intent: List application memberships for a profile
    question: Which application memberships exist for a given membership profile?
  phrasing_ops: 7
  slug: commerce-layer-application-memberships-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Attachments API
  phrasing_intents:
  - id: GET/attachments
    intent: List all attachments
    question: Which attachments have been uploaded to my store?
  - id: POST/attachments
    intent: Upload an attachment
    question: How do I upload a file to attach to an order or product?
  - id: GET/attachments/attachmentId
    intent: Retrieve an attachment
    question: Can I fetch one attachment by its ID?
  - id: PATCH/attachments/attachmentId
    intent: Update an attachment
    question: Can I rename or relabel an existing attachment?
  - id: DELETE/attachments/attachmentId
    intent: Delete an attachment
    question: How do I remove a file attachment from the store?
  phrasing_ops: 5
  slug: commerce-layer-attachments-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Authorizations API
  phrasing_intents:
  - id: GET/authorizations
    intent: List all authorizations
    question: Which authorizations exist in my account?
  - id: GET/authorizations/authorizationId
    intent: Retrieve an authorization
    question: How do I look up one authorization by ID?
  - id: PATCH/authorizations/authorizationId
    intent: Update an authorization
    question: Can I update an existing authorization?
  phrasing_ops: 3
  slug: commerce-layer-authorizations-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Avalara Accounts API
  phrasing_intents:
  - id: GET/avalara_accounts
    intent: List Avalara accounts
    question: Which Avalara accounts are connected to my store?
  - id: POST/avalara_accounts
    intent: Create an Avalara account
    question: How do I connect a new Avalara account to my store?
  - id: GET/avalara_accounts/avalaraAccountId
    intent: Retrieve an Avalara account
    question: What are the details of one Avalara account?
  - id: PATCH/avalara_accounts/avalaraAccountId
    intent: Update an Avalara account
    question: Can I change the settings of an existing Avalara account?
  - id: DELETE/avalara_accounts/avalaraAccountId
    intent: Delete an Avalara account
    question: How do I disconnect an Avalara account?
  phrasing_ops: 5
  slug: commerce-layer-avalara-accounts-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Axerve Gateways API
  phrasing_intents:
  - id: GET/axerve_gateways
    intent: List Axerve gateways
    question: Which Axerve gateways are configured for my store?
  - id: POST/axerve_gateways
    intent: Create an Axerve gateway
    question: How do I add an Axerve gateway for a new country?
  - id: GET/axerve_gateways/axerveGatewayId
    intent: Retrieve an Axerve gateway
    question: What are the settings of one Axerve gateway?
  - id: PATCH/axerve_gateways/axerveGatewayId
    intent: Update an Axerve gateway
    question: Can I change the settings of an existing Axerve gateway?
  - id: DELETE/axerve_gateways/axerveGatewayId
    intent: Delete an Axerve gateway
    question: How do I remove an Axerve gateway I no longer use?
  phrasing_ops: 5
  slug: commerce-layer-axerve-gateways-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Axerve Payments API
  phrasing_intents:
  - id: GET/axerve_payments
    intent: List Axerve payments
    question: Which Axerve payments have been processed?
  - id: POST/axerve_payments
    intent: Create an Axerve payment
    question: How do I create an Axerve payment for a customer?
  - id: GET/axerve_payments/axervePaymentId
    intent: Retrieve an Axerve payment
    question: What are the details of one Axerve payment?
  - id: PATCH/axerve_payments/axervePaymentId
    intent: Update an Axerve payment
    question: How do I update an Axerve payment?
  - id: DELETE/axerve_payments/axervePaymentId
    intent: Delete an Axerve payment
    question: Can I delete an Axerve payment?
  phrasing_ops: 5
  slug: commerce-layer-axerve-payments-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Bing Geocoders API
  phrasing_intents:
  - id: GET/bing_geocoders
    intent: List Bing geocoders
    question: Which Bing geocoders are configured for my store?
  - id: POST/bing_geocoders
    intent: Create a Bing geocoder
    question: How do I add a Bing Maps geocoding provider?
  - id: GET/bing_geocoders/bingGeocoderId
    intent: Retrieve a Bing geocoder
    question: What key and settings does one Bing geocoder have?
  - id: PATCH/bing_geocoders/bingGeocoderId
    intent: Update a Bing geocoder
    question: Can I change the key on an existing Bing geocoder?
  - id: DELETE/bing_geocoders/bingGeocoderId
    intent: Delete a Bing geocoder
    question: How do I remove a Bing Maps geocoding provider?
  phrasing_ops: 5
  slug: commerce-layer-bing-geocoders-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Braintree Gateways API
  phrasing_intents:
  - id: GET/braintree_gateways
    intent: List Braintree gateways
    question: Which Braintree gateways are configured for my store?
  - id: POST/braintree_gateways
    intent: Create a Braintree gateway
    question: How do I add a Braintree gateway to accept payments?
  - id: GET/braintree_gateways/braintreeGatewayId
    intent: Retrieve a Braintree gateway
    question: What are the details of one Braintree gateway?
  - id: PATCH/braintree_gateways/braintreeGatewayId
    intent: Update a Braintree gateway
    question: How do I change the settings of a Braintree gateway?
  - id: DELETE/braintree_gateways/braintreeGatewayId
    intent: Delete a Braintree gateway
    question: How do I remove a Braintree gateway?
  phrasing_ops: 5
  slug: commerce-layer-braintree-gateways-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Braintree Payments API
  phrasing_intents:
  - id: GET/braintree_payments
    intent: List Braintree payments
    question: Which Braintree payments have been processed?
  - id: POST/braintree_payments
    intent: Create a Braintree payment
    question: How do I record a payment made through Braintree?
  - id: GET/braintree_payments/braintreePaymentId
    intent: Retrieve a Braintree payment
    question: What are the details of one Braintree payment?
  - id: PATCH/braintree_payments/braintreePaymentId
    intent: Update a Braintree payment
    question: Can I update an existing Braintree payment?
  - id: DELETE/braintree_payments/braintreePaymentId
    intent: Delete a Braintree payment
    question: Can I delete a Braintree payment?
  phrasing_ops: 5
  slug: commerce-layer-braintree-payments-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Bundles API
  phrasing_intents:
  - id: GET/bundles
    intent: List product bundles
    question: What product bundles are available in my store?
  - id: POST/bundles
    intent: Create a product bundle
    question: How do I bundle several products together as one offer?
  - id: GET/bundles/bundleId
    intent: Retrieve a product bundle
    question: What products and pricing are in one bundle?
  - id: PATCH/bundles/bundleId
    intent: Update a product bundle
    question: How do I change the products in an existing bundle?
  - id: DELETE/bundles/bundleId
    intent: Delete a product bundle
    question: Can I remove a bundle I no longer sell?
  phrasing_ops: 5
  slug: commerce-layer-bundles-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Buy X Pay Y Promotions API
  phrasing_intents:
  - id: GET/buy_x_pay_y_promotions
    intent: List buy x pay y promotions
    question: Which buy x pay y promotions are set up for my store?
  - id: POST/buy_x_pay_y_promotions
    intent: Create a buy x pay y promotion
    question: How do I offer a discount where customers buy three items and pay for only two?
  - id: GET/buy_x_pay_y_promotions/buyXPayYPromotionId
    intent: Get a buy x pay y promotion
    question: What are the details of one buy x pay y promotion?
  - id: PATCH/buy_x_pay_y_promotions/buyXPayYPromotionId
    intent: Update a buy x pay y promotion
    question: Can I change the items or conditions of an existing buy x pay y promotion?
  - id: DELETE/buy_x_pay_y_promotions/buyXPayYPromotionId
    intent: Delete a buy x pay y promotion
    question: How do I remove a buy x pay y promotion?
  phrasing_ops: 5
  slug: commerce-layer-buy-x-pay-y-promotions-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Captures API
  phrasing_intents:
  - id: GET/captures
    intent: List payment captures
    question: Which captures have been made on my payments?
  - id: GET/captures/captureId
    intent: Retrieve a capture
    question: How do I look up one capture by id?
  - id: PATCH/captures/captureId
    intent: Update a capture
    question: Can I edit a capture after it's made?
  phrasing_ops: 3
  slug: commerce-layer-captures-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Carrier Accounts API
  phrasing_intents:
  - id: GET/carrier_accounts
    intent: List carrier accounts
    question: Which carrier accounts are set up for shipping labels?
  - id: POST/carrier_accounts
    intent: Create a carrier account
    question: How do I add a new carrier account for shipping labels?
  - id: GET/carrier_accounts/carrierAccountId
    intent: Retrieve a carrier account
    question: How do I look up one carrier account by ID?
  - id: PATCH/carrier_accounts/carrierAccountId
    intent: Update a carrier account
    question: How do I change the settings of an existing carrier account?
  - id: DELETE/carrier_accounts/carrierAccountId
    intent: Delete a carrier account
    question: How do I remove a carrier account I no longer use?
  phrasing_ops: 5
  slug: commerce-layer-carrier-accounts-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: Operations with carts resource
  name: Commerce Layer Carts API
  phrasing_intents:
  - id: POST/carts/breakdown
    intent: Break down cart data by a field
    question: How do I break down my carts by a field like total amount?
  - id: POST/carts/date_breakdown
    intent: Break down cart total sales by date
    question: How much did carts earn each year?
  - id: POST/carts/stats
    intent: Get summary stats for carts
    question: What is the average, min and max cart total?
  - id: POST/carts/search
    intent: Search carts
    question: How do I find carts matching a keyword?
  - id: POST/carts/export
    intent: Export cart data
    question: How do I export my cart data?
  phrasing_ops: 5
  slug: commerce-layer-carts-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Checkout Com Gateways API
  phrasing_intents:
  - id: GET/checkout_com_gateways
    intent: List checkout.com payment gateways
    question: Which payment gateways are available for checkout.com?
  - id: POST/checkout_com_gateways
    intent: Create a checkout.com gateway
    question: How do I add a new checkout.com payment gateway?
  - id: GET/checkout_com_gateways/checkoutComGatewayId
    intent: Retrieve a checkout.com gateway
    question: What are the settings of one checkout.com gateway?
  - id: PATCH/checkout_com_gateways/checkoutComGatewayId
    intent: Update a checkout.com gateway
    question: Can I change the settings of an existing checkout.com gateway?
  - id: DELETE/checkout_com_gateways/checkoutComGatewayId
    intent: Delete a checkout.com gateway
    question: How do I remove a checkout.com payment gateway?
  phrasing_ops: 5
  slug: commerce-layer-checkout-com-gateways-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Checkout Com Payments API
  phrasing_intents:
  - id: GET/checkout_com_payments
    intent: List checkout.com payments
    question: Which payments have been processed through checkout.com?
  - id: POST/checkout_com_payments
    intent: Create a checkout.com payment
    question: How do I create a payment through checkout.com?
  - id: GET/checkout_com_payments/checkoutComPaymentId
    intent: Retrieve a checkout.com payment
    question: How do I look up one checkout.com payment by ID?
  - id: PATCH/checkout_com_payments/checkoutComPaymentId
    intent: Update a checkout.com payment
    question: How do I update an existing checkout.com payment?
  - id: DELETE/checkout_com_payments/checkoutComPaymentId
    intent: Delete a checkout.com payment
    question: Can I delete a checkout.com payment?
  phrasing_ops: 5
  slug: commerce-layer-checkout-com-payments-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Cleanups API
  phrasing_intents:
  - id: GET/cleanups
    intent: List cleanup jobs
    question: Which cleanup jobs have run on my store?
  - id: POST/cleanups
    intent: Create a cleanup job
    question: How do I schedule a new cleanup job?
  - id: GET/cleanups/cleanupId
    intent: Retrieve a cleanup job
    question: How do I check the status of one cleanup job?
  - id: PATCH/cleanups/cleanupId
    intent: Update a cleanup job
    question: Can I edit an existing cleanup job?
  - id: DELETE/cleanups/cleanupId
    intent: Delete a cleanup job
    question: How do I remove a cleanup job?
  phrasing_ops: 5
  slug: commerce-layer-cleanups-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Coupon Codes Promotion Rules API
  phrasing_intents:
  - id: GET/coupon_codes_promotion_rules
    intent: List coupon code promotion rules
    question: Which promotion rules apply to coupon codes?
  - id: POST/coupon_codes_promotion_rules
    intent: Create a coupon code promotion rule
    question: How do I restrict how often a coupon code can be used?
  - id: GET/coupon_codes_promotion_rules/couponCodesPromotionRuleId
    intent: Retrieve a coupon code promotion rule
    question: What does a specific coupon code promotion rule check?
  - id: PATCH/coupon_codes_promotion_rules/couponCodesPromotionRuleId
    intent: Update a coupon code promotion rule
    question: How do I change the usage limit on a coupon code?
  - id: DELETE/coupon_codes_promotion_rules/couponCodesPromotionRuleId
    intent: Delete a coupon code promotion rule
    question: Can I remove a promotion rule from a coupon code?
  phrasing_ops: 5
  slug: commerce-layer-coupon-codes-promotion-rules-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Coupon Recipients API
  phrasing_intents:
  - id: GET/coupon_recipients
    intent: List coupon recipients
    question: Who has been sent a coupon?
  - id: POST/coupon_recipients
    intent: Send a coupon to a recipient
    question: How do I send a coupon to a customer?
  - id: GET/coupon_recipients/couponRecipientId
    intent: Get a coupon recipient
    question: Has a specific customer received a coupon?
  - id: PATCH/coupon_recipients/couponRecipientId
    intent: Update a coupon recipient
    question: Can I change a coupon recipient's details?
  - id: DELETE/coupon_recipients/couponRecipientId
    intent: Remove a coupon recipient
    question: How do I stop sending a coupon to a customer?
  phrasing_ops: 5
  slug: commerce-layer-coupon-recipients-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Coupons API
  phrasing_intents:
  - id: GET/coupons
    intent: List all coupons
    question: Which discount coupons are available in my store?
  - id: POST/coupons
    intent: Create a coupon
    question: How do I create a new discount coupon?
  - id: GET/coupons/couponId
    intent: Retrieve a coupon
    question: What are the details of one coupon?
  - id: PATCH/coupons/couponId
    intent: Update a coupon
    question: Can I change the amount or expiry of an existing coupon?
  - id: DELETE/coupons/couponId
    intent: Delete a coupon
    question: How do I remove a coupon?
  phrasing_ops: 5
  slug: commerce-layer-coupons-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Custom Promotion Rules API
  phrasing_intents:
  - id: GET/custom_promotion_rules
    intent: List custom promotion rules
    question: Which custom promotion rules are set up for my store?
  - id: POST/custom_promotion_rules
    intent: Create a custom promotion rule
    question: How do I add a custom promotion rule to my store?
  - id: GET/custom_promotion_rules/customPromotionRuleId
    intent: Retrieve a custom promotion rule
    question: What conditions does a specific custom promotion rule use?
  - id: PATCH/custom_promotion_rules/customPromotionRuleId
    intent: Update a custom promotion rule
    question: Can I change the conditions of an existing custom promotion rule?
  - id: DELETE/custom_promotion_rules/customPromotionRuleId
    intent: Delete a custom promotion rule
    question: How do I remove a custom promotion rule I no longer use?
  phrasing_ops: 5
  slug: commerce-layer-custom-promotion-rules-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Customer Addresses API
  phrasing_intents:
  - id: GET/customer_addresses
    intent: List a customer's addresses
    question: Which addresses are saved for a customer?
  - id: POST/customer_addresses
    intent: Add an address to a customer
    question: How do I add a new shipping address to a customer?
  - id: GET/customer_addresses/customerAddressId
    intent: Get one customer address
    question: What are the details of a specific customer address?
  - id: PATCH/customer_addresses/customerAddressId
    intent: Update a customer address
    question: How do I edit an existing address on a customer?
  - id: DELETE/customer_addresses/customerAddressId
    intent: Delete a customer address
    question: How do I remove an address from a customer?
  phrasing_ops: 5
  slug: commerce-layer-customer-addresses-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Customer Groups API
  phrasing_intents:
  - id: GET/customer_groups
    intent: List customer groups
    question: Which customer groups exist in my store?
  - id: POST/customer_groups
    intent: Create a customer group
    question: How do I create a new customer group?
  - id: GET/customer_groups/customerGroupId
    intent: Retrieve a customer group
    question: What are the details of one customer group?
  - id: PATCH/customer_groups/customerGroupId
    intent: Update a customer group
    question: How do I rename or edit an existing customer group?
  - id: DELETE/customer_groups/customerGroupId
    intent: Delete a customer group
    question: How do I delete a customer group?
  phrasing_ops: 5
  slug: commerce-layer-customer-groups-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Customer Password Resets API
  phrasing_intents:
  - id: GET/customer_password_resets
    intent: List customer password reset requests
    question: Which customer password reset requests have been sent?
  - id: POST/customer_password_resets
    intent: Request a customer password reset
    question: How do I send a customer a password reset link?
  - id: GET/customer_password_resets/customerPasswordResetId
    intent: Retrieve a customer password reset request
    question: Has a particular customer password reset been used?
  - id: PATCH/customer_password_resets/customerPasswordResetId
    intent: Update a customer password reset request
    question: Can I update a customer password reset request?
  - id: DELETE/customer_password_resets/customerPasswordResetId
    intent: Delete a customer password reset request
    question: Can I revoke a customer password reset request?
  phrasing_ops: 5
  slug: commerce-layer-customer-password-resets-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Customer Payment Sources API
  phrasing_intents:
  - id: GET/customer_payment_sources
    intent: List a customer's saved payment sources
    question: Which cards or payment methods has a customer saved?
  - id: POST/customer_payment_sources
    intent: Add a payment source to a customer
    question: How do I save a card to a customer's account?
  - id: GET/customer_payment_sources/customerPaymentSourceId
    intent: Retrieve one customer payment source
    question: Can I look up a single saved card by its ID?
  - id: PATCH/customer_payment_sources/customerPaymentSourceId
    intent: Update a customer payment source
    question: Can I change the details of a saved payment source?
  - id: DELETE/customer_payment_sources/customerPaymentSourceId
    intent: Remove a customer payment source
    question: How do I remove a saved card from a customer?
  phrasing_ops: 5
  slug: commerce-layer-customer-payment-sources-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Customer Subscriptions API
  phrasing_intents:
  - id: GET/customer_subscriptions
    intent: List customer subscriptions
    question: Which subscriptions does a customer have?
  - id: POST/customer_subscriptions
    intent: Create a customer subscription
    question: How do I subscribe a customer to a plan?
  - id: GET/customer_subscriptions/customerSubscriptionId
    intent: Retrieve a customer subscription
    question: What are the details of one customer subscription?
  - id: PATCH/customer_subscriptions/customerSubscriptionId
    intent: Update a customer subscription
    question: Can I change a customer's subscription plan?
  - id: DELETE/customer_subscriptions/customerSubscriptionId
    intent: Delete a customer subscription
    question: How do I cancel a customer's subscription?
  phrasing_ops: 5
  slug: commerce-layer-customer-subscriptions-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Customers API
  phrasing_intents:
  - id: GET/customers
    intent: List all customers
    question: Who are all the customers in my store?
  - id: POST/customers
    intent: Create a customer
    question: How do I add a new customer to my store?
  - id: GET/customers/customerId
    intent: Retrieve a customer
    question: What details are stored for one customer?
  - id: PATCH/customers/customerId
    intent: Update a customer
    question: How do I update a customer's details?
  - id: DELETE/customers/customerId
    intent: Delete a customer
    question: How do I remove a customer from my store?
  phrasing_ops: 5
  slug: commerce-layer-customers-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Delivery Lead Times API
  phrasing_intents:
  - id: GET/delivery_lead_times
    intent: List delivery lead times
    question: What is the delivery lead time for each shipping option?
  - id: POST/delivery_lead_times
    intent: Create a delivery lead time
    question: How do I set a delivery lead time for a country?
  - id: GET/delivery_lead_times/deliveryLeadTimeId
    intent: Retrieve a delivery lead time
    question: What lead time is set for a specific shipping option?
  - id: PATCH/delivery_lead_times/deliveryLeadTimeId
    intent: Update a delivery lead time
    question: Can I change an existing delivery lead time?
  - id: DELETE/delivery_lead_times/deliveryLeadTimeId
    intent: Delete a delivery lead time
    question: How do I remove a delivery lead time?
  phrasing_ops: 5
  slug: commerce-layer-delivery-lead-times-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Discount Engine Items API
  phrasing_intents:
  - id: GET/discount_engine_items
    intent: List discount engine items
    question: What discount engine items are configured for my store?
  - id: GET/discount_engine_items/discountEngineItemId
    intent: Retrieve a discount engine item
    question: How do I look up one discount engine item by ID?
  phrasing_ops: 2
  slug: commerce-layer-discount-engine-items-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Discount Engines API
  phrasing_intents:
  - id: GET/discount_engines
    intent: List discount engines
    question: Which discount engines are configured in my store?
  - id: GET/discount_engines/discountEngineId
    intent: Get a discount engine
    question: How do I look up one discount engine by ID?
  phrasing_ops: 2
  slug: commerce-layer-discount-engines-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Easypost Pickups API
  phrasing_intents:
  - id: GET/easypost_pickups
    intent: List Easypost pickups
    question: Which Easypost pickups have I scheduled?
  - id: POST/easypost_pickups
    intent: Schedule an Easypost pickup
    question: How do I schedule a pickup with Easypost?
  - id: GET/easypost_pickups/easypostPickupId
    intent: Retrieve an Easypost pickup
    question: What are the details of one Easypost pickup?
  - id: PATCH/easypost_pickups/easypostPickupId
    intent: Update an Easypost pickup
    question: Can I reschedule an existing Easypost pickup?
  - id: DELETE/easypost_pickups/easypostPickupId
    intent: Delete an Easypost pickup
    question: How do I cancel an Easypost pickup?
  phrasing_ops: 5
  slug: commerce-layer-easypost-pickups-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Event Callbacks API
  phrasing_intents:
  - id: GET/event_callbacks
    intent: List event callbacks
    question: Which webhooks are configured to receive my store events?
  - id: GET/event_callbacks/eventCallbackId
    intent: Retrieve an event callback
    question: How do I look up one webhook by its ID?
  phrasing_ops: 2
  slug: commerce-layer-event-callbacks-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Event Stores API
  phrasing_intents:
  - id: GET/event_stores/eventStoreId
    intent: Get an event store
    question: How do I look up the event store used for a webhook?
  phrasing_ops: 1
  slug: commerce-layer-event-stores-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Events API
  phrasing_intents:
  - id: GET/events
    intent: List all events
    question: What events have happened across my store?
  - id: GET/events/eventId
    intent: Retrieve an event
    question: Can I look up one event by its ID?
  - id: PATCH/events/eventId
    intent: Update an event
    question: Can I update an event after it has been created?
  phrasing_ops: 3
  slug: commerce-layer-events-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Exports API
  phrasing_intents:
  - id: GET/exports
    intent: List data exports
    question: Which data exports have been run?
  - id: POST/exports
    intent: Create a data export
    question: How do I export my orders or customers to a file?
  - id: GET/exports/exportId
    intent: Retrieve a data export
    question: How do I check the status of one export?
  - id: PATCH/exports/exportId
    intent: Update a data export
    question: Can I change the settings of an export I already created?
  - id: DELETE/exports/exportId
    intent: Delete a data export
    question: Can I delete an old data export?
  phrasing_ops: 5
  slug: commerce-layer-exports-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer External Gateways API
  phrasing_intents:
  - id: GET/external_gateways
    intent: List external gateways
    question: Which external gateways are configured for my store?
  - id: POST/external_gateways
    intent: Create an external gateway
    question: How do I add a new external gateway for payments?
  - id: GET/external_gateways/externalGatewayId
    intent: Retrieve an external gateway
    question: What details are stored for one external gateway?
  - id: PATCH/external_gateways/externalGatewayId
    intent: Update an external gateway
    question: Can I change the settings of an existing external gateway?
  - id: DELETE/external_gateways/externalGatewayId
    intent: Delete an external gateway
    question: How do I remove an external gateway I no longer use?
  phrasing_ops: 5
  slug: commerce-layer-external-gateways-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer External Payments API
  phrasing_intents:
  - id: GET/external_payments
    intent: List external payments
    question: Which external payments have been recorded?
  - id: POST/external_payments
    intent: Create an external payment
    question: How do I record an external payment?
  - id: GET/external_payments/externalPaymentId
    intent: Retrieve an external payment
    question: How do I look up one external payment?
  - id: PATCH/external_payments/externalPaymentId
    intent: Update an external payment
    question: Can I correct a mistake on an external payment?
  - id: DELETE/external_payments/externalPaymentId
    intent: Delete an external payment
    question: Can I delete an external payment?
  phrasing_ops: 5
  slug: commerce-layer-external-payments-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer External Promotions API
  phrasing_intents:
  - id: GET/external_promotions
    intent: List external promotions
    question: Which external promotions are configured for my store?
  - id: POST/external_promotions
    intent: Create an external promotion
    question: How do I add a promotion from an external system?
  - id: GET/external_promotions/externalPromotionId
    intent: Retrieve an external promotion
    question: How do I look up one external promotion by ID?
  - id: PATCH/external_promotions/externalPromotionId
    intent: Update an external promotion
    question: How do I edit an existing external promotion?
  - id: DELETE/external_promotions/externalPromotionId
    intent: Delete an external promotion
    question: How do I remove an external promotion?
  phrasing_ops: 5
  slug: commerce-layer-external-promotions-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer External Tax Calculators API
  phrasing_intents:
  - id: GET/external_tax_calculators
    intent: List external tax calculators
    question: Which external tax calculators are configured for tax calculation?
  - id: POST/external_tax_calculators
    intent: Create an external tax calculator
    question: How do I connect a third-party tax calculator for my store?
  - id: GET/external_tax_calculators/externalTaxCalculatorId
    intent: Retrieve an external tax calculator
    question: What are the settings of one external tax calculator?
  - id: PATCH/external_tax_calculators/externalTaxCalculatorId
    intent: Update an external tax calculator
    question: Can I change the settings of an existing external tax calculator?
  - id: DELETE/external_tax_calculators/externalTaxCalculatorId
    intent: Delete an external tax calculator
    question: How do I remove an external tax calculator?
  phrasing_ops: 5
  slug: commerce-layer-external-tax-calculators-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Fixed Amount Promotions API
  phrasing_intents:
  - id: GET/fixed_amount_promotions
    intent: List fixed amount promotions
    question: Which fixed amount promotions are set up for my store?
  - id: POST/fixed_amount_promotions
    intent: Create a fixed amount promotion
    question: How do I create a promotion that deducts a fixed amount from orders?
  - id: GET/fixed_amount_promotions/fixedAmountPromotionId
    intent: Get a fixed amount promotion
    question: What are the details of one fixed amount promotion?
  - id: PATCH/fixed_amount_promotions/fixedAmountPromotionId
    intent: Update a fixed amount promotion
    question: How do I change the amount of an existing fixed amount promotion?
  - id: DELETE/fixed_amount_promotions/fixedAmountPromotionId
    intent: Delete a fixed amount promotion
    question: How do I remove a fixed amount promotion?
  phrasing_ops: 5
  slug: commerce-layer-fixed-amount-promotions-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Fixed Price Promotions API
  phrasing_intents:
  - id: GET/fixed_price_promotions
    intent: List fixed price promotions
    question: Which fixed price promotions are set up for my store?
  - id: POST/fixed_price_promotions
    intent: Create a fixed price promotion
    question: How do I create a fixed price promotion for a product?
  - id: GET/fixed_price_promotions/fixedPricePromotionId
    intent: Get a fixed price promotion
    question: What are the details of one fixed price promotion?
  - id: PATCH/fixed_price_promotions/fixedPricePromotionId
    intent: Update a fixed price promotion
    question: Can I change the details of an existing fixed price promotion?
  - id: DELETE/fixed_price_promotions/fixedPricePromotionId
    intent: Delete a fixed price promotion
    question: How do I remove a fixed price promotion?
  phrasing_ops: 5
  slug: commerce-layer-fixed-price-promotions-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Flex Promotions API
  phrasing_intents:
  - id: GET/flex_promotions
    intent: List flex promotions
    question: Which flexible promotions are set up in my store?
  - id: POST/flex_promotions
    intent: Create a flex promotion
    question: How do I create a flexible promotion for my store?
  - id: GET/flex_promotions/flexPromotionId
    intent: Retrieve a flex promotion
    question: What are the details of one flex promotion?
  - id: PATCH/flex_promotions/flexPromotionId
    intent: Update a flex promotion
    question: Can I edit an existing flex promotion?
  - id: DELETE/flex_promotions/flexPromotionId
    intent: Delete a flex promotion
    question: How do I remove a flexible promotion?
  phrasing_ops: 5
  slug: commerce-layer-flex-promotions-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Free Gift Promotions API
  phrasing_intents:
  - id: GET/free_gift_promotions
    intent: List free gift promotions
    question: Which free gift promotions are running on my store?
  - id: POST/free_gift_promotions
    intent: Create a free gift promotion
    question: How do I give a free gift away when customers spend a certain amount?
  - id: GET/free_gift_promotions/freeGiftPromotionId
    intent: Retrieve a free gift promotion
    question: What are the details of one free gift promotion?
  - id: PATCH/free_gift_promotions/freeGiftPromotionId
    intent: Update a free gift promotion
    question: Can I change the details of an existing free gift promotion?
  - id: DELETE/free_gift_promotions/freeGiftPromotionId
    intent: Delete a free gift promotion
    question: How do I remove a free gift promotion?
  phrasing_ops: 5
  slug: commerce-layer-free-gift-promotions-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Free Shipping Promotions API
  phrasing_intents:
  - id: GET/free_shipping_promotions
    intent: List free shipping promotions
    question: Which free shipping promotions are running on my store?
  - id: POST/free_shipping_promotions
    intent: Create a free shipping promotion
    question: How do I give free shipping to orders over a certain amount?
  - id: GET/free_shipping_promotions/freeShippingPromotionId
    intent: Retrieve a free shipping promotion
    question: What are the details of one free shipping promotion?
  - id: PATCH/free_shipping_promotions/freeShippingPromotionId
    intent: Update a free shipping promotion
    question: Can I change the amount a free shipping promotion applies to?
  - id: DELETE/free_shipping_promotions/freeShippingPromotionId
    intent: Delete a free shipping promotion
    question: How do I stop a free shipping promotion?
  phrasing_ops: 5
  slug: commerce-layer-free-shipping-promotions-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Geocoders API
  phrasing_intents:
  - id: GET/geocoders
    intent: List geocoders
    question: Which geocoders are available for address validation?
  - id: GET/geocoders/geocoderId
    intent: Retrieve a geocoder
    question: How do I look up one geocoder by id?
  phrasing_ops: 2
  slug: commerce-layer-geocoders-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Gift Card Recipients API
  phrasing_intents:
  - id: GET/gift_card_recipients
    intent: List gift card recipients
    question: Who has received gift cards in my store?
  - id: POST/gift_card_recipients
    intent: Create a gift card recipient
    question: How do I add a recipient to a gift card?
  - id: GET/gift_card_recipients/giftCardRecipientId
    intent: Retrieve a gift card recipient
    question: What details are stored for one gift card recipient?
  - id: PATCH/gift_card_recipients/giftCardRecipientId
    intent: Update a gift card recipient
    question: Can I edit an existing gift card recipient?
  - id: DELETE/gift_card_recipients/giftCardRecipientId
    intent: Delete a gift card recipient
    question: How do I remove a gift card recipient?
  phrasing_ops: 5
  slug: commerce-layer-gift-card-recipients-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Gift Cards API
  phrasing_intents:
  - id: GET/gift_cards
    intent: List gift cards
    question: Which gift cards have been issued?
  - id: POST/gift_cards
    intent: Create a gift card
    question: How do I issue a new gift card?
  - id: GET/gift_cards/giftCardId
    intent: Retrieve a gift card
    question: What is the balance of a specific gift card?
  - id: PATCH/gift_cards/giftCardId
    intent: Update a gift card
    question: Can I change the balance of an existing gift card?
  - id: DELETE/gift_cards/giftCardId
    intent: Delete a gift card
    question: Can I delete a gift card I issued by mistake?
  phrasing_ops: 5
  slug: commerce-layer-gift-cards-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Google Geocoders API
  phrasing_intents:
  - id: GET/google_geocoders
    intent: List Google geocoders
    question: Which Google geocoders are configured for my store?
  - id: POST/google_geocoders
    intent: Create a Google geocoder
    question: How do I connect a Google Maps geocoder to my store?
  - id: GET/google_geocoders/googleGeocoderId
    intent: Retrieve a Google geocoder
    question: What are the settings of one Google geocoder?
  - id: PATCH/google_geocoders/googleGeocoderId
    intent: Update a Google geocoder
    question: Can I change the settings of an existing Google geocoder?
  - id: DELETE/google_geocoders/googleGeocoderId
    intent: Delete a Google geocoder
    question: How do I remove a Google geocoder?
  phrasing_ops: 5
  slug: commerce-layer-google-geocoders-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: relationship kind
  name: Commerce Layer Has Many API
  slug: commerce-layer-has-many-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: relationship kind
  name: Commerce Layer Has One API
  slug: commerce-layer-has-one-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Identity Providers API
  phrasing_intents:
  - id: POST/identity_providers
    intent: Create an identity provider
    question: How do I add a new identity provider for single sign-on?
  - id: GET/identity_providers
    intent: List identity providers
    question: Which identity providers are configured for my account?
  - id: GET/identity_providers/identityProviderId
    intent: Retrieve an identity provider
    question: What are the settings of one identity provider?
  - id: PATCH/identity_providers/identityProviderId
    intent: Update an identity provider
    question: Can I change the settings of an existing identity provider?
  - id: DELETE/identity_providers/identityProviderId
    intent: Delete an identity provider
    question: How do I remove an identity provider?
  phrasing_ops: 5
  slug: commerce-layer-identity-providers-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Imports API
  phrasing_intents:
  - id: GET/imports
    intent: List data imports
    question: Which data imports have I run?
  - id: POST/imports
    intent: Create a data import
    question: How do I import a CSV of products into Commerce Layer?
  - id: GET/imports/importId
    intent: Retrieve a data import
    question: What status is a particular import in?
  - id: PATCH/imports/importId
    intent: Update a data import
    question: Can I edit an existing import job?
  - id: DELETE/imports/importId
    intent: Delete a data import
    question: How do I delete an import job?
  phrasing_ops: 5
  slug: commerce-layer-imports-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer In Stock Subscriptions API
  phrasing_intents:
  - id: GET/in_stock_subscriptions
    intent: List in-stock subscriptions
    question: Which customers have signed up to be notified when a product comes back in stock?
  - id: POST/in_stock_subscriptions
    intent: Subscribe a customer to a product restock
    question: How do I sign up a customer to be notified when a product comes back in stock?
  - id: GET/in_stock_subscriptions/inStockSubscriptionId
    intent: Retrieve an in-stock subscription
    question: Can I look up one in-stock subscription by its ID?
  - id: PATCH/in_stock_subscriptions/inStockSubscriptionId
    intent: Update an in-stock subscription
    question: Can I change the customer on an existing in-stock subscription?
  - id: DELETE/in_stock_subscriptions/inStockSubscriptionId
    intent: Cancel an in-stock subscription
    question: How do I unsubscribe a customer from a product restock notification?
  phrasing_ops: 5
  slug: commerce-layer-in-stock-subscriptions-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Inventory Models API
  phrasing_intents:
  - id: GET/inventory_models
    intent: List inventory models
    question: Which inventory models are defined for my store?
  - id: POST/inventory_models
    intent: Create an inventory model
    question: How do I start tracking a new product model for inventory?
  - id: GET/inventory_models/inventoryModelId
    intent: Retrieve an inventory model
    question: What are the settings of one inventory model?
  - id: PATCH/inventory_models/inventoryModelId
    intent: Update an inventory model
    question: Can I change the settings of an existing inventory model?
  - id: DELETE/inventory_models/inventoryModelId
    intent: Delete an inventory model
    question: How do I stop tracking a product model for inventory?
  phrasing_ops: 5
  slug: commerce-layer-inventory-models-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Inventory Return Locations API
  phrasing_intents:
  - id: GET/inventory_return_locations
    intent: List inventory return locations
    question: Which locations can customers return inventory to?
  - id: POST/inventory_return_locations
    intent: Create an inventory return location
    question: How do I add a new location where customers can return inventory?
  - id: GET/inventory_return_locations/inventoryReturnLocationId
    intent: Retrieve an inventory return location
    question: What are the details of one return location?
  - id: PATCH/inventory_return_locations/inventoryReturnLocationId
    intent: Update an inventory return location
    question: How do I change the details of an existing return location?
  - id: DELETE/inventory_return_locations/inventoryReturnLocationId
    intent: Delete an inventory return location
    question: How do I remove a return location?
  phrasing_ops: 5
  slug: commerce-layer-inventory-return-locations-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Inventory Stock Locations API
  phrasing_intents:
  - id: GET/inventory_stock_locations
    intent: List inventory stock locations
    question: Which stock locations hold inventory in my store?
  - id: POST/inventory_stock_locations
    intent: Create an inventory stock location
    question: How do I add a new stock location for inventory?
  - id: GET/inventory_stock_locations/inventoryStockLocationId
    intent: Retrieve an inventory stock location
    question: What are the details of one stock location?
  - id: PATCH/inventory_stock_locations/inventoryStockLocationId
    intent: Update an inventory stock location
    question: Can I rename or edit an existing stock location?
  - id: DELETE/inventory_stock_locations/inventoryStockLocationId
    intent: Delete an inventory stock location
    question: How do I remove a stock location I no longer use?
  phrasing_ops: 5
  slug: commerce-layer-inventory-stock-locations-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Klarna Gateways API
  phrasing_intents:
  - id: GET/klarna_gateways
    intent: List Klarna gateways
    question: Which Klarna gateways are configured for my store?
  - id: POST/klarna_gateways
    intent: Create a Klarna gateway
    question: How do I add a new Klarna gateway for checkout?
  - id: GET/klarna_gateways/klarnaGatewayId
    intent: Retrieve a Klarna gateway
    question: What are the settings of one Klarna gateway?
  - id: PATCH/klarna_gateways/klarnaGatewayId
    intent: Update a Klarna gateway
    question: Can I change the settings of an existing Klarna gateway?
  - id: DELETE/klarna_gateways/klarnaGatewayId
    intent: Delete a Klarna gateway
    question: How do I remove a Klarna gateway from my store?
  phrasing_ops: 5
  slug: commerce-layer-klarna-gateways-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Klarna Payments API
  phrasing_intents:
  - id: GET/klarna_payments
    intent: List Klarna payments
    question: Which Klarna payments have been processed?
  - id: POST/klarna_payments
    intent: Create a Klarna payment
    question: How do I create a Klarna payment for a customer?
  - id: GET/klarna_payments/klarnaPaymentId
    intent: Retrieve a Klarna payment
    question: What are the details of one Klarna payment?
  - id: PATCH/klarna_payments/klarnaPaymentId
    intent: Update a Klarna payment
    question: Can I update an existing Klarna payment?
  - id: DELETE/klarna_payments/klarnaPaymentId
    intent: Delete a Klarna payment
    question: Can I delete a Klarna payment?
  phrasing_ops: 5
  slug: commerce-layer-klarna-payments-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Line Item Options API
  phrasing_intents:
  - id: GET/line_item_options
    intent: List line item options
    question: What line item options are available for my store?
  - id: POST/line_item_options
    intent: Create a line item option
    question: How do I add a new option customers can choose for a line item?
  - id: GET/line_item_options/lineItemOptionId
    intent: Retrieve a line item option
    question: How do I look up one line item option by ID?
  - id: PATCH/line_item_options/lineItemOptionId
    intent: Update a line item option
    question: How do I change the values of an existing line item option?
  - id: DELETE/line_item_options/lineItemOptionId
    intent: Delete a line item option
    question: How do I remove an option from a product's line items?
  phrasing_ops: 5
  slug: commerce-layer-line-item-options-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Line Items API
  phrasing_intents:
  - id: GET/line_items
    intent: List line items in a cart
    question: What line items are in a shopper's cart?
  - id: POST/line_items
    intent: Add an item to a cart
    question: How do I add a product to a shopper's cart?
  - id: GET/line_items/lineItemId
    intent: Get a line item
    question: What product and quantity is one line item in a cart?
  - id: PATCH/line_items/lineItemId
    intent: Update a line item
    question: How do I change the quantity of an item in a cart?
  - id: DELETE/line_items/lineItemId
    intent: Remove an item from a cart
    question: How do I remove an item from a shopper's cart?
  phrasing_ops: 5
  slug: commerce-layer-line-items-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Links API
  phrasing_intents:
  - id: GET/links
    intent: List all links
    question: Which links are defined in my store?
  - id: POST/links
    intent: Create a link
    question: How do I create a new link?
  - id: GET/links/linkId
    intent: Retrieve a link
    question: How do I look up one link?
  - id: PATCH/links/linkId
    intent: Update a link
    question: How do I edit an existing link?
  - id: DELETE/links/linkId
    intent: Delete a link
    question: How do I delete a link?
  phrasing_ops: 5
  slug: commerce-layer-links-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Manual Gateways API
  phrasing_intents:
  - id: GET/manual_gateways
    intent: List manual gateways
    question: Which manual gateways are set up for my store?
  - id: POST/manual_gateways
    intent: Create a manual gateway
    question: How do I add a manual gateway for a payment method?
  - id: GET/manual_gateways/manualGatewayId
    intent: Retrieve a manual gateway
    question: What are the details of one manual gateway?
  - id: PATCH/manual_gateways/manualGatewayId
    intent: Update a manual gateway
    question: Can I change the settings of an existing manual gateway?
  - id: DELETE/manual_gateways/manualGatewayId
    intent: Delete a manual gateway
    question: How do I remove a manual gateway?
  phrasing_ops: 5
  slug: commerce-layer-manual-gateways-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Manual Tax Calculators API
  phrasing_intents:
  - id: GET/manual_tax_calculators
    intent: List manual tax calculators
    question: Which manual tax calculators are configured in my store?
  - id: POST/manual_tax_calculators
    intent: Create a manual tax calculator
    question: How do I create a manual tax calculator for a specific tax rate?
  - id: GET/manual_tax_calculators/manualTaxCalculatorId
    intent: Retrieve a manual tax calculator
    question: What tax rate and settings does one manual tax calculator have?
  - id: PATCH/manual_tax_calculators/manualTaxCalculatorId
    intent: Update a manual tax calculator
    question: Can I change the tax rate on an existing manual tax calculator?
  - id: DELETE/manual_tax_calculators/manualTaxCalculatorId
    intent: Delete a manual tax calculator
    question: How do I remove a manual tax calculator I no longer use?
  phrasing_ops: 5
  slug: commerce-layer-manual-tax-calculators-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Markets API
  phrasing_intents:
  - id: GET/markets
    intent: List markets
    question: Which markets are set up in my store?
  - id: POST/markets
    intent: Create a market
    question: How do I add a new market to my store?
  - id: GET/markets/marketId
    intent: Retrieve a market
    question: How do I look up one market by ID?
  - id: PATCH/markets/marketId
    intent: Update a market
    question: How do I change the settings of an existing market?
  - id: DELETE/markets/marketId
    intent: Delete a market
    question: How do I delete a market?
  phrasing_ops: 5
  slug: commerce-layer-markets-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Membership Profiles API
  phrasing_intents:
  - id: GET/applicationMembershipId/membership_profile
    intent: Get the membership profile of an application membership
    question: What membership profile is linked to an application membership?
  - id: GET/membershipId/membership_profile
    intent: Get a membership's profile
    question: What is the profile attached to a membership?
  - id: POST/membership_profiles
    intent: Create a membership profile
    question: How do I create a membership profile?
  - id: GET/membership_profiles
    intent: List membership profiles
    question: Which membership profiles exist?
  - id: GET/membership_profiles/membershipProfileId
    intent: Retrieve a membership profile
    question: What are the details of a membership profile?
  - id: PATCH/membership_profiles/membershipProfileId
    intent: Update a membership profile
    question: How do I update a membership profile?
  - id: DELETE/membership_profiles/membershipProfileId
    intent: Delete a membership profile
    question: How do I delete a membership profile?
  phrasing_ops: 7
  slug: commerce-layer-membership-profiles-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Memberships API
  phrasing_intents:
  - id: GET/applicationMembershipId/membership
    intent: Get the membership behind an application membership
    question: Which membership does a given application membership belong to?
  - id: POST/memberships
    intent: Create a membership
    question: How do I add a new member to the organization?
  - id: GET/memberships
    intent: List all memberships
    question: What memberships exist in the organization?
  - id: GET/memberships/membershipId
    intent: Get a membership
    question: What role and status does a specific membership have?
  - id: PATCH/memberships/membershipId
    intent: Update a membership
    question: Can I change a member's role?
  - id: DELETE/memberships/membershipId
    intent: Delete a membership
    question: How do I remove a member from the organization?
  - id: POST/memberships/membershipId/resend
    intent: Resend a membership invitation
    question: How do I resend the invitation to a member?
  - id: GET/organizationId/memberships
    intent: List an organization's memberships
    question: Who are the members of a given organization?
  phrasing_ops: 9
  slug: commerce-layer-memberships-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Merchants API
  phrasing_intents:
  - id: GET/merchants
    intent: List all merchants
    question: Which merchants exist in my account?
  - id: POST/merchants
    intent: Create a merchant
    question: How do I add a new merchant?
  - id: GET/merchants/merchantId
    intent: Retrieve a merchant
    question: What details are stored for one merchant?
  - id: PATCH/merchants/merchantId
    intent: Update a merchant
    question: Can I edit an existing merchant?
  - id: DELETE/merchants/merchantId
    intent: Delete a merchant
    question: How do I remove a merchant?
  phrasing_ops: 5
  slug: commerce-layer-merchants-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Notifications API
  phrasing_intents:
  - id: GET/notifications
    intent: List all notifications
    question: Which notifications have been sent to my store?
  - id: POST/notifications
    intent: Send a notification
    question: How do I send a notification to a customer?
  - id: GET/notifications/notificationId
    intent: Get a notification
    question: What does a specific notification say?
  - id: PATCH/notifications/notificationId
    intent: Update a notification
    question: Can I edit an existing notification?
  - id: DELETE/notifications/notificationId
    intent: Delete a notification
    question: How do I delete a notification?
  phrasing_ops: 5
  slug: commerce-layer-notifications-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Order Amount Promotion Rules API
  phrasing_intents:
  - id: GET/order_amount_promotion_rules
    intent: List order amount promotion rules
    question: Which order amount promotion rules are set up for my store?
  - id: POST/order_amount_promotion_rules
    intent: Create an order amount promotion rule
    question: How do I give a discount when orders reach a certain amount?
  - id: GET/order_amount_promotion_rules/orderAmountPromotionRuleId
    intent: Retrieve an order amount promotion rule
    question: What are the conditions of one order amount promotion rule?
  - id: PATCH/order_amount_promotion_rules/orderAmountPromotionRuleId
    intent: Update an order amount promotion rule
    question: Can I change the amount threshold on an existing order amount rule?
  - id: DELETE/order_amount_promotion_rules/orderAmountPromotionRuleId
    intent: Delete an order amount promotion rule
    question: How do I remove an order amount promotion rule?
  phrasing_ops: 5
  slug: commerce-layer-order-amount-promotion-rules-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Order Copies API
  phrasing_intents:
  - id: GET/order_copies
    intent: List order copies
    question: Which order copies have been created?
  - id: POST/order_copies
    intent: Create an order copy
    question: How do I create a copy of an order?
  - id: GET/order_copies/orderCopyId
    intent: Retrieve an order copy
    question: Can I fetch one order copy by id?
  - id: PATCH/order_copies/orderCopyId
    intent: Update an order copy
    question: Can I edit an order copy?
  - id: DELETE/order_copies/orderCopyId
    intent: Delete an order copy
    question: How do I delete an order copy?
  phrasing_ops: 5
  slug: commerce-layer-order-copies-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Order Factories API
  phrasing_intents:
  - id: GET/order_factories
    intent: List order factories
    question: Which order factories are available for my store?
  - id: GET/order_factories/orderFactoryId
    intent: Get an order factory
    question: How do I look up one order factory by ID?
  phrasing_ops: 2
  slug: commerce-layer-order-factories-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Order Subscription Items API
  phrasing_intents:
  - id: GET/order_subscription_items
    intent: List order subscription items
    question: Which items are included in my order subscriptions?
  - id: POST/order_subscription_items
    intent: Add an item to an order subscription
    question: How do I add a product to a customer's recurring order?
  - id: GET/order_subscription_items/orderSubscriptionItemId
    intent: Get an order subscription item
    question: What product and quantity does a specific subscription item contain?
  - id: PATCH/order_subscription_items/orderSubscriptionItemId
    intent: Update an order subscription item
    question: Can I change the quantity of an item in an order subscription?
  - id: DELETE/order_subscription_items/orderSubscriptionItemId
    intent: Remove an item from an order subscription
    question: How do I remove a product from a customer's recurring order?
  phrasing_ops: 5
  slug: commerce-layer-order-subscription-items-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Order Subscriptions API
  phrasing_intents:
  - id: GET/order_subscriptions
    intent: List order subscriptions
    question: Which recurring order subscriptions are set up in my store?
  - id: POST/order_subscriptions
    intent: Create an order subscription
    question: How do I set up a recurring order subscription?
  - id: GET/order_subscriptions/orderSubscriptionId
    intent: Retrieve an order subscription
    question: What are the details of one order subscription?
  - id: PATCH/order_subscriptions/orderSubscriptionId
    intent: Update an order subscription
    question: Can I change the settings of an existing order subscription?
  - id: DELETE/order_subscriptions/orderSubscriptionId
    intent: Delete an order subscription
    question: How do I cancel a recurring order subscription?
  phrasing_ops: 5
  slug: commerce-layer-order-subscriptions-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Orders API
  phrasing_intents:
  - id: GET/orders
    intent: List all orders
    question: Which orders have been placed in my store?
  - id: POST/orders
    intent: Create an order
    question: How do I create a new order for a customer?
  - id: GET/orders/orderId
    intent: Retrieve an order
    question: How do I look up one order by its ID?
  - id: PATCH/orders/orderId
    intent: Update an order
    question: How do I change the status of an existing order?
  - id: DELETE/orders/orderId
    intent: Delete an order
    question: Can I delete an order that was placed by mistake?
  - id: POST/orders/breakdown
    intent: Break down order totals by a field
    question: How do I break down order totals by customer or date?
  - id: POST/orders/date_breakdown
    intent: Summarize order metrics by time
    question: How do I see order totals grouped by day, week or month?
  - id: POST/orders/stats
    intent: Get summary statistics on orders
    question: What is the average, highest and lowest order total?
  phrasing_ops: 10
  slug: commerce-layer-orders-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Organization API
  phrasing_intents:
  - id: GET/organization/organizationId
    intent: Get my organization
    question: What are the details of my organization?
  phrasing_ops: 1
  slug: commerce-layer-organization-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Organizations API
  phrasing_intents:
  - id: GET/apiCredentialId/organization
    intent: Get the organization behind an API credential
    question: Which organization does a given API credential belong to?
  - id: GET/applicationMembershipId/organization
    intent: Get the organization behind an application membership
    question: Which organization is an application membership linked to?
  - id: GET/membershipId/organization
    intent: Get the organization behind a membership
    question: Which organization is a user membership attached to?
  - id: GET/membershipProfileId/organization
    intent: Get the organization behind a membership profile
    question: Which organization does a membership profile belong to?
  - id: POST/organizations
    intent: Create an organization
    question: How do I create a new organization?
  - id: GET/organizations
    intent: List all organizations
    question: What organizations exist in my account?
  - id: GET/organizations/organizationId
    intent: Retrieve an organization
    question: How do I look up one organization by ID?
  - id: PATCH/organizations/organizationId
    intent: Update an organization
    question: How do I rename or change an organization?
  phrasing_ops: 11
  slug: commerce-layer-organizations-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Packages API
  phrasing_intents:
  - id: GET/packages
    intent: List all packages
    question: Which packages are available in my account?
  - id: POST/packages
    intent: Create a package
    question: How do I add a new package?
  - id: GET/packages/packageId
    intent: Retrieve a package
    question: How do I look up one package?
  - id: PATCH/packages/packageId
    intent: Update a package
    question: How do I edit an existing package?
  - id: DELETE/packages/packageId
    intent: Delete a package
    question: How do I delete a package?
  phrasing_ops: 5
  slug: commerce-layer-packages-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Parcel Line Items API
  phrasing_intents:
  - id: GET/parcel_line_items
    intent: List parcel line items
    question: Which line items are on a parcel?
  - id: POST/parcel_line_items
    intent: Add a line item to a parcel
    question: How do I add a line item to a parcel?
  - id: GET/parcel_line_items/parcelLineItemId
    intent: Get a parcel line item
    question: What does one parcel line item contain?
  - id: PATCH/parcel_line_items/parcelLineItemId
    intent: Update a parcel line item
    question: Can I change a line item on a parcel?
  - id: DELETE/parcel_line_items/parcelLineItemId
    intent: Remove a parcel line item
    question: How do I remove a line item from a parcel?
  phrasing_ops: 5
  slug: commerce-layer-parcel-line-items-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Parcels API
  phrasing_intents:
  - id: GET/parcels
    intent: List parcels
    question: Which parcels have been created for my orders?
  - id: POST/parcels
    intent: Create a parcel
    question: How do I record a parcel for a shipment?
  - id: GET/parcels/parcelId
    intent: Retrieve a parcel
    question: What tracking details are on a specific parcel?
  - id: PATCH/parcels/parcelId
    intent: Update a parcel
    question: Can I change the tracking number on an existing parcel?
  - id: DELETE/parcels/parcelId
    intent: Delete a parcel
    question: Can I remove a parcel I created by mistake?
  phrasing_ops: 5
  slug: commerce-layer-parcels-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Payment Gateways API
  phrasing_intents:
  - id: GET/payment_gateways
    intent: List payment gateways
    question: Which payment gateways are available for checkout?
  - id: GET/payment_gateways/paymentGatewayId
    intent: Retrieve a payment gateway
    question: How do I get the details of one payment gateway?
  phrasing_ops: 2
  slug: commerce-layer-payment-gateways-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Payment Methods API
  phrasing_intents:
  - id: GET/payment_methods
    intent: List stored payment methods
    question: Which payment methods are saved on a customer's account?
  - id: POST/payment_methods
    intent: Add a payment method to a customer
    question: How do I save a new card or bank account for a shopper?
  - id: GET/payment_methods/paymentMethodId
    intent: Retrieve a payment method
    question: What are the details of one saved payment method?
  - id: PATCH/payment_methods/paymentMethodId
    intent: Update a payment method
    question: Can I change the details of a saved payment method?
  - id: DELETE/payment_methods/paymentMethodId
    intent: Remove a payment method
    question: How do I remove a card or bank account from a customer?
  phrasing_ops: 5
  slug: commerce-layer-payment-methods-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Payment Options API
  phrasing_intents:
  - id: GET/payment_options
    intent: List payment options
    question: Which payment options are available to my customers?
  - id: POST/payment_options
    intent: Create a payment option
    question: How do I add a new payment option for my store?
  - id: GET/payment_options/paymentOptionId
    intent: Retrieve a payment option
    question: How do I look up one payment option by ID?
  - id: PATCH/payment_options/paymentOptionId
    intent: Update a payment option
    question: How do I change the settings of an existing payment option?
  - id: DELETE/payment_options/paymentOptionId
    intent: Delete a payment option
    question: How do I remove a payment option I no longer accept?
  phrasing_ops: 5
  slug: commerce-layer-payment-options-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Paypal Gateways API
  phrasing_intents:
  - id: GET/paypal_gateways
    intent: List PayPal gateways
    question: Which PayPal gateways are configured on my store?
  - id: POST/paypal_gateways
    intent: Create a PayPal gateway
    question: How do I add a PayPal gateway to accept payments?
  - id: GET/paypal_gateways/paypalGatewayId
    intent: Retrieve a PayPal gateway
    question: What are the settings of one PayPal gateway?
  - id: PATCH/paypal_gateways/paypalGatewayId
    intent: Update a PayPal gateway
    question: Can I change the settings of an existing PayPal gateway?
  - id: DELETE/paypal_gateways/paypalGatewayId
    intent: Delete a PayPal gateway
    question: How do I remove a PayPal gateway?
  phrasing_ops: 5
  slug: commerce-layer-paypal-gateways-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Paypal Payments API
  phrasing_intents:
  - id: GET/paypal_payments
    intent: List PayPal payments
    question: Which PayPal payments have been made on my store?
  - id: POST/paypal_payments
    intent: Create a PayPal payment
    question: How do I take a PayPal payment for an order?
  - id: GET/paypal_payments/paypalPaymentId
    intent: Retrieve a PayPal payment
    question: What are the details of one PayPal payment?
  - id: PATCH/paypal_payments/paypalPaymentId
    intent: Update a PayPal payment
    question: Can I update an existing PayPal payment?
  - id: DELETE/paypal_payments/paypalPaymentId
    intent: Delete a PayPal payment
    question: Can I delete a PayPal payment that was created by mistake?
  phrasing_ops: 5
  slug: commerce-layer-paypal-payments-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Percentage Discount Promotions API
  phrasing_intents:
  - id: GET/percentage_discount_promotions
    intent: List percentage discount promotions
    question: Which percentage discount promotions are set up on my store?
  - id: POST/percentage_discount_promotions
    intent: Create a percentage discount promotion
    question: How do I create a promotion that gives customers a percentage off?
  - id: GET/percentage_discount_promotions/percentageDiscountPromotionId
    intent: Retrieve a percentage discount promotion
    question: What are the details of one percentage discount promotion?
  - id: PATCH/percentage_discount_promotions/percentageDiscountPromotionId
    intent: Update a percentage discount promotion
    question: Can I change the settings of an existing percentage discount promotion?
  - id: DELETE/percentage_discount_promotions/percentageDiscountPromotionId
    intent: Delete a percentage discount promotion
    question: How do I remove a percentage discount promotion?
  phrasing_ops: 5
  slug: commerce-layer-percentage-discount-promotions-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Permissions API
  phrasing_intents:
  - id: GET/organizationId/permissions
    intent: List an organization's permissions
    question: Which permissions are assigned to a particular organization?
  - id: POST/permissions
    intent: Create a permission
    question: How do I create a new permission for an organization?
  - id: GET/permissions
    intent: List all permissions
    question: What permission names exist in the platform?
  - id: GET/permissions/permissionId
    intent: Retrieve a permission
    question: How do I look up one permission by ID?
  - id: PATCH/permissions/permissionId
    intent: Update a permission
    question: How do I change an existing permission?
  - id: GET/roleId/permissions
    intent: List a role's permissions
    question: Which permissions does a given role have?
  phrasing_ops: 6
  slug: commerce-layer-permissions-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Pickups API
  phrasing_intents:
  - id: GET/pickups
    intent: List pickup locations
    question: Which pickup locations are available for my customers?
  - id: GET/pickups/pickupId
    intent: Retrieve a pickup location
    question: What are the details of a specific pickup location?
  phrasing_ops: 2
  slug: commerce-layer-pickups-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Price Frequency Tiers API
  phrasing_intents:
  - id: GET/price_frequency_tiers
    intent: List price frequency tiers
    question: What frequency tiers are available for a price?
  - id: POST/price_frequency_tiers
    intent: Create a price frequency tier
    question: How do I add a frequency tier to a price?
  - id: GET/price_frequency_tiers/priceFrequencyTierId
    intent: Get a price frequency tier
    question: Can I look up the frequency tier of a item price?
  - id: PATCH/price_frequency_tiers/priceFrequencyTierId
    intent: Update a price frequency tier
    question: How do I change an existing frequency tier on a price?
  - id: DELETE/price_frequency_tiers/priceFrequencyTierId
    intent: Delete a price frequency tier
    question: How do I remove a frequency tier from a price?
  phrasing_ops: 5
  slug: commerce-layer-price-frequency-tiers-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Price List Schedulers API
  phrasing_intents:
  - id: GET/price_list_schedulers
    intent: List price list schedulers
    question: Which price list schedulers are set up to change prices automatically?
  - id: POST/price_list_schedulers
    intent: Create a price list scheduler
    question: How do I schedule a price list change to go live at a set time?
  - id: GET/price_list_schedulers/priceListSchedulerId
    intent: Retrieve a price list scheduler
    question: What are the settings of one price list scheduler?
  - id: PATCH/price_list_schedulers/priceListSchedulerId
    intent: Update a price list scheduler
    question: Can I change the schedule of an existing price list scheduler?
  - id: DELETE/price_list_schedulers/priceListSchedulerId
    intent: Delete a price list scheduler
    question: How do I stop a price list scheduler from running?
  phrasing_ops: 5
  slug: commerce-layer-price-list-schedulers-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Price Lists API
  phrasing_intents:
  - id: GET/price_lists
    intent: List price lists
    question: Which price lists exist in my store?
  - id: POST/price_lists
    intent: Create a price list
    question: How do I create a new price list for my store?
  - id: GET/price_lists/priceListId
    intent: Retrieve a price list
    question: What are the details of one price list?
  - id: PATCH/price_lists/priceListId
    intent: Update a price list
    question: Can I change the name or settings of an existing price list?
  - id: DELETE/price_lists/priceListId
    intent: Delete a price list
    question: How do I delete a price list?
  phrasing_ops: 5
  slug: commerce-layer-price-lists-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Price Tiers API
  phrasing_intents:
  - id: GET/price_tiers
    intent: List price tiers
    question: What price tiers are defined for my catalog?
  - id: GET/price_tiers/priceTierId
    intent: Get a price tier
    question: How do I look up one price tier by id?
  phrasing_ops: 2
  slug: commerce-layer-price-tiers-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Price Volume Tiers API
  phrasing_intents:
  - id: GET/price_volume_tiers
    intent: List price volume tiers
    question: What volume tiers are set up for a price?
  - id: POST/price_volume_tiers
    intent: Create a price volume tier
    question: How do I add a volume tier to a price?
  - id: GET/price_volume_tiers/priceVolumeTierId
    intent: Retrieve a price volume tier
    question: What quantity and price does one tier cover?
  - id: PATCH/price_volume_tiers/priceVolumeTierId
    intent: Update a price volume tier
    question: Can I change the quantity or price of an existing tier?
  - id: DELETE/price_volume_tiers/priceVolumeTierId
    intent: Delete a price volume tier
    question: How do I remove a tier from a price?
  phrasing_ops: 5
  slug: commerce-layer-price-volume-tiers-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Prices API
  phrasing_intents:
  - id: GET/prices
    intent: List all prices
    question: What prices are set up in my store?
  - id: POST/prices
    intent: Create a price
    question: How do I add a new price for a product?
  - id: GET/prices/priceId
    intent: Retrieve a price
    question: What is the amount and currency of one price?
  - id: PATCH/prices/priceId
    intent: Update a price
    question: How do I change an existing price?
  - id: DELETE/prices/priceId
    intent: Delete a price
    question: How do I remove a price?
  phrasing_ops: 5
  slug: commerce-layer-prices-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Promotion Rules API
  phrasing_intents:
  - id: GET/promotion_rules
    intent: List promotion rules
    question: Which promotion rules are configured in my store?
  - id: GET/promotion_rules/promotionRuleId
    intent: Retrieve a promotion rule
    question: How do I look up one promotion rule by id?
  phrasing_ops: 2
  slug: commerce-layer-promotion-rules-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Promotions API
  phrasing_intents:
  - id: GET/promotions
    intent: List all promotions
    question: Which promotions are currently active in my store?
  - id: GET/promotions/promotionId
    intent: Retrieve a promotion
    question: How do I look up one promotion by its ID?
  phrasing_ops: 2
  slug: commerce-layer-promotions-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Recurring Order Copies API
  phrasing_intents:
  - id: GET/recurring_order_copies
    intent: List recurring order copies
    question: Which recurring order copies have been created?
  - id: POST/recurring_order_copies
    intent: Create a recurring order copy
    question: How do I copy a recurring order for a customer?
  - id: GET/recurring_order_copies/recurringOrderCopyId
    intent: Retrieve a recurring order copy
    question: What are the details of one recurring order copy?
  - id: PATCH/recurring_order_copies/recurringOrderCopyId
    intent: Update a recurring order copy
    question: Can I edit a recurring order copy?
  - id: DELETE/recurring_order_copies/recurringOrderCopyId
    intent: Delete a recurring order copy
    question: How do I delete a recurring order copy?
  phrasing_ops: 5
  slug: commerce-layer-recurring-order-copies-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Refunds API
  phrasing_intents:
  - id: GET/refunds
    intent: List refunds
    question: Which refunds have been issued on my store?
  - id: GET/refunds/refundId
    intent: Retrieve a refund
    question: What is the status of a specific refund?
  - id: PATCH/refunds/refundId
    intent: Update a refund
    question: Can I update the metadata on a refund?
  phrasing_ops: 3
  slug: commerce-layer-refunds-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Reserved Stocks API
  phrasing_intents:
  - id: GET/reserved_stocks
    intent: List reserved stock
    question: Which stock is reserved for a customer's order?
  - id: GET/reserved_stocks/reservedStockId
    intent: Retrieve a reserved stock
    question: How do I look up one reserved stock by id?
  phrasing_ops: 2
  slug: commerce-layer-reserved-stocks-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Resource Errors API
  phrasing_intents:
  - id: GET/resource_errors
    intent: List resource errors
    question: Which resource errors have been recorded?
  - id: GET/resource_errors/resourceErrorId
    intent: Retrieve a resource error
    question: What details are recorded for one resource error?
  phrasing_ops: 2
  slug: commerce-layer-resource-errors-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Return Line Items API
  phrasing_intents:
  - id: GET/return_line_items
    intent: List return line items
    question: Which line items have been returned in a return?
  - id: POST/return_line_items
    intent: Create a return line item
    question: How do I record a returned item on a return?
  - id: GET/return_line_items/returnLineItemId
    intent: Retrieve a return line item
    question: What are the details of one return line item?
  - id: PATCH/return_line_items/returnLineItemId
    intent: Update a return line item
    question: Can I edit a returned item on a return?
  - id: DELETE/return_line_items/returnLineItemId
    intent: Delete a return line item
    question: How do I remove a returned item from a return?
  phrasing_ops: 5
  slug: commerce-layer-return-line-items-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Returns API
  phrasing_intents:
  - id: GET/returns
    intent: List all returns
    question: Which customer returns have been processed?
  - id: POST/returns
    intent: Create a return
    question: How do I open a return for a customer order?
  - id: GET/returns/returnId
    intent: Retrieve a return
    question: What is the status of a specific return?
  - id: PATCH/returns/returnId
    intent: Update a return
    question: How do I update the status of an existing return?
  - id: DELETE/returns/returnId
    intent: Delete a return
    question: Can I delete a return I created by mistake?
  - id: POST/returns/breakdown
    intent: Break down returns by field
    question: How are my returns distributed across a field?
  - id: POST/returns/date_breakdown
    intent: Break down return metrics over time intervals
    question: How many returns have been issued each month?
  - id: POST/returns/stats
    intent: Get statistics on returns
    question: What is the average value of my returns?
  phrasing_ops: 10
  slug: commerce-layer-returns-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Roles API
  phrasing_intents:
  - id: GET/apiCredentialId/role
    intent: Get the role of an API credential
    question: Which role is assigned to a particular API credential?
  - id: GET/applicationMembershipId/role
    intent: Get the role of an application membership
    question: What role does a user have in an application?
  - id: GET/membershipId/role
    intent: Look up a membership's role
    question: Which role is a given membership assigned?
  - id: GET/organizationId/roles
    intent: List roles in an organization
    question: What roles exist in an organization?
  - id: GET/permissionId/role
    intent: Get the role of a permission
    question: Which role is tied to a given permission?
  - id: POST/roles
    intent: Create a role
    question: How do I create a new role?
  - id: GET/roles
    intent: List all roles
    question: What roles are available in the system?
  - id: GET/roles/roleId
    intent: Retrieve a role
    question: What are the details of a specific role?
  phrasing_ops: 9
  slug: commerce-layer-roles-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Satispay Gateways API
  phrasing_intents:
  - id: GET/satispay_gateways
    intent: List Satispay gateways
    question: Which Satispay payment gateways are configured?
  - id: POST/satispay_gateways
    intent: Create a Satispay gateway
    question: How do I add a Satispay payment gateway?
  - id: GET/satispay_gateways/satispayGatewayId
    intent: Retrieve a Satispay gateway
    question: What are the details of one Satispay gateway?
  - id: PATCH/satispay_gateways/satispayGatewayId
    intent: Update a Satispay gateway
    question: Can I change the settings of an existing Satispay gateway?
  - id: DELETE/satispay_gateways/satispayGatewayId
    intent: Delete a Satispay gateway
    question: How do I remove a Satispay payment gateway?
  phrasing_ops: 5
  slug: commerce-layer-satispay-gateways-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Satispay Payments API
  phrasing_intents:
  - id: GET/satispay_payments
    intent: List Satispay payments
    question: Which Satispay payments have been made?
  - id: POST/satispay_payments
    intent: Create a Satispay payment
    question: How do I create a Satispay payment for a customer?
  - id: GET/satispay_payments/satispayPaymentId
    intent: Retrieve a Satispay payment
    question: What are the details of a Satispay payment?
  - id: PATCH/satispay_payments/satispayPaymentId
    intent: Update a Satispay payment
    question: How do I update an existing Satispay payment?
  - id: DELETE/satispay_payments/satispayPaymentId
    intent: Delete a Satispay payment
    question: Can I delete a Satispay payment?
  phrasing_ops: 5
  slug: commerce-layer-satispay-payments-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Shipments API
  phrasing_intents:
  - id: GET/shipments
    intent: List all shipments
    question: Which shipments have been created in my store?
  - id: POST/shipments
    intent: Create a shipment
    question: How do I create a new shipment for an order?
  - id: GET/shipments/shipmentId
    intent: Retrieve a shipment
    question: What are the details of one shipment?
  - id: PATCH/shipments/shipmentId
    intent: Update a shipment
    question: How do I update an existing shipment?
  - id: DELETE/shipments/shipmentId
    intent: Delete a shipment
    question: Can I delete a shipment that was created by mistake?
  phrasing_ops: 5
  slug: commerce-layer-shipments-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Shipping Categories API
  phrasing_intents:
  - id: GET/shipping_categories
    intent: List shipping categories
    question: What shipping categories are set up for my store?
  - id: POST/shipping_categories
    intent: Create a shipping category
    question: How do I add a new shipping category?
  - id: GET/shipping_categories/shippingCategoryId
    intent: Retrieve a shipping category
    question: What are the details of one shipping category?
  - id: PATCH/shipping_categories/shippingCategoryId
    intent: Update a shipping category
    question: Can I rename or edit an existing shipping category?
  - id: DELETE/shipping_categories/shippingCategoryId
    intent: Delete a shipping category
    question: How do I remove a shipping category?
  phrasing_ops: 5
  slug: commerce-layer-shipping-categories-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Shipping Method Tiers API
  phrasing_intents:
  - id: GET/shipping_method_tiers
    intent: List shipping method tiers
    question: Which shipping method tiers are available for my carriers?
  - id: GET/shipping_method_tiers/shippingMethodTierId
    intent: Retrieve a shipping method tier
    question: How do I look up one shipping tier by ID?
  phrasing_ops: 2
  slug: commerce-layer-shipping-method-tiers-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Shipping Methods API
  phrasing_intents:
  - id: GET/shipping_methods
    intent: List shipping methods
    question: Which shipping methods are available for my store?
  - id: POST/shipping_methods
    intent: Create a shipping method
    question: How do I add a new delivery option like free shipping?
  - id: GET/shipping_methods/shippingMethodId
    intent: Retrieve a shipping method
    question: What are the details of one shipping method?
  - id: PATCH/shipping_methods/shippingMethodId
    intent: Update a shipping method
    question: Can I change the name or carrier of an existing shipping method?
  - id: DELETE/shipping_methods/shippingMethodId
    intent: Delete a shipping method
    question: How do I remove a shipping method I no longer offer?
  phrasing_ops: 5
  slug: commerce-layer-shipping-methods-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Shipping Weight Tiers API
  phrasing_intents:
  - id: GET/shipping_weight_tiers
    intent: List shipping weight tiers
    question: What weight tiers are configured for shipping?
  - id: POST/shipping_weight_tiers
    intent: Create a shipping weight tier
    question: How do I add a new weight tier for shipping?
  - id: GET/shipping_weight_tiers/shippingWeightTierId
    intent: Retrieve a shipping weight tier
    question: What are the details of one shipping weight tier?
  - id: PATCH/shipping_weight_tiers/shippingWeightTierId
    intent: Update a shipping weight tier
    question: Can I change an existing shipping weight tier?
  - id: DELETE/shipping_weight_tiers/shippingWeightTierId
    intent: Delete a shipping weight tier
    question: How do I remove a shipping weight tier?
  phrasing_ops: 5
  slug: commerce-layer-shipping-weight-tiers-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Shipping Zones API
  phrasing_intents:
  - id: GET/shipping_zones
    intent: List shipping zones
    question: Which shipping zones are set up for my store?
  - id: POST/shipping_zones
    intent: Create a shipping zone
    question: How do I define a new delivery zone?
  - id: GET/shipping_zones/shippingZoneId
    intent: Retrieve a shipping zone
    question: What are the settings of one shipping zone?
  - id: PATCH/shipping_zones/shippingZoneId
    intent: Update a shipping zone
    question: Can I change an existing shipping zone?
  - id: DELETE/shipping_zones/shippingZoneId
    intent: Delete a shipping zone
    question: How do I remove a shipping zone?
  phrasing_ops: 5
  slug: commerce-layer-shipping-zones-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: singleton resource
  name: Commerce Layer Singleton API
  phrasing_intents:
  - id: GET/user
    intent: Get the current user
    question: Who is the user I'm authenticated as?
  - id: PATCH/user
    intent: Update the current user
    question: How do I change my own user profile?
  phrasing_ops: 2
  slug: commerce-layer-singleton-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Sku List Items API
  phrasing_intents:
  - id: GET/sku_list_items
    intent: List items in a SKU list
    question: What SKUs are in my SKU list?
  - id: POST/sku_list_items
    intent: Add an item to a SKU list
    question: How do I add a product to a SKU list?
  - id: GET/sku_list_items/skuListItemId
    intent: Get one SKU list item
    question: How do I look up a single SKU list item?
  - id: PATCH/sku_list_items/skuListItemId
    intent: Update a SKU list item
    question: How do I edit an item on a SKU list?
  - id: DELETE/sku_list_items/skuListItemId
    intent: Remove an item from a SKU list
    question: How do I remove a product from a SKU list?
  phrasing_ops: 5
  slug: commerce-layer-sku-list-items-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Sku List Promotion Rules API
  phrasing_intents:
  - id: GET/sku_list_promotion_rules
    intent: List SKU list promotion rules
    question: Which promotion rules apply to a list of SKUs?
  - id: POST/sku_list_promotion_rules
    intent: Create a SKU list promotion rule
    question: How do I make a promotion that applies to a list of SKUs?
  - id: GET/sku_list_promotion_rules/skuListPromotionRuleId
    intent: Retrieve a SKU list promotion rule
    question: What does a specific SKU list promotion rule contain?
  - id: PATCH/sku_list_promotion_rules/skuListPromotionRuleId
    intent: Update a SKU list promotion rule
    question: Can I change an existing SKU list promotion rule?
  - id: DELETE/sku_list_promotion_rules/skuListPromotionRuleId
    intent: Delete a SKU list promotion rule
    question: How do I remove a promotion rule from a list of SKUs?
  phrasing_ops: 5
  slug: commerce-layer-sku-list-promotion-rules-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Sku Lists API
  phrasing_intents:
  - id: GET/sku_lists
    intent: List SKU lists
    question: What SKU lists exist in my account?
  - id: POST/sku_lists
    intent: Create a SKU list
    question: How do I create a new SKU list for my products?
  - id: GET/sku_lists/skuListId
    intent: Retrieve a SKU list
    question: How do I view one SKU list?
  - id: PATCH/sku_lists/skuListId
    intent: Update a SKU list
    question: How do I edit an existing SKU list?
  - id: DELETE/sku_lists/skuListId
    intent: Delete a SKU list
    question: How do I delete a SKU list?
  phrasing_ops: 5
  slug: commerce-layer-sku-lists-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Sku Options API
  phrasing_intents:
  - id: GET/sku_options
    intent: List SKU options
    question: What SKU options are defined for my products?
  - id: POST/sku_options
    intent: Create a SKU option
    question: How do I add a new option like size or colour to my SKUs?
  - id: GET/sku_options/skuOptionId
    intent: Retrieve a SKU option
    question: What values does a particular SKU option have?
  - id: PATCH/sku_options/skuOptionId
    intent: Update a SKU option
    question: Can I change the values of an existing SKU option?
  - id: DELETE/sku_options/skuOptionId
    intent: Delete a SKU option
    question: How do I remove an option from my SKUs?
  phrasing_ops: 5
  slug: commerce-layer-sku-options-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Skus API
  phrasing_intents:
  - id: GET/skus
    intent: List all SKUs
    question: What SKUs are available in my store?
  - id: POST/skus
    intent: Create a SKU
    question: How do I add a new SKU for a product?
  - id: GET/skus/skuId
    intent: Retrieve a SKU
    question: How do I look up one SKU by its ID?
  - id: PATCH/skus/skuId
    intent: Update a SKU
    question: How do I change the price or description of an existing SKU?
  - id: DELETE/skus/skuId
    intent: Delete a SKU
    question: Can I delete a SKU I no longer sell?
  phrasing_ops: 5
  slug: commerce-layer-skus-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Stock Items API
  phrasing_intents:
  - id: GET/stock_items
    intent: List stock items
    question: Which stock items are available in my store?
  - id: POST/stock_items
    intent: Create a stock item
    question: How do I add a new item to stock?
  - id: GET/stock_items/stockItemId
    intent: Get a stock item
    question: What is the stock level of one item?
  - id: PATCH/stock_items/stockItemId
    intent: Update a stock item
    question: How do I change the stock level of an item?
  - id: DELETE/stock_items/stockItemId
    intent: Delete a stock item
    question: Can I remove an item from stock?
  phrasing_ops: 5
  slug: commerce-layer-stock-items-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Stock Line Items API
  phrasing_intents:
  - id: GET/stock_line_items
    intent: List stock line items
    question: Which stock line items exist for my inventory?
  - id: POST/stock_line_items
    intent: Create a stock line item
    question: How do I add a new stock line item to inventory?
  - id: GET/stock_line_items/stockLineItemId
    intent: Get a stock line item
    question: What is the quantity and location of one stock line item?
  - id: PATCH/stock_line_items/stockLineItemId
    intent: Update a stock line item
    question: How do I change the quantity of a stock line item?
  - id: DELETE/stock_line_items/stockLineItemId
    intent: Delete a stock line item
    question: How do I remove a stock line item from inventory?
  phrasing_ops: 5
  slug: commerce-layer-stock-line-items-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Stock Locations API
  phrasing_intents:
  - id: GET/stock_locations
    intent: List stock locations
    question: Which stock locations are set up in my Commerce Layer account?
  - id: POST/stock_locations
    intent: Create a stock location
    question: How do I add a new warehouse location?
  - id: GET/stock_locations/stockLocationId
    intent: Retrieve a stock location
    question: What are the details of one stock location?
  - id: PATCH/stock_locations/stockLocationId
    intent: Update a stock location
    question: Can I rename or reconfigure an existing warehouse location?
  - id: DELETE/stock_locations/stockLocationId
    intent: Delete a stock location
    question: How do I remove a warehouse location?
  phrasing_ops: 5
  slug: commerce-layer-stock-locations-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Stock Reservations API
  phrasing_intents:
  - id: GET/stock_reservations
    intent: List stock reservations
    question: Which stock reservations have been made on my inventory?
  - id: POST/stock_reservations
    intent: Reserve stock for an order
    question: How do I reserve stock for a customer's order?
  - id: GET/stock_reservations/stockReservationId
    intent: Get a stock reservation
    question: What does a particular stock reservation cover?
  - id: PATCH/stock_reservations/stockReservationId
    intent: Update a stock reservation
    question: Can I extend or reduce an existing stock reservation?
  - id: DELETE/stock_reservations/stockReservationId
    intent: Release a stock reservation
    question: How do I release reserved stock so it's available again?
  phrasing_ops: 5
  slug: commerce-layer-stock-reservations-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Stock Transfers API
  phrasing_intents:
  - id: GET/stock_transfers
    intent: List stock transfers
    question: Which stock transfers have been created?
  - id: POST/stock_transfers
    intent: Create a stock transfer
    question: How do I create a stock transfer?
  - id: GET/stock_transfers/stockTransferId
    intent: Retrieve a stock transfer
    question: Can I look up one stock transfer by ID?
  - id: PATCH/stock_transfers/stockTransferId
    intent: Update a stock transfer
    question: How do I update an existing stock transfer?
  - id: DELETE/stock_transfers/stockTransferId
    intent: Delete a stock transfer
    question: Can I delete a stock transfer?
  phrasing_ops: 5
  slug: commerce-layer-stock-transfers-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Stores API
  phrasing_intents:
  - id: GET/stores
    intent: List all stores
    question: Which stores exist in my account?
  - id: POST/stores
    intent: Create a store
    question: How do I create a new store?
  - id: GET/stores/storeId
    intent: Retrieve a store
    question: How do I look up one store by ID?
  - id: PATCH/stores/storeId
    intent: Update a store
    question: How do I update an existing store?
  - id: DELETE/stores/storeId
    intent: Delete a store
    question: How do I delete a store?
  phrasing_ops: 5
  slug: commerce-layer-stores-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Stripe Gateways API
  phrasing_intents:
  - id: GET/stripe_gateways
    intent: List Stripe gateways
    question: Which Stripe gateways are configured for my store?
  - id: POST/stripe_gateways
    intent: Create a Stripe gateway
    question: How do I add a new Stripe payment gateway?
  - id: GET/stripe_gateways/stripeGatewayId
    intent: Retrieve a Stripe gateway
    question: What are the settings of one Stripe gateway?
  - id: PATCH/stripe_gateways/stripeGatewayId
    intent: Update a Stripe gateway
    question: Can I change the settings of an existing Stripe gateway?
  - id: DELETE/stripe_gateways/stripeGatewayId
    intent: Delete a Stripe gateway
    question: How do I remove a Stripe payment gateway?
  phrasing_ops: 5
  slug: commerce-layer-stripe-gateways-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Stripe Payments API
  phrasing_intents:
  - id: GET/stripe_payments
    intent: List Stripe payments
    question: Which Stripe payments have been processed in my store?
  - id: POST/stripe_payments
    intent: Create a Stripe payment
    question: How do I create a payment through Stripe?
  - id: GET/stripe_payments/stripePaymentId
    intent: Retrieve a Stripe payment
    question: What are the details of one Stripe payment?
  - id: PATCH/stripe_payments/stripePaymentId
    intent: Update a Stripe payment
    question: Can I update an existing Stripe payment?
  - id: DELETE/stripe_payments/stripePaymentId
    intent: Delete a Stripe payment
    question: Can I delete a Stripe payment?
  phrasing_ops: 5
  slug: commerce-layer-stripe-payments-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Stripe Tax Accounts API
  phrasing_intents:
  - id: GET/stripe_tax_accounts
    intent: List Stripe tax accounts
    question: Which Stripe tax accounts are connected to my account?
  - id: POST/stripe_tax_accounts
    intent: Create a Stripe tax account
    question: How do I connect a new Stripe tax account?
  - id: GET/stripe_tax_accounts/stripeTaxAccountId
    intent: Retrieve a Stripe tax account
    question: What details are stored for one Stripe tax account?
  - id: PATCH/stripe_tax_accounts/stripeTaxAccountId
    intent: Update a Stripe tax account
    question: Can I edit the details of an existing Stripe tax account?
  - id: DELETE/stripe_tax_accounts/stripeTaxAccountId
    intent: Delete a Stripe tax account
    question: How do I disconnect a Stripe tax account?
  phrasing_ops: 5
  slug: commerce-layer-stripe-tax-accounts-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Subscription Models API
  phrasing_intents:
  - id: GET/subscription_models
    intent: List subscription models
    question: Which subscription models are available for my store?
  - id: POST/subscription_models
    intent: Create a subscription model
    question: How do I add a new subscription model?
  - id: GET/subscription_models/subscriptionModelId
    intent: Retrieve a subscription model
    question: Can I look up one subscription model by id?
  - id: PATCH/subscription_models/subscriptionModelId
    intent: Update a subscription model
    question: Can I change an existing subscription model?
  - id: DELETE/subscription_models/subscriptionModelId
    intent: Delete a subscription model
    question: How do I remove a subscription model?
  phrasing_ops: 5
  slug: commerce-layer-subscription-models-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Tags API
  phrasing_intents:
  - id: GET/tags
    intent: List all tags
    question: What tags have been defined in my store?
  - id: POST/tags
    intent: Create a tag
    question: How do I create a new tag for products?
  - id: GET/tags/tagId
    intent: Retrieve a tag
    question: What is the name of a specific tag?
  - id: PATCH/tags/tagId
    intent: Update a tag
    question: Can I rename an existing tag?
  - id: DELETE/tags/tagId
    intent: Delete a tag
    question: How do I delete a tag I no longer use?
  phrasing_ops: 5
  slug: commerce-layer-tags-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Talon One Accounts API
  phrasing_intents:
  - id: GET/talon_one_accounts
    intent: List Talon One accounts
    question: Which Talon One accounts are connected to my account?
  - id: POST/talon_one_accounts
    intent: Create a Talon One account
    question: How do I connect a new Talon One account to my account?
  - id: GET/talon_one_accounts/talonOneAccountId
    intent: Retrieve a Talon One account
    question: What are the details of one Talon One account?
  - id: PATCH/talon_one_accounts/talonOneAccountId
    intent: Update a Talon One account
    question: Can I change the details of an existing Talon One account?
  - id: DELETE/talon_one_accounts/talonOneAccountId
    intent: Delete a Talon One account
    question: How do I disconnect a Talon One account?
  phrasing_ops: 5
  slug: commerce-layer-talon-one-accounts-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Tax Calculators API
  phrasing_intents:
  - id: GET/tax_calculators
    intent: List tax calculators
    question: Which tax calculators are available for my store?
  - id: GET/tax_calculators/taxCalculatorId
    intent: Retrieve a tax calculator
    question: How do I look up one tax calculator by ID?
  phrasing_ops: 2
  slug: commerce-layer-tax-calculators-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Tax Categories API
  phrasing_intents:
  - id: GET/tax_categories
    intent: List tax categories
    question: Which tax categories are defined in my store?
  - id: POST/tax_categories
    intent: Create a tax category
    question: How do I define a new tax category for my products?
  - id: GET/tax_categories/taxCategoryId
    intent: Retrieve a tax category
    question: What are the details of one tax category?
  - id: PATCH/tax_categories/taxCategoryId
    intent: Update a tax category
    question: Can I change the description of an existing tax category?
  - id: DELETE/tax_categories/taxCategoryId
    intent: Delete a tax category
    question: How do I remove a tax category I no longer use?
  phrasing_ops: 5
  slug: commerce-layer-tax-categories-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Tax Rules API
  phrasing_intents:
  - id: GET/tax_rules
    intent: List tax rules
    question: Which tax rules are configured for my store?
  - id: POST/tax_rules
    intent: Create a tax rule
    question: How do I add a new tax rule for a region?
  - id: GET/tax_rules/taxRuleId
    intent: Retrieve a tax rule
    question: What are the settings of one tax rule?
  - id: PATCH/tax_rules/taxRuleId
    intent: Update a tax rule
    question: Can I change an existing tax rule?
  - id: DELETE/tax_rules/taxRuleId
    intent: Delete a tax rule
    question: How do I remove a tax rule?
  phrasing_ops: 5
  slug: commerce-layer-tax-rules-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Taxjar Accounts API
  phrasing_intents:
  - id: GET/taxjar_accounts
    intent: List TaxJar accounts
    question: Which TaxJar accounts are connected to my store?
  - id: POST/taxjar_accounts
    intent: Connect a TaxJar account
    question: How do I connect my TaxJar account to Commerce Layer?
  - id: GET/taxjar_accounts/taxjarAccountId
    intent: Get a TaxJar account
    question: What is the status of one of my TaxJar accounts?
  - id: PATCH/taxjar_accounts/taxjarAccountId
    intent: Update a TaxJar account
    question: Can I change the settings of an existing TaxJar account?
  - id: DELETE/taxjar_accounts/taxjarAccountId
    intent: Disconnect a TaxJar account
    question: How do I disconnect a TaxJar account?
  phrasing_ops: 5
  slug: commerce-layer-taxjar-accounts-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Transactions API
  phrasing_intents:
  - id: GET/transactions
    intent: List all transactions
    question: What transactions have been processed on my store?
  - id: GET/transactions/transactionId
    intent: Retrieve one transaction
    question: How do I look up a single transaction by id?
  phrasing_ops: 2
  slug: commerce-layer-transactions-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: Operations with usage resource
  name: Commerce Layer Usage API
  phrasing_intents:
  - id: POST/usage/date_breakdown
    intent: Break down usage by date
    question: How has my usage broken down by day or month?
  - id: POST/usage/search
    intent: Search usage records
    question: Which usage records match a search query?
  phrasing_ops: 2
  slug: commerce-layer-usage-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: The user API from Commerce Layer — 1 operation(s) for user.
  name: Commerce Layer User API
  phrasing_intents:
  - id: GET/user
    intent: Get the current user
    question: Who am I logged in as?
  - id: PATCH/user
    intent: Update the current user
    question: How do I change my own user profile?
  phrasing_ops: 2
  slug: commerce-layer-user-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Users API
  phrasing_intents:
  - id: GET/identityProviderId/user
    intent: Get the user of an identity provider
    question: Which user is linked to an identity provider?
  phrasing_ops: 1
  slug: commerce-layer-users-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Versions API
  phrasing_intents:
  - id: GET/membershipId/versions
    intent: List versions of a membership
    question: Which versions exist for a given membership?
  - id: GET/permissionId/versions
    intent: List versions of a permission
    question: Which versions exist for a given permission?
  - id: GET/roleId/versions
    intent: List versions of a role
    question: Which versions exist for a given role?
  - id: GET/versions
    intent: List all versions
    question: What versions of the API are available?
  - id: GET/versions/versionId
    intent: Retrieve an API version
    question: What does a specific API version contain?
  phrasing_ops: 5
  slug: commerce-layer-versions-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Vertex Accounts API
  phrasing_intents:
  - id: GET/vertex_accounts
    intent: List Vertex accounts
    question: Which Vertex accounts exist in my account?
  - id: POST/vertex_accounts
    intent: Create a Vertex account
    question: How do I create a new Vertex account?
  - id: GET/vertex_accounts/vertexAccountId
    intent: Retrieve a Vertex account
    question: What are the details of one Vertex account?
  - id: PATCH/vertex_accounts/vertexAccountId
    intent: Update a Vertex account
    question: How do I update an existing Vertex account?
  - id: DELETE/vertex_accounts/vertexAccountId
    intent: Delete a Vertex account
    question: How do I delete a Vertex account?
  phrasing_ops: 5
  slug: commerce-layer-vertex-accounts-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Voids API
  phrasing_intents:
  - id: GET/voids
    intent: List voids
    question: Which voids have been recorded on my account?
  - id: GET/voids/voidId
    intent: Retrieve a void
    question: How do I look up one void by its ID?
  - id: PATCH/voids/voidId
    intent: Update a void
    question: Can I update an existing void?
  phrasing_ops: 3
  slug: commerce-layer-voids-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Webhooks API
  phrasing_intents:
  - id: GET/webhooks
    intent: List webhooks
    question: Which webhooks are registered on my store?
  - id: POST/webhooks
    intent: Create a webhook
    question: How do I register a new webhook endpoint?
  - id: GET/webhooks/webhookId
    intent: Retrieve a webhook
    question: What URL and events does a specific webhook listen for?
  - id: PATCH/webhooks/webhookId
    intent: Update a webhook
    question: Can I change the URL of an existing webhook?
  - id: DELETE/webhooks/webhookId
    intent: Delete a webhook
    question: How do I stop a webhook from firing?
  phrasing_ops: 5
  slug: commerce-layer-webhooks-api
- baseURL: https://{your-organization-slug}.commercelayer.io/api
  baseurl_source: declared
  description: resource type
  name: Commerce Layer Wire Transfers API
  phrasing_intents:
  - id: GET/wire_transfers
    intent: List wire transfers
    question: Which wire transfers have been sent?
  - id: POST/wire_transfers
    intent: Create a wire transfer
    question: How do I send a wire transfer?
  - id: GET/wire_transfers/wireTransferId
    intent: Retrieve a wire transfer
    question: What is the status of a wire transfer?
  - id: PATCH/wire_transfers/wireTransferId
    intent: Update a wire transfer
    question: Can I update an existing wire transfer?
  - id: DELETE/wire_transfers/wireTransferId
    intent: Delete a wire transfer
    question: Can I delete a wire transfer?
  phrasing_ops: 5
  slug: commerce-layer-wire-transfers-api
arazzos:
- description: Add a SKU line item to an existing order and retrieve the created line item.
  name: Commerce Layer Add Line Item and Read It Back
  slug: commerce-layer-add-line-item-get-line-item-workflow
- description: Create an order, add a line item, read the order, and branch to place it only when it is in draft.
  name: Commerce Layer Build Cart and Branch on Order Status
  slug: commerce-layer-build-cart-branch-on-status-workflow
- description: Create a shipment for an order, mark it ready to ship, then ship it.
  name: Commerce Layer Create and Ship a Shipment
  slug: commerce-layer-create-and-ship-shipment-workflow
- description: Onboard a customer, save a customer address book entry, then open an order for them.
  name: Commerce Layer Create Customer, Address, and Order
  slug: commerce-layer-create-customer-address-order-workflow
- description: Create a customer, create an address, and link it as a customer address book entry.
  name: Commerce Layer Create Customer with Address Book Entry
  slug: commerce-layer-create-customer-with-address-book-workflow
- description: Create a market tied to merchant, price list, and inventory model, then add a payment method to it.
  name: Commerce Layer Create Market with Payment Method
  slug: commerce-layer-create-market-with-payment-method-workflow
- description: Create a draft order in a market, add a SKU line item to it, then read the order back.
  name: Commerce Layer Create Order and Add Line Item
  slug: commerce-layer-create-order-add-line-item-workflow
- description: Open a return against an order, add a return line item for an order line item, then request it.
  name: Commerce Layer Create Return with Line Item
  slug: commerce-layer-create-return-with-line-item-workflow
- description: Create a shipment for an order from a stock location, then advance it toward ready to ship.
  name: Commerce Layer Create Shipment for Order
  slug: commerce-layer-create-shipment-for-order-workflow
- description: Create a SKU under a shipping category, then create a price for it in a price list.
  name: Commerce Layer Create SKU and Price
  slug: commerce-layer-create-sku-and-price-workflow
- description: Create a SKU, create a price for it in a price list, then retrieve the SKU.
  name: Commerce Layer Create SKU, Price It, and Read SKU Back
  slug: commerce-layer-create-sku-price-and-get-workflow
- description: Open a guest order, add a SKU line item, then place the order in one flow.
  name: Commerce Layer Guest Order Add Line Item and Place
  slug: commerce-layer-guest-order-add-line-item-place-workflow
- description: Attach a payment method to an order and then transition the order to placed.
  name: Commerce Layer Add Payment Method and Place Order
  slug: commerce-layer-order-add-payment-method-place-workflow
- description: Create an order, then add two SKU line items to it and read the recalculated totals.
  name: Commerce Layer Add Two Line Items to an Order
  slug: commerce-layer-order-add-two-line-items-workflow
- description: Refresh an order's prices and taxes, then place it once recalculated.
  name: Commerce Layer Refresh and Place an Order
  slug: commerce-layer-order-refresh-and-place-workflow
- description: Create a shipping address and a billing address, then attach both to an existing order.
  name: Commerce Layer Set Order Shipping and Billing Addresses
  slug: commerce-layer-order-set-addresses-workflow
- description: Place an order, read its status, then capture payment only once it is placed.
  name: Commerce Layer Place and Capture an Order
  slug: commerce-layer-place-and-capture-order-workflow
artifact_total: 356
collections:
- collection_type: postman
  name: Commerce Layer API
  slug: postman-commerce-layer-core-api-openapi
- collection_type: postman
  name: Commerce Layer Metrics API
  slug: postman-commerce-layer-metrics-api-openapi
- collection_type: postman
  name: Commerce Layer Provisioning API
  slug: postman-commerce-layer-provisioning-api-openapi
- collection_type: open
  name: Commerce Layer addresses API
  slug: open-commerce-layer-addresses-api
- collection_type: open
  name: Commerce Layer addresses adjustments API
  slug: open-commerce-layer-adjustments-api
- collection_type: open
  name: Commerce Layer addresses adyen_gateways API
  slug: open-commerce-layer-adyen-gateways-api
- collection_type: open
  name: Commerce Layer addresses adyen_payments API
  slug: open-commerce-layer-adyen-payments-api
- collection_type: open
  name: Commerce Layer addresses analysis API
  slug: open-commerce-layer-analysis-api
- collection_type: open
  name: Commerce Layer addresses api_credentials API
  slug: open-commerce-layer-api-credentials-api
- collection_type: open
  name: Commerce Layer addresses application API
  slug: open-commerce-layer-application-api
- collection_type: open
  name: Commerce Layer addresses application_memberships API
  slug: open-commerce-layer-application-memberships-api
- collection_type: open
  name: Commerce Layer addresses attachments API
  slug: open-commerce-layer-attachments-api
- collection_type: open
  name: Commerce Layer addresses authorizations API
  slug: open-commerce-layer-authorizations-api
- collection_type: open
  name: Commerce Layer addresses avalara_accounts API
  slug: open-commerce-layer-avalara-accounts-api
- collection_type: open
  name: Commerce Layer addresses axerve_gateways API
  slug: open-commerce-layer-axerve-gateways-api
- collection_type: open
  name: Commerce Layer addresses axerve_payments API
  slug: open-commerce-layer-axerve-payments-api
- collection_type: open
  name: Commerce Layer addresses bing_geocoders API
  slug: open-commerce-layer-bing-geocoders-api
- collection_type: open
  name: Commerce Layer addresses braintree_gateways API
  slug: open-commerce-layer-braintree-gateways-api
- collection_type: open
  name: Commerce Layer addresses braintree_payments API
  slug: open-commerce-layer-braintree-payments-api
- collection_type: open
  name: Commerce Layer addresses bundles API
  slug: open-commerce-layer-bundles-api
- collection_type: open
  name: Commerce Layer addresses buy_x_pay_y_promotions API
  slug: open-commerce-layer-buy-x-pay-y-promotions-api
- collection_type: open
  name: Commerce Layer addresses captures API
  slug: open-commerce-layer-captures-api
- collection_type: open
  name: Commerce Layer addresses carrier_accounts API
  slug: open-commerce-layer-carrier-accounts-api
- collection_type: open
  name: Commerce Layer addresses carts API
  slug: open-commerce-layer-carts-api
- collection_type: open
  name: Commerce Layer addresses checkout_com_gateways API
  slug: open-commerce-layer-checkout-com-gateways-api
- collection_type: open
  name: Commerce Layer addresses checkout_com_payments API
  slug: open-commerce-layer-checkout-com-payments-api
- collection_type: open
  name: Commerce Layer addresses cleanups API
  slug: open-commerce-layer-cleanups-api
- collection_type: open
  name: Commerce Layer API
  slug: open-commerce-layer-core-api
- collection_type: open
  name: Commerce Layer addresses coupon_codes_promotion_rules API
  slug: open-commerce-layer-coupon-codes-promotion-rules-api
- collection_type: open
  name: Commerce Layer addresses coupon_recipients API
  slug: open-commerce-layer-coupon-recipients-api
- collection_type: open
  name: Commerce Layer addresses coupons API
  slug: open-commerce-layer-coupons-api
- collection_type: open
  name: Commerce Layer addresses custom_promotion_rules API
  slug: open-commerce-layer-custom-promotion-rules-api
- collection_type: open
  name: Commerce Layer addresses customer_addresses API
  slug: open-commerce-layer-customer-addresses-api
- collection_type: open
  name: Commerce Layer addresses customer_groups API
  slug: open-commerce-layer-customer-groups-api
- collection_type: open
  name: Commerce Layer addresses customer_password_resets API
  slug: open-commerce-layer-customer-password-resets-api
- collection_type: open
  name: Commerce Layer addresses customer_payment_sources API
  slug: open-commerce-layer-customer-payment-sources-api
- collection_type: open
  name: Commerce Layer addresses customer_subscriptions API
  slug: open-commerce-layer-customer-subscriptions-api
- collection_type: open
  name: Commerce Layer addresses customers API
  slug: open-commerce-layer-customers-api
- collection_type: open
  name: Commerce Layer addresses delivery_lead_times API
  slug: open-commerce-layer-delivery-lead-times-api
- collection_type: open
  name: Commerce Layer addresses discount_engine_items API
  slug: open-commerce-layer-discount-engine-items-api
- collection_type: open
  name: Commerce Layer addresses discount_engines API
  slug: open-commerce-layer-discount-engines-api
- collection_type: open
  name: Commerce Layer addresses easypost_pickups API
  slug: open-commerce-layer-easypost-pickups-api
- collection_type: open
  name: Commerce Layer addresses event_callbacks API
  slug: open-commerce-layer-event-callbacks-api
- collection_type: open
  name: Commerce Layer addresses event_stores API
  slug: open-commerce-layer-event-stores-api
- collection_type: open
  name: Commerce Layer addresses events API
  slug: open-commerce-layer-events-api
- collection_type: open
  name: Commerce Layer addresses exports API
  slug: open-commerce-layer-exports-api
- collection_type: open
  name: Commerce Layer addresses external_gateways API
  slug: open-commerce-layer-external-gateways-api
- collection_type: open
  name: Commerce Layer addresses external_payments API
  slug: open-commerce-layer-external-payments-api
- collection_type: open
  name: Commerce Layer addresses external_promotions API
  slug: open-commerce-layer-external-promotions-api
- collection_type: open
  name: Commerce Layer addresses external_tax_calculators API
  slug: open-commerce-layer-external-tax-calculators-api
- collection_type: open
  name: Commerce Layer addresses fixed_amount_promotions API
  slug: open-commerce-layer-fixed-amount-promotions-api
- collection_type: open
  name: Commerce Layer addresses fixed_price_promotions API
  slug: open-commerce-layer-fixed-price-promotions-api
- collection_type: open
  name: Commerce Layer addresses flex_promotions API
  slug: open-commerce-layer-flex-promotions-api
- collection_type: open
  name: Commerce Layer addresses free_gift_promotions API
  slug: open-commerce-layer-free-gift-promotions-api
- collection_type: open
  name: Commerce Layer addresses free_shipping_promotions API
  slug: open-commerce-layer-free-shipping-promotions-api
- collection_type: open
  name: Commerce Layer addresses geocoders API
  slug: open-commerce-layer-geocoders-api
- collection_type: open
  name: Commerce Layer addresses gift_card_recipients API
  slug: open-commerce-layer-gift-card-recipients-api
- collection_type: open
  name: Commerce Layer addresses gift_cards API
  slug: open-commerce-layer-gift-cards-api
- collection_type: open
  name: Commerce Layer addresses google_geocoders API
  slug: open-commerce-layer-google-geocoders-api
- collection_type: open
  name: Commerce Layer addresses has_many API
  slug: open-commerce-layer-has-many-api
- collection_type: open
  name: Commerce Layer addresses has_one API
  slug: open-commerce-layer-has-one-api
- collection_type: open
  name: Commerce Layer addresses identity_providers API
  slug: open-commerce-layer-identity-providers-api
- collection_type: open
  name: Commerce Layer addresses imports API
  slug: open-commerce-layer-imports-api
- collection_type: open
  name: Commerce Layer addresses in_stock_subscriptions API
  slug: open-commerce-layer-in-stock-subscriptions-api
- collection_type: open
  name: Commerce Layer addresses inventory_models API
  slug: open-commerce-layer-inventory-models-api
- collection_type: open
  name: Commerce Layer addresses inventory_return_locations API
  slug: open-commerce-layer-inventory-return-locations-api
- collection_type: open
  name: Commerce Layer addresses inventory_stock_locations API
  slug: open-commerce-layer-inventory-stock-locations-api
- collection_type: open
  name: Commerce Layer addresses klarna_gateways API
  slug: open-commerce-layer-klarna-gateways-api
- collection_type: open
  name: Commerce Layer addresses klarna_payments API
  slug: open-commerce-layer-klarna-payments-api
- collection_type: open
  name: Commerce Layer addresses line_item_options API
  slug: open-commerce-layer-line-item-options-api
- collection_type: open
  name: Commerce Layer addresses line_items API
  slug: open-commerce-layer-line-items-api
- collection_type: open
  name: Commerce Layer addresses links API
  slug: open-commerce-layer-links-api
- collection_type: open
  name: Commerce Layer addresses manual_gateways API
  slug: open-commerce-layer-manual-gateways-api
- collection_type: open
  name: Commerce Layer addresses manual_tax_calculators API
  slug: open-commerce-layer-manual-tax-calculators-api
- collection_type: open
  name: Commerce Layer addresses markets API
  slug: open-commerce-layer-markets-api
- collection_type: open
  name: Commerce Layer addresses membership_profiles API
  slug: open-commerce-layer-membership-profiles-api
- collection_type: open
  name: Commerce Layer addresses memberships API
  slug: open-commerce-layer-memberships-api
- collection_type: open
  name: Commerce Layer addresses merchants API
  slug: open-commerce-layer-merchants-api
- collection_type: open
  name: Commerce Layer Metrics API
  slug: open-commerce-layer-metrics-api
- collection_type: open
  name: Commerce Layer addresses notifications API
  slug: open-commerce-layer-notifications-api
- collection_type: open
  name: Commerce Layer addresses order_amount_promotion_rules API
  slug: open-commerce-layer-order-amount-promotion-rules-api
- collection_type: open
  name: Commerce Layer addresses order_copies API
  slug: open-commerce-layer-order-copies-api
- collection_type: open
  name: Commerce Layer addresses order_factories API
  slug: open-commerce-layer-order-factories-api
- collection_type: open
  name: Commerce Layer addresses order_subscription_items API
  slug: open-commerce-layer-order-subscription-items-api
- collection_type: open
  name: Commerce Layer addresses order_subscriptions API
  slug: open-commerce-layer-order-subscriptions-api
- collection_type: open
  name: Commerce Layer addresses orders API
  slug: open-commerce-layer-orders-api
- collection_type: open
  name: Commerce Layer addresses organization API
  slug: open-commerce-layer-organization-api
- collection_type: open
  name: Commerce Layer addresses organizations API
  slug: open-commerce-layer-organizations-api
- collection_type: open
  name: Commerce Layer addresses packages API
  slug: open-commerce-layer-packages-api
- collection_type: open
  name: Commerce Layer addresses parcel_line_items API
  slug: open-commerce-layer-parcel-line-items-api
- collection_type: open
  name: Commerce Layer addresses parcels API
  slug: open-commerce-layer-parcels-api
- collection_type: open
  name: Commerce Layer addresses payment_gateways API
  slug: open-commerce-layer-payment-gateways-api
- collection_type: open
  name: Commerce Layer addresses payment_methods API
  slug: open-commerce-layer-payment-methods-api
- collection_type: open
  name: Commerce Layer addresses payment_options API
  slug: open-commerce-layer-payment-options-api
- collection_type: open
  name: Commerce Layer addresses paypal_gateways API
  slug: open-commerce-layer-paypal-gateways-api
- collection_type: open
  name: Commerce Layer addresses paypal_payments API
  slug: open-commerce-layer-paypal-payments-api
- collection_type: open
  name: Commerce Layer addresses percentage_discount_promotions API
  slug: open-commerce-layer-percentage-discount-promotions-api
- collection_type: open
  name: Commerce Layer addresses permissions API
  slug: open-commerce-layer-permissions-api
- collection_type: open
  name: Commerce Layer addresses pickups API
  slug: open-commerce-layer-pickups-api
- collection_type: open
  name: Commerce Layer addresses price_frequency_tiers API
  slug: open-commerce-layer-price-frequency-tiers-api
- collection_type: open
  name: Commerce Layer addresses price_list_schedulers API
  slug: open-commerce-layer-price-list-schedulers-api
- collection_type: open
  name: Commerce Layer addresses price_lists API
  slug: open-commerce-layer-price-lists-api
- collection_type: open
  name: Commerce Layer addresses price_tiers API
  slug: open-commerce-layer-price-tiers-api
- collection_type: open
  name: Commerce Layer addresses price_volume_tiers API
  slug: open-commerce-layer-price-volume-tiers-api
- collection_type: open
  name: Commerce Layer addresses prices API
  slug: open-commerce-layer-prices-api
- collection_type: open
  name: Commerce Layer addresses promotion_rules API
  slug: open-commerce-layer-promotion-rules-api
- collection_type: open
  name: Commerce Layer addresses promotions API
  slug: open-commerce-layer-promotions-api
- collection_type: open
  name: Commerce Layer Provisioning API
  slug: open-commerce-layer-provisioning-api
- collection_type: open
  name: Commerce Layer addresses recurring_order_copies API
  slug: open-commerce-layer-recurring-order-copies-api
- collection_type: open
  name: Commerce Layer addresses refunds API
  slug: open-commerce-layer-refunds-api
- collection_type: open
  name: Commerce Layer addresses reserved_stocks API
  slug: open-commerce-layer-reserved-stocks-api
- collection_type: open
  name: Commerce Layer addresses resource_errors API
  slug: open-commerce-layer-resource-errors-api
- collection_type: open
  name: Commerce Layer addresses return_line_items API
  slug: open-commerce-layer-return-line-items-api
- collection_type: open
  name: Commerce Layer addresses returns API
  slug: open-commerce-layer-returns-api
- collection_type: open
  name: Commerce Layer addresses roles API
  slug: open-commerce-layer-roles-api
- collection_type: open
  name: Commerce Layer addresses satispay_gateways API
  slug: open-commerce-layer-satispay-gateways-api
- collection_type: open
  name: Commerce Layer addresses satispay_payments API
  slug: open-commerce-layer-satispay-payments-api
- collection_type: open
  name: Commerce Layer addresses shipments API
  slug: open-commerce-layer-shipments-api
- collection_type: open
  name: Commerce Layer addresses shipping_categories API
  slug: open-commerce-layer-shipping-categories-api
- collection_type: open
  name: Commerce Layer addresses shipping_method_tiers API
  slug: open-commerce-layer-shipping-method-tiers-api
- collection_type: open
  name: Commerce Layer addresses shipping_methods API
  slug: open-commerce-layer-shipping-methods-api
- collection_type: open
  name: Commerce Layer addresses shipping_weight_tiers API
  slug: open-commerce-layer-shipping-weight-tiers-api
- collection_type: open
  name: Commerce Layer addresses shipping_zones API
  slug: open-commerce-layer-shipping-zones-api
- collection_type: open
  name: Commerce Layer addresses singleton API
  slug: open-commerce-layer-singleton-api
- collection_type: open
  name: Commerce Layer addresses sku_list_items API
  slug: open-commerce-layer-sku-list-items-api
- collection_type: open
  name: Commerce Layer addresses sku_list_promotion_rules API
  slug: open-commerce-layer-sku-list-promotion-rules-api
- collection_type: open
  name: Commerce Layer addresses sku_lists API
  slug: open-commerce-layer-sku-lists-api
- collection_type: open
  name: Commerce Layer addresses sku_options API
  slug: open-commerce-layer-sku-options-api
- collection_type: open
  name: Commerce Layer addresses skus API
  slug: open-commerce-layer-skus-api
- collection_type: open
  name: Commerce Layer addresses stock_items API
  slug: open-commerce-layer-stock-items-api
- collection_type: open
  name: Commerce Layer addresses stock_line_items API
  slug: open-commerce-layer-stock-line-items-api
- collection_type: open
  name: Commerce Layer addresses stock_locations API
  slug: open-commerce-layer-stock-locations-api
- collection_type: open
  name: Commerce Layer addresses stock_reservations API
  slug: open-commerce-layer-stock-reservations-api
- collection_type: open
  name: Commerce Layer addresses stock_transfers API
  slug: open-commerce-layer-stock-transfers-api
- collection_type: open
  name: Commerce Layer addresses stores API
  slug: open-commerce-layer-stores-api
- collection_type: open
  name: Commerce Layer addresses stripe_gateways API
  slug: open-commerce-layer-stripe-gateways-api
- collection_type: open
  name: Commerce Layer addresses stripe_payments API
  slug: open-commerce-layer-stripe-payments-api
- collection_type: open
  name: Commerce Layer addresses stripe_tax_accounts API
  slug: open-commerce-layer-stripe-tax-accounts-api
- collection_type: open
  name: Commerce Layer addresses subscription_models API
  slug: open-commerce-layer-subscription-models-api
- collection_type: open
  name: Commerce Layer addresses tags API
  slug: open-commerce-layer-tags-api
- collection_type: open
  name: Commerce Layer addresses talon_one_accounts API
  slug: open-commerce-layer-talon-one-accounts-api
- collection_type: open
  name: Commerce Layer addresses tax_calculators API
  slug: open-commerce-layer-tax-calculators-api
- collection_type: open
  name: Commerce Layer addresses tax_categories API
  slug: open-commerce-layer-tax-categories-api
- collection_type: open
  name: Commerce Layer addresses tax_rules API
  slug: open-commerce-layer-tax-rules-api
- collection_type: open
  name: Commerce Layer addresses taxjar_accounts API
  slug: open-commerce-layer-taxjar-accounts-api
- collection_type: open
  name: Commerce Layer addresses transactions API
  slug: open-commerce-layer-transactions-api
- collection_type: open
  name: Commerce Layer addresses usage API
  slug: open-commerce-layer-usage-api
- collection_type: open
  name: Commerce Layer addresses user API
  slug: open-commerce-layer-user-api
- collection_type: open
  name: Commerce Layer addresses users API
  slug: open-commerce-layer-users-api
- collection_type: open
  name: Commerce Layer addresses versions API
  slug: open-commerce-layer-versions-api
- collection_type: open
  name: Commerce Layer addresses vertex_accounts API
  slug: open-commerce-layer-vertex-accounts-api
- collection_type: open
  name: Commerce Layer addresses voids API
  slug: open-commerce-layer-voids-api
- collection_type: open
  name: Commerce Layer addresses webhooks API
  slug: open-commerce-layer-webhooks-api
- collection_type: open
  name: Commerce Layer addresses wire_transfers API
  slug: open-commerce-layer-wire-transfers-api
common:
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/commerce-layer
- group: company
  title: ''
  type: Website
  url: https://commercelayer.io
- group: other
  href: https://artifacts.apis.io/commerce-layer/capabilities/commerce-layer-capability-edges.yml
  title: Commerce Layer Business Capability Map
  type: CapabilityMap
  url: capabilities/commerce-layer-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/commerce-layer/agentic-access/commerce-layer-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/commerce-layer-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/commerce-layer/security/commerce-layer-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/commerce-layer-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/commerce-layer/security/commerce-layer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/commerce-layer-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/commerce-layer/authentication/commerce-layer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/commerce-layer-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/commerce-layer/overview
- group: design
  href: https://artifacts.apis.io/commerce-layer/arazzo/commerce-layer-add-line-item-get-line-item-workflow.yml
  title: Commerce Layer Add Line Item and Read It Back
  type: Arazzo
  url: arazzo/commerce-layer-add-line-item-get-line-item-workflow.yml
- group: design
  href: https://artifacts.apis.io/commerce-layer/arazzo/commerce-layer-build-cart-branch-on-status-workflow.yml
  title: Commerce Layer Build Cart and Branch on Order Status
  type: Arazzo
  url: arazzo/commerce-layer-build-cart-branch-on-status-workflow.yml
- group: design
  href: https://artifacts.apis.io/commerce-layer/arazzo/commerce-layer-create-and-ship-shipment-workflow.yml
  title: Commerce Layer Create and Ship a Shipment
  type: Arazzo
  url: arazzo/commerce-layer-create-and-ship-shipment-workflow.yml
- group: design
  href: https://artifacts.apis.io/commerce-layer/arazzo/commerce-layer-create-customer-address-order-workflow.yml
  title: Commerce Layer Create Customer, Address, and Order
  type: Arazzo
  url: arazzo/commerce-layer-create-customer-address-order-workflow.yml
- group: design
  href: https://artifacts.apis.io/commerce-layer/arazzo/commerce-layer-create-customer-with-address-book-workflow.yml
  title: Commerce Layer Create Customer with Address Book Entry
  type: Arazzo
  url: arazzo/commerce-layer-create-customer-with-address-book-workflow.yml
- group: design
  href: https://artifacts.apis.io/commerce-layer/arazzo/commerce-layer-create-market-with-payment-method-workflow.yml
  title: Commerce Layer Create Market with Payment Method
  type: Arazzo
  url: arazzo/commerce-layer-create-market-with-payment-method-workflow.yml
- group: design
  href: https://artifacts.apis.io/commerce-layer/arazzo/commerce-layer-create-order-add-line-item-workflow.yml
  title: Commerce Layer Create Order and Add Line Item
  type: Arazzo
  url: arazzo/commerce-layer-create-order-add-line-item-workflow.yml
- group: design
  href: https://artifacts.apis.io/commerce-layer/arazzo/commerce-layer-create-return-with-line-item-workflow.yml
  title: Commerce Layer Create Return with Line Item
  type: Arazzo
  url: arazzo/commerce-layer-create-return-with-line-item-workflow.yml
- group: design
  href: https://artifacts.apis.io/commerce-layer/arazzo/commerce-layer-create-shipment-for-order-workflow.yml
  title: Commerce Layer Create Shipment for Order
  type: Arazzo
  url: arazzo/commerce-layer-create-shipment-for-order-workflow.yml
- group: design
  href: https://artifacts.apis.io/commerce-layer/arazzo/commerce-layer-create-sku-and-price-workflow.yml
  title: Commerce Layer Create SKU and Price
  type: Arazzo
  url: arazzo/commerce-layer-create-sku-and-price-workflow.yml
- group: design
  href: https://artifacts.apis.io/commerce-layer/arazzo/commerce-layer-create-sku-price-and-get-workflow.yml
  title: Commerce Layer Create SKU, Price It, and Read SKU Back
  type: Arazzo
  url: arazzo/commerce-layer-create-sku-price-and-get-workflow.yml
- group: design
  href: https://artifacts.apis.io/commerce-layer/arazzo/commerce-layer-guest-order-add-line-item-place-workflow.yml
  title: Commerce Layer Guest Order Add Line Item and Place
  type: Arazzo
  url: arazzo/commerce-layer-guest-order-add-line-item-place-workflow.yml
- group: design
  href: https://artifacts.apis.io/commerce-layer/arazzo/commerce-layer-order-add-payment-method-place-workflow.yml
  title: Commerce Layer Add Payment Method and Place Order
  type: Arazzo
  url: arazzo/commerce-layer-order-add-payment-method-place-workflow.yml
- group: design
  href: https://artifacts.apis.io/commerce-layer/arazzo/commerce-layer-order-add-two-line-items-workflow.yml
  title: Commerce Layer Add Two Line Items to an Order
  type: Arazzo
  url: arazzo/commerce-layer-order-add-two-line-items-workflow.yml
- group: design
  href: https://artifacts.apis.io/commerce-layer/arazzo/commerce-layer-order-refresh-and-place-workflow.yml
  title: Commerce Layer Refresh and Place an Order
  type: Arazzo
  url: arazzo/commerce-layer-order-refresh-and-place-workflow.yml
- group: design
  href: https://artifacts.apis.io/commerce-layer/arazzo/commerce-layer-order-set-addresses-workflow.yml
  title: Commerce Layer Set Order Shipping and Billing Addresses
  type: Arazzo
  url: arazzo/commerce-layer-order-set-addresses-workflow.yml
- group: design
  href: https://artifacts.apis.io/commerce-layer/arazzo/commerce-layer-place-and-capture-order-workflow.yml
  title: Commerce Layer Place and Capture an Order
  type: Arazzo
  url: arazzo/commerce-layer-place-and-capture-order-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://commercelayer.io
- group: start
  title: Product Overview
  type: Portal
  url: https://commercelayer.io/product
- group: docs
  title: Documentation Hub
  type: Documentation
  url: https://docs.commercelayer.io
- group: docs
  title: Core API Reference
  type: Documentation
  url: https://docs.commercelayer.io/core-api-reference/
- group: docs
  title: Provisioning API Reference
  type: Documentation
  url: https://docs.commercelayer.io/provisioning-api-reference/
- group: docs
  title: Metrics API
  type: Documentation
  url: https://docs.commercelayer.io/metrics/welcome
- group: docs
  title: Data Model
  type: Documentation
  url: https://docs.commercelayer.io/data-model/readme
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.commercelayer.io/core/onboarding
- group: auth
  title: ''
  type: Authentication
  url: https://docs.commercelayer.io/core/authentication
- group: docs
  title: API Credentials
  type: Documentation
  url: https://docs.commercelayer.io/core/api-credentials
- group: docs
  title: Roles and Permissions
  type: Documentation
  url: https://docs.commercelayer.io/core/roles-and-permissions
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.commercelayer.io/core/rate-limits
- group: design
  title: ''
  type: ErrorCodes
  url: https://docs.commercelayer.io/core/handling-errors
- group: design
  title: ''
  type: Webhooks
  url: https://docs.commercelayer.io/core/real-time-webhooks
- group: docs
  title: Event Stream Hub (SSE)
  type: Documentation
  url: https://docs.commercelayer.io/core/event-stream-hub
- group: auth
  title: ''
  type: Security
  url: https://docs.commercelayer.io/core/callbacks-security
- group: docs
  title: Public Endpoints
  type: Documentation
  url: https://docs.commercelayer.io/public-endpoints
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.commercelayer.io/changelog
- group: company
  title: ''
  type: Blog
  url: https://commercelayer.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://commercelayer.io/pricing
- group: company
  title: ''
  type: About
  url: https://commercelayer.io/about
- group: operate
  title: ''
  type: Contact
  url: https://commercelayer.io/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://commercelayer.io/legal-embed/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://commercelayer.io/legal-embed/terms-and-conditions
- group: start
  title: ''
  type: Signup
  url: https://dashboard.commercelayer.io/sign_up
- group: start
  title: ''
  type: Login
  url: https://dashboard.commercelayer.io/sign_in
- group: operate
  title: Discord Community
  type: Forums
  url: https://discord.com/commercelayer
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/commercelayer
- group: build
  title: JavaScript / TypeScript SDK
  type: SDKs
  url: https://github.com/commercelayer/commercelayer-sdk
- group: build
  title: JavaScript Auth Library
  type: SDKs
  url: https://github.com/commercelayer/commercelayer-js-auth
- group: build
  title: Ruby SDK
  type: SDKs
  url: https://github.com/commercelayer/commercelayer_ruby
- group: build
  title: SDK Utilities
  type: SDKs
  url: https://github.com/commercelayer/commercelayer-sdk-utils
- group: build
  title: Provisioning SDK
  type: SDKs
  url: https://github.com/commercelayer/provisioning-sdk
- group: build
  title: Commerce Layer CLI
  type: CLI
  url: https://github.com/commercelayer/commercelayer-cli
- group: build
  title: React Components
  type: SDKs
  url: https://github.com/commercelayer/commercelayer-react-components
- group: build
  title: drop-in.js
  type: Tools
  url: https://github.com/commercelayer/drop-in.js
- group: build
  title: Hosted Checkout (mfe-checkout)
  type: Tools
  url: https://github.com/commercelayer/mfe-checkout
- group: build
  title: Hosted Cart (mfe-cart)
  type: Tools
  url: https://github.com/commercelayer/mfe-cart
- group: build
  title: Hosted My Account (mfe-my-account)
  type: Tools
  url: https://github.com/commercelayer/mfe-my-account
- group: build
  title: Hosted Identity (mfe-identity)
  type: Tools
  url: https://github.com/commercelayer/mfe-identity
- group: build
  title: Hosted Microstore (mfe-microstore)
  type: Tools
  url: https://github.com/commercelayer/mfe-microstore
- group: build
  title: Dashboard Apps
  type: Tools
  url: https://github.com/commercelayer/dashboard-apps
- group: agent
  title: MCP Server for Metrics API
  type: MCPServer
  url: https://github.com/commercelayer/mcp-server-metrics
- group: build
  title: Demo Store
  type: CodeExamples
  url: https://github.com/commercelayer/demo-store
- group: build
  title: Demo Store Core
  type: CodeExamples
  url: https://github.com/commercelayer/demo-store-core
- group: build
  title: Minimal Next.js Storefront Demo
  type: CodeExamples
  url: https://github.com/commercelayer/demo-store-minimal
- group: build
  title: Examples Collection
  type: CodeExamples
  url: https://github.com/commercelayer/examples
- group: build
  title: Sanity Commerce Template
  type: CodeExamples
  url: https://github.com/commercelayer/commercelayer-sanity-template
- group: build
  title: Sanity Commerce Plugin
  type: Plugins
  url: https://github.com/commercelayer/sanity-commerce
- group: build
  title: Contentful Commerce Plugin
  type: Plugins
  url: https://github.com/commercelayer/contentful-commerce
- group: build
  title: Contentstack Commerce Plugin
  type: Plugins
  url: https://github.com/commercelayer/contentstack-commerce
- group: build
  title: DatoCMS Plugin
  type: Plugins
  url: https://github.com/commercelayer/dato-plugin
- group: build
  title: Gatsby Plugin
  type: Plugins
  url: https://github.com/commercelayer/gatsby-plugin-commercelayer
- group: build
  title: CLI Resources Plugin
  type: Plugins
  url: https://github.com/commercelayer/commercelayer-cli-plugin-resources
- group: build
  title: CLI Webhooks Plugin
  type: Plugins
  url: https://github.com/commercelayer/commercelayer-cli-plugin-webhooks
- group: build
  title: CLI Imports Plugin
  type: Plugins
  url: https://github.com/commercelayer/commercelayer-cli-plugin-imports
- group: build
  title: CLI Exports Plugin
  type: Plugins
  url: https://github.com/commercelayer/commercelayer-cli-plugin-exports
- group: build
  title: CLI Metrics Plugin
  type: Plugins
  url: https://github.com/commercelayer/commercelayer-cli-plugin-metrics
- group: build
  title: CLI Checkout Plugin
  type: Plugins
  url: https://github.com/commercelayer/commercelayer-cli-plugin-checkout
- group: build
  title: CLI Orders Plugin
  type: Plugins
  url: https://github.com/commercelayer/commercelayer-cli-plugin-orders
- group: build
  title: CLI Provisioning Plugin
  type: Plugins
  url: https://github.com/commercelayer/commercelayer-cli-plugin-provisioning
- group: build
  title: CLI Microstore Plugin
  type: Plugins
  url: https://github.com/commercelayer/commercelayer-cli-plugin-microstore
- group: build
  title: CLI Seeder Plugin
  type: Plugins
  url: https://github.com/commercelayer/commercelayer-cli-plugin-seeder
- group: build
  title: CLI Cleanups Plugin
  type: Plugins
  url: https://github.com/commercelayer/commercelayer-cli-plugin-cleanups
- group: build
  title: CLI Triggers Plugin
  type: Plugins
  url: https://github.com/commercelayer/commercelayer-cli-plugin-triggers
- group: build
  title: CLI Tags Plugin
  type: Plugins
  url: https://github.com/commercelayer/commercelayer-cli-plugin-tags
- group: build
  title: CLI Links Plugin
  type: Plugins
  url: https://github.com/commercelayer/commercelayer-cli-plugin-links
- group: build
  title: CLI Token Plugin
  type: Plugins
  url: https://github.com/commercelayer/commercelayer-cli-plugin-token
- group: docs
  title: JSON:API Specification
  type: Documentation
  url: https://jsonapi.org/format/
- group: commercial
  href: https://artifacts.apis.io/commerce-layer/plans/commerce-layer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/commerce-layer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/commerce-layer/rate-limits/commerce-layer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/commerce-layer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/commerce-layer/finops/commerce-layer-finops.yml
  title: ''
  type: FinOps
  url: finops/commerce-layer-finops.yml
- group: other
  href: https://artifacts.apis.io/commerce-layer/privacy/commerce-layer-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/commerce-layer-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/commerce-layer/compliance/commerce-layer-compliance.yml
  title: ''
  type: Attestations
  url: compliance/commerce-layer-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/commercelayer/rail0-skill
created: '2026-05-25'
description: Commerce Layer is the headless, multi-market commerce API used by global brands to sell everywhere — web, mobile, in-store, chatbot, AI agent, and IoT. The company exposes a JSON:API-compliant Core API with 130+ top-level resources covering orders, line items, SKUs, bundles, prices, markets, stores, inventory, customers, payments (Adyen, Stripe, Braintree, PayPal, Klarna, Checkout.com), tax calculation (Avalara, TaxJar, Vertex, Stripe Tax), shipping, promotions, subscriptions, returns, and webhooks. The platform also ships a Provisioning API for organizations/SSO/credentials and a Metrics API for analytics (with a local MCP server for AI agents), plus hosted micro-frontends, dashboard apps, a CLI, CMS integrations, and SDKs for JavaScript/TypeScript, Ruby, React, and drop-in.js.
features:
- Headless, API-first commerce platform with stateless OAuth 2.0 checkout to sell anywhere — web, mobile, chatbot, AI agent, IoT, in-store kiosk
- JSON:API (jsonapi.org/format/) compliant Core API with 917 path operations across 130+ top-level resources on a single OpenAPI 3.1 spec
- 'Native multi-market and multi-currency: independent markets, merchants, stores, price lists, inventory models, payment methods, shipping zones, and tax calculators per market'
- 'Native subscriptions and recurring orders: order subscriptions, customer subscriptions, order copies, in-stock subscriptions, subscription models'
- 'Promotion engine: BXGY, percentage discount, fixed amount, fixed price, free gift, free shipping, custom promotions, flex promotions, plus gift cards, coupons, coupon recipients, and SKU lists / order-amount rules'
- 'Built-in inventory: stock items, stock locations, inventory models, inventory return locations, stock transfers, stock reservations, reserved stocks, delivery lead times'
- 'First-party payment integrations: Adyen, Stripe, Braintree, PayPal, Klarna, Checkout.com, Axerve, Satispay, plus external/manual gateways'
- 'First-party tax integrations: Avalara, TaxJar, Vertex, Stripe Tax, plus manual and external calculators'
- 'First-party shipping integrations: 100+ carrier accounts via the carrier accounts schema; EasyPost pickups; Google and Bing geocoders'
- Real-time webhooks plus an Event Stream Hub (SSE) with resource-based and time-based replay
- Rules engine with public JSON schemas for order rules and price list rules
- 'Provisioning API (48 ops): organizations, memberships, roles, API credentials, identity providers (SSO)'
- 'Metrics API: breakdown, date_breakdown, stats, search, export queries over orders / carts / returns / usage, plus FBT analysis'
- Local MCP server for the Metrics API (commercelayer/mcp-server-metrics) for AI-agent access
- 'Hosted micro frontends: checkout, cart, my-account, microstore, identity — each open-source on GitHub'
- Imports, exports, and cleanups for bulk resource management
- Tagging across resources; sparse fieldsets; filtering, sorting, pagination, and include parameters per JSON:API
- 'Official SDKs: JavaScript/TypeScript (commercelayer-sdk), JS Auth, Ruby (commercelayer_ruby), Provisioning SDK, plus React Components and drop-in.js'
- CLI with 15+ plugins (resources, webhooks, imports, exports, metrics, checkout, orders, provisioning, microstore, seeder, cleanups, triggers, tags, links, token)
- 'CMS integrations: Sanity, Contentful, Contentstack, DatoCMS, Gatsby'
- 'Dashboard apps: orders, customers, shipments, returns, promotions, imports, exports, webhooks, skus, sku-lists, price-lists, inventory, stock-transfers, tags'
- Public unauthenticated endpoints for resources discovery, OpenAPI download, carrier schema, order/price rules schemas, organization config schema, OAuth data schema
- Free Developer plan with free live orders/month; Enterprise plan with dedicated support, custom roles, custom identity provider, SLAs; optional Distributed OMS and Promotion Engine add-ons; pro-bono plans for selected non-profits
- 'OAuth 2.0 grants: client_credentials, password, authorization_code, refresh_token, JWT bearer'
- 'Multi-environment: live and test environments with separate rate limits'
finops:
- has_sources: true
  method: derived
  name: Commerce Layer Finops
  primary_unit: ''
  service_category: ''
  slug: commerce-layer-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/commerce-layer.png
json_schemas:
- name: Commerce Layer Order
  property_count: 1
  slug: commerce-layer-order
- name: Commerce Layer SKU
  property_count: 1
  slug: commerce-layer-sku
jsonld:
- class_count: 0
  name: Commerce Layer Context
  property_count: 9
  slug: commerce-layer-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server for Metrics API
  slug: mcp-server-for-metrics-api
modified: '2026-05-25'
name: Commerce Layer
nav: Providers
network: true
overview: 'Commerce Layer publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 148 APIs, including Addresses API, Adjustments API, Adyen Gateways API, and 145 more. Tagged areas include Headless Commerce, Composable Commerce, API-First, E-Commerce, and JSON:API.


  The Commerce Layer catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Commerce Layer''s developer surface includes authentication, developer portal, documentation, getting-started guide, changelog, engineering blog, pricing, and 93 more developer resources.'
plans:
- name: Commerce Layer Plans Pricing
  plan_count: 2
  slug: commerce-layer-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 13
  name: Commerce Layer Rate Limits
  slug: commerce-layer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Commerce Layer — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: commerce-layer-jsonschema-spectral-rules
score:
  band: strong
  composite: 60.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.35
      facet: regulatory
      mean: 19.5
      score: 28.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.87
  coverage:
    artifact_dirs: 28
    catalog_earned: 68.3
    catalog_earned_first_party: 8.0
    catalog_gap: 46.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 9.8
    contract_quality: 63.2
    developer_ergonomics: 81.9
    discoverability: 76.7
    operational_transparency: 42.9
  previous_composite: 60.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 2.0
      total: 148
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 28.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/commerce-layer/commerce-layer-2026-06-20T174813.png
security:
- kind: authentication
  name: Commerce Layer Authentication
  slug: commerce-layer-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Commerce Layer Domain Security
  slug: commerce-layer-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Commerce Layer Trust Center
  slug: commerce-layer-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS
slug: commerce-layer
tags:
- Headless Commerce
- Composable Commerce
- API-First
- E-Commerce
- JSON:API
- OAuth
- Multi-Market
- Multi-Currency
- Consumer
- B2B
- Subscription
- Promotions
- Inventory
- Order Management
- Checkout
- Authentication
website: https://commercelayer.io
---
