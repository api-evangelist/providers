---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 1
  name: Riskified Agentic Access
  operation_count: 20
  slug: riskified-agentic-access
  summary_line: 20 operations · 20 acting · 1 human-in-the-loop
api_count: 10
apis:
- description: Submit orders to Riskified for fraud and chargeback risk evaluation, in either a pre-authorization (Decide / Decision) or post-authorization (Submit / Decide) flow. Returns an APPROVED, DECLINED, or S
  name: Riskified Chargeback Guarantee API
  slug: riskified-chargeback-guarantee-api
- description: Recommend the optimal authentication path at checkout — friction-free, CVV, 3DS, or PSD2 exemption — to maximize approval rates while remaining SCA-compliant. The Advise endpoint returns a recommendat
  name: Riskified Adaptive Checkout API
  slug: riskified-adaptive-checkout-api
- description: Protect non-purchase customer journeys against account takeover, synthetic identity, and credential abuse. Submit Login, Reset Password, Customer Create, and Customer Update events and receive a real-
  name: Riskified Account Secure API
  slug: riskified-account-secure-api
- description: 'Detect and prevent refund, return, and promotional abuse. Submit refund and return claims for adjudication (claim_create), retrieve Riskified''s decision (claim_decision), and update in-flight returns '
  name: Riskified Policy Protect API
  slug: riskified-policy-protect-api
- description: Initiate a one-time password challenge as a step-up verification mechanism for high-risk login, password reset, or account modification events. Pairs with the Account Secure API to mediate friction ad
  name: Riskified OTP API
  slug: riskified-otp-api
- description: Collect device, browser, and behavioral telemetry from the shopper's session and feed it into Riskified's risk models. The Beacon is delivered as a JavaScript snippet for web and as iOS, Android, Reac
  name: Riskified Beacon (Device Intelligence) SDK
  slug: riskified-beacon-sdk-api
- description: Connect Riskified directly to a payment gateway (Adyen, Braintree, PayPal, Shopify Payments, Stripe) so chargeback notifications and evidence flow into the Dispute Resolve product without merchant glu
  name: Riskified Chargeback Gateway Integration (CGI) API
  slug: riskified-chargeback-gateway-integration-api
- baseURL: https://wh.riskified.com/
  baseurl_source: declared
  description: Operations for managing order lifecycle (cancel, refund, fulfill, chargeback)
  name: Riskified Automation Endpoints API
  phrasing_intents:
  - id: cancel
    intent: Cancel an order
    question: How do I mark an order as cancelled so it is no longer reviewed?
  - id: chargeback
    intent: Report a chargeback
    question: How do I notify Riskified that a chargeback was submitted for an order?
  - id: decision
    intent: Report the merchant's final decision on an order
    question: How do I tell Riskified whether the merchant declined, canceled or captured an order?
  - id: fulfill
    intent: Report order fulfillment
    question: How do I tell Riskified an order was shipped?
  - id: refund
    intent: Refund an order
    question: How do I refund an order after submission?
  phrasing_ops: 5
  slug: riskified-automation-endpoints-api
- baseURL: https://wh.riskified.com/
  baseurl_source: declared
  description: Operations related to customer activity, including login, password resets, customer verification attempts, and customer-merchant contact events.
  name: Riskified Customer Actions API
  phrasing_intents:
  - id: login
    intent: Send a login attempt for a decision
    question: How do I send a login attempt so Riskified can decide whether to allow, notify or challenge it?
  - id: reset_password
    intent: Report a password reset request
    question: How do I tell Riskified that a customer reset their password?
  phrasing_ops: 2
  slug: riskified-customer-actions-api
- baseURL: https://wh.riskified.com/
  baseurl_source: declared
  description: Operations related to account management, including customer creation and updates.
  name: Riskified Customer Management API
  phrasing_intents:
  - id: customer_create
    intent: Create a customer account with fraud review
    question: How do I create a new customer account and get a fraud review?
  - id: customer_update
    intent: Update a customer account with fraud review
    question: How do I check a customer's updated email or address for fraud?
  phrasing_ops: 2
  slug: riskified-customer-management-api
- baseURL: https://wh.riskified.com/
  baseurl_source: declared
  description: Riskified's PSD2 Optimization product, which is complementary to our Chargeback Guarantee product, is designed to minimize the friction associated with SCA and maximize conversions - all while meeting
  name: Riskified Order Pre-Auth Review and PSD2/3DS/CVV Recommendations API
  phrasing_intents:
  - id: advise
    intent: Get a pre-authorization fraud review
    question: Can Riskified tell me before authorization whether a checkout is fraud?
  phrasing_ops: 1
  slug: riskified-order-pre-auth-review-and-psd2-3ds-cvv-recommendations-api
- baseURL: https://wh.riskified.com/
  baseurl_source: declared
  description: Operations for initiating and verifying one-time password recovery requests.
  name: Riskified OTP Recover (Sync flow) API
  phrasing_intents:
  - id: initiateOtp
    intent: Send an OTP to recover a declined order
    question: How do I trigger an SMS OTP to recover a declined order?
  phrasing_ops: 1
  slug: riskified-otp-recover-sync-flow-api
- baseURL: https://wh.riskified.com/
  baseurl_source: declared
  description: Operations that allow you to send orders to Riskified for fraud review after payment authorization
  name: Riskified Post-Authorization Flow API
  phrasing_intents:
  - id: checkout_denied
    intent: Report a payment authorization decline
    question: What should I send to Riskified when the payment gateway declines an authorization?
  - id: decide
    intent: Get a synchronous fraud review after authorization
    question: Can Riskified decide whether an order is fraudulent right after the customer pays?
  - id: submit
    intent: Submit an order for asynchronous fraud review
    question: How do I send an authorized transaction to Riskified for fraud analysis when I can't wait for a synchronous response?
  phrasing_ops: 3
  slug: riskified-post-authorization-flow-api
- baseURL: https://wh.riskified.com/
  baseurl_source: declared
  description: Operations that allow you to send orders to Riskified for fraud review before payment authorization
  name: Riskified Pre-Authorization Flow API
  phrasing_intents:
  - id: checkout_denied
    intent: Report a payment gateway decline
    question: How do I tell Riskified a payment was declined by the gateway?
  - id: decide
    intent: Get a fraud decision on an order
    question: Can Riskified decide whether a completed order is fraudulent?
  - id: decision
    intent: Confirm or update an order's external status
    question: How do I confirm a successful authorization to Riskified?
  phrasing_ops: 3
  slug: riskified-pre-authorization-flow-api
- baseURL: https://wh.riskified.com/
  baseurl_source: declared
  description: The Refunds API from Riskified — 2 operation(s) for refunds.
  name: Riskified Refunds API
  phrasing_intents:
  - id: postClaimCreate
    intent: Submit a chargeback claim for analysis
    question: How do I send a chargeback claim to Riskified for an analysis?
  - id: postClaimDecision
    intent: Report the final status of a claim
    question: How do I tell Riskified whether a claim was approved or denied?
  phrasing_ops: 2
  slug: riskified-refunds-api
- baseURL: https://wh.riskified.com/
  baseurl_source: declared
  description: The Returns API from Riskified — 1 operation(s) for returns.
  name: Riskified Returns API
  phrasing_intents:
  - id: postClaimUpdate
    intent: Update a return claim
    question: How do I tell Riskified the return shipment is on its way?
  phrasing_ops: 1
  slug: riskified-returns-api
artifact_total: 92
asyncapis:
- description: ''
  name: Riskified Webhooks
  slug: riskified-webhooks
common:
- group: build
  href: https://artifacts.apis.io/riskified/packages/riskified-packages.yml
  title: ''
  type: Packages
  url: packages/riskified-packages.yml
- group: operate
  href: https://artifacts.apis.io/riskified/changelog/riskified-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/riskified-changelog.yml
- group: other
  href: https://artifacts.apis.io/riskified/overlays/riskified-automation-endpoints-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/riskified-automation-endpoints-api-phrasing-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/riskified/finops/riskified-finops.yml
  title: ''
  type: FinOps
  url: finops/riskified-finops.yml
- group: auth
  href: https://artifacts.apis.io/riskified/well-known/riskified-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/riskified-status-security.txt
- group: other
  href: https://artifacts.apis.io/riskified/capabilities/riskified-capability-edges.yml
  title: Riskified Business Capability Map
  type: CapabilityMap
  url: capabilities/riskified-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/riskified/plans/riskified-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/riskified-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/riskified/agentic-access/riskified-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/riskified-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/riskified/rules/riskified-rules.yml
  title: ''
  type: Spectral
  url: rules/riskified-rules.yml
- group: design
  href: https://artifacts.apis.io/riskified/json-ld/riskified-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/riskified-context.jsonld
- group: design
  href: https://artifacts.apis.io/riskified/vocabulary/riskified-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/riskified-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/riskified/asyncapi/riskified-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/riskified-webhooks.yml
- group: design
  href: https://artifacts.apis.io/riskified/data-model/riskified-data-model.yml
  title: ''
  type: DataModel
  url: data-model/riskified-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.riskified.com/
- group: design
  href: https://artifacts.apis.io/riskified/errors/riskified-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/riskified-problem-types.yml
- group: design
  href: https://artifacts.apis.io/riskified/conformance/riskified-conformance.yml
  title: ''
  type: Conformance
  url: conformance/riskified-conformance.yml
- group: agent
  href: https://artifacts.apis.io/riskified/llms/riskified-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/riskified-llms.txt
- group: agent
  href: https://artifacts.apis.io/riskified/well-known/riskified-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/riskified-well-known.yml
- group: other
  href: https://artifacts.apis.io/riskified/hosts/riskified-hosts.yml
  title: ''
  type: Hosts
  url: hosts/riskified-hosts.yml
- group: build
  href: https://artifacts.apis.io/riskified/integrations/riskified-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/riskified-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/riskified/vendors/riskified-vendors.yml
  title: ''
  type: Vendors
  url: vendors/riskified-vendors.yml
- group: operate
  href: https://support.riskified.com/hc/en-us
  title: ''
  type: Support
  url: https://support.riskified.com/hc/en-us?_gl=1*h5db4w*_gcl_au*NTY1ODg5MDI2LjE3ODEyNzE2ODkuLS4tLjE3ODQzMTI0MzAuNjY5OTE5ODU0LjE3ODQ3NDQ4MTAuMTc4NDc1MDQ4MQ..*_ga*MTM0Mzk3ODAyNy4xNzgxMjcxNjkz*_ga_L8RV3KLX8W*czE3ODQ3Mzg2NTQkbzc4JGcxJHQxNzg0NzUzMTM1JGo0MyRsMCRoMTM2NzU4NzA1Ng..
- group: start
  title: ''
  type: Login
  url: https://app.riskified.com/login
- group: company
  title: ''
  type: Website
  url: https://www.riskified.com/
- group: auth
  href: https://artifacts.apis.io/riskified/security/riskified-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/riskified-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/riskified/security/riskified-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/riskified-domain-security.yml
- group: start
  title: Riskified
  type: Portal
  url: https://www.riskified.com
- group: start
  title: Riskified Developer Portal
  type: Portal
  url: https://developers.riskified.com/
- group: docs
  title: Riskified API Reference
  type: APIReference
  url: https://developers.riskified.com/reference
- group: start
  title: API Integration Guide
  type: GettingStarted
  url: https://developers.riskified.com/docs/api-integration-guide
- group: auth
  title: API Authentication
  type: Authentication
  url: https://developers.riskified.com/reference/api-authentication
- group: docs
  title: API Environments
  type: Documentation
  url: https://developers.riskified.com/reference/api-environments
- group: docs
  title: API Overview
  type: Documentation
  url: https://developers.riskified.com/reference/api-overview
- group: docs
  title: HTTP Responses
  type: Documentation
  url: https://developers.riskified.com/reference/http-responses
- group: docs
  title: Notifications and Webhooks
  type: Documentation
  url: https://developers.riskified.com/reference/notifications
- group: docs
  title: Retries
  type: Documentation
  url: https://developers.riskified.com/reference/retries
- group: docs
  title: Integrated Platforms
  type: Documentation
  url: https://developers.riskified.com/reference/integrated-platforms
- group: docs
  title: Integration Hub Guide
  type: Documentation
  url: https://developers.riskified.com/docs/integration-hub-guide
- group: docs
  title: Integration Timeline
  type: Documentation
  url: https://developers.riskified.com/docs/integration-timeline
- group: docs
  title: SSO
  type: Documentation
  url: https://developers.riskified.com/docs/sso
- group: docs
  title: Developer Portal llms.txt
  type: Documentation
  url: https://developers.riskified.com/llms.txt
- group: company
  title: About Riskified
  type: AboutUs
  url: https://www.riskified.com/about
- group: company
  title: Riskified Blog
  type: Blog
  url: https://www.riskified.com/blog/
- group: operate
  title: Newsroom
  type: PressReleases
  url: https://www.riskified.com/press/
- group: other
  title: Customer Stories
  type: CaseStudies
  url: https://www.riskified.com/customers/
- group: build
  title: Resources
  type: Library
  url: https://www.riskified.com/resources/
- group: company
  title: Careers
  type: Careers
  url: https://www.riskified.com/careers/
- group: operate
  title: Contact Sales
  type: Contact
  url: https://www.riskified.com/contact
- group: commercial
  title: Pricing
  type: Pricing
  url: https://www.riskified.com/pricing
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://www.riskified.com/terms
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.riskified.com/privacy-policy
- group: operate
  title: Riskified Status
  type: StatusPage
  url: https://status.riskified.com
- group: company
  title: Investor Relations (NYSE RSKD)
  type: InvestorRelations
  url: https://ir.riskified.com
- group: other
  title: Adaptive Checkout Product
  type: ProductInformation
  url: https://www.riskified.com/adaptive-checkout/
- group: other
  title: Chargeback Guarantee Product
  type: ProductInformation
  url: https://www.riskified.com/chargeback-guarantee/
- group: other
  title: Account Secure Product
  type: ProductInformation
  url: https://www.riskified.com/account-secure/
- group: other
  title: Policy Protect Product
  type: ProductInformation
  url: https://www.riskified.com/policy-protect/
- group: other
  title: Dispute Resolve Product
  type: ProductInformation
  url: https://www.riskified.com/chargeback-guarantee/dispute-resolve/
- group: company
  title: Riskified on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/riskified
- group: company
  title: Riskified on Facebook
  type: Facebook
  url: https://www.facebook.com/RiskifiedInc
- group: company
  title: Riskified on Instagram
  type: Instagram
  url: https://www.instagram.com/riskified/
- group: build
  title: Riskified on GitHub
  type: GitHubOrganization
  url: https://github.com/Riskified
- group: build
  title: PHP SDK
  type: SDKs
  url: https://github.com/Riskified/php_sdk
- group: build
  title: PHP SDK on Packagist
  type: SDKs
  url: https://packagist.org/packages/riskified/php_sdk
- group: build
  title: Java SDK
  type: SDKs
  url: https://github.com/Riskified/java_sdk
- group: build
  title: Java SDK on Maven Central
  type: SDKs
  url: https://central.sonatype.com/artifact/com.riskified/riskified-sdk
- group: build
  title: .NET (C#) SDK
  type: SDKs
  url: https://github.com/Riskified/sdk_net
- group: build
  title: .NET SDK on NuGet
  type: SDKs
  url: https://www.nuget.org/packages/Riskified.SDK
- group: build
  title: Riskified iOS Beacon SDK (legacy)
  type: SDKs
  url: https://github.com/Riskified/riskified_ios_sdk
- group: build
  title: Riskified iOS Beacon (publisher)
  type: SDKs
  url: https://github.com/Riskified/riskified-ios-beacon
- group: build
  title: Riskified API Examples (PHP)
  type: Examples
  url: https://github.com/Riskified/api_examples
- group: build
  title: Magento 1 Extension
  type: Integrations
  url: https://github.com/Riskified/magento
- group: build
  title: Magento 2 Extension
  type: Integrations
  url: https://github.com/Riskified/magento2
- group: build
  title: Magento 2 Extension (refactor branch)
  type: Integrations
  url: https://github.com/Riskified/magento2new
- group: build
  title: Magento Deco (replacement-flow) Extension
  type: Integrations
  url: https://github.com/Riskified/magento-deco
- group: build
  title: PrestaShop Modules
  type: Integrations
  url: https://github.com/Riskified/PrestaShop-modules
- group: build
  title: Shopify Integration Guide
  type: Integrations
  url: https://developers.riskified.com/docs/shopify-integration
- group: build
  title: Salesforce Commerce Cloud Integration Guide
  type: Integrations
  url: https://developers.riskified.com/docs/sfcc
- group: build
  title: SAP Commerce / Hybris Integration Guide
  type: Integrations
  url: https://developers.riskified.com/docs/sap-commerce-hybris
- group: build
  title: commercetools Integration Guide
  type: Integrations
  url: https://developers.riskified.com/docs/commercetools
- group: build
  title: VTEX Integration Guide
  type: Integrations
  url: https://developers.riskified.com/docs/vtex
- group: operate
  title: API Reference Changelog
  type: ChangeLog
  url: https://github.com/Riskified/apiref-changelog
- group: commercial
  href: https://artifacts.apis.io/riskified/terms/riskified-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/riskified-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/riskified/privacy/riskified-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/riskified-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/riskified/eligibility/riskified-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/riskified-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/riskified/ai-preferences/riskified-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/riskified-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/riskified/data-license/riskified-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/riskified-data-license.yml
created: '2026-05-25'
description: Riskified (NYSE RSKD) is an Israeli ecommerce risk-management platform that uses machine learning and a global merchant intelligence network to make sub-second decisions across the entire shopper journey. Its Chargeback Guarantee, Adaptive Checkout, Account Secure, Policy Protect, and Dispute Resolve products are exposed through a REST + webhook API surface at developers.riskified.com, covering pre-auth and post-auth order review, 3DS / PSD2 optimization, account integrity (login, password reset, customer create/update), claim adjudication for refund and return abuse, and an OTP service. Authentication is HMAC-SHA256 over the request body. Official SDKs ship for PHP, Java, and .NET, with iOS, Android, React Native, and Unity Beacon SDKs for device intelligence, plus first-party integrations for Shopify, Magento/Adobe Commerce, Salesforce Commerce Cloud, SAP Commerce / Hybris, commercetools, VTEX, Adyen, Braintree, PayPal, and Stripe.
features:
- Chargeback Guarantee — 100% financial guarantee on Riskified-approved orders against fraudulent chargebacks
- Adaptive Checkout — dynamic SCA, 3DS, and PSD2 routing tuned per order to maximize authorization rates
- Account Secure — pre-purchase identity protection at Login, Reset Password, Customer Create / Update events
- Policy Protect — refund and return abuse prevention with claim adjudication via claim_create / claim_decision / claim_update
- Dispute Resolve — automated chargeback representment and evidence assembly across major payment gateways
- HMAC-SHA256 authentication (X-RISKIFIED-HMAC-SHA256 + X-RISKIFIED-SHOP-DOMAIN headers) with versioned Accept header
- Sandbox and production environments per product (api.riskified.com, wh.riskified.com, otp.self-veri.com)
- Asynchronous webhook notifications with retry semantics
- Beacon device-intelligence JavaScript snippet plus iOS, Android, React Native, and Unity SDKs
- First-party PHP, Java, and .NET SDKs published to Packagist, Maven Central, and NuGet
- Chargeback Gateway Integration (CGI) connectors for Adyen, Braintree, PayPal, Shopify Payments, and Stripe
- Native ecommerce platform integrations for Shopify (incl. headless), Magento / Adobe Commerce, SAP Commerce / Hybris, Salesforce Commerce Cloud, commercetools, and VTEX
- SSO support for Riskified Control Center access
- LLMs.txt index of the developer portal for AI agent consumption
finops:
- has_sources: true
  method: derived
  name: Riskified Finops
  primary_unit: ''
  service_category: ''
  slug: riskified-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/riskified.png
integrations:
- Shopify and Shopify Payments (full storefront and headless)
- Magento / Adobe Commerce (Magento 1, Magento 2, and Deco replacement-flow)
- Salesforce Commerce Cloud
- SAP Commerce / Hybris
- commercetools
- VTEX
- PrestaShop
- Adyen (Chargeback Gateway Integration)
- Braintree (Chargeback Gateway Integration)
- PayPal (Chargeback Gateway Integration)
- Stripe (Chargeback Gateway Integration)
- Riskified Integration Hub for connector-based deployment
json_schemas:
- name: adaptive_checkout_3ds_declined
  property_count: 1
  slug: riskified-adaptive-checkout-3ds-declined
- name: adaptive_checkout_psd2_approved
  property_count: 1
  slug: riskified-adaptive-checkout-psd2-approved
- name: advise_3ds_response
  property_count: 1
  slug: riskified-advise-3ds-response
- name: advise_cvv_response
  property_count: 1
  slug: riskified-advise-cvv-response
- name: advise_psd2_response
  property_count: 1
  slug: riskified-advise-psd2-response
- name: Cancel_Response
  property_count: 1
  slug: riskified-cancel-response
- name: chargeback_response
  property_count: 1
  slug: riskified-chargeback-response
- name: Claim_Create_Response_Approve
  property_count: 2
  slug: riskified-claim-create-response-approve
- name: Claim_Create_Response_Captured
  property_count: 2
  slug: riskified-claim-create-response-captured
- name: Claim_Create_Response_Decline
  property_count: 2
  slug: riskified-claim-create-response-decline
- name: Claim_Create_Response_Excluded
  property_count: 2
  slug: riskified-claim-create-response-excluded
- name: Claim_Create_Response_Review
  property_count: 2
  slug: riskified-claim-create-response-review
- name: ClaimDecisionRequest
  property_count: 1
  slug: riskified-claim-decision-request
- name: ClaimUpdateRequest
  property_count: 1
  slug: riskified-claim-update-request
- name: ClaimUpdateResponse
  property_count: 1
  slug: riskified-claim-update-response
- name: customer_create_response
  property_count: 3
  slug: riskified-customer-create-response
- name: customer_create
  property_count: 9
  slug: riskified-customer-create
- name: customer_update
  property_count: 10
  slug: riskified-customer-update
- name: decide_response_approve
  property_count: 1
  slug: riskified-decide-response-approve
- name: decide_response_decline
  property_count: 1
  slug: riskified-decide-response-decline
- name: login_action_response
  property_count: 2
  slug: riskified-login-action-response
- name: login_action
  property_count: 14
  slug: riskified-login-action
- name: OtpInitiateRequest
  property_count: 5
  slug: riskified-otp-initiate-request
- name: OtpInitiateResponse
  property_count: 1
  slug: riskified-otp-initiate-response
- name: refund_response
  property_count: 1
  slug: riskified-refund-response
- name: reset_password_action
  property_count: 7
  slug: riskified-reset-password-action
- name: submit_response_submitted
  property_count: 1
  slug: riskified-submit-response-submitted
jsonld:
- class_count: 113
  name: Riskified Context
  property_count: 264
  slug: riskified-context
layout: provider
modified: '2026-05-25'
name: Riskified
nav: Providers
network: true
overview: 'Riskified publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Automation Endpoints API, Customer Actions API, Customer Management API, and 13 more. Tagged areas include Fraud Prevention, Chargebacks, E-Commerce, Payments, and Risk Management.


  The Riskified catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Riskified''s developer surface includes changelog, support, developer portal, API reference, getting-started guide, authentication, documentation, and 80 more developer resources.'
plans:
- name: Riskified Plans Pricing
  plan_count: 0
  slug: riskified-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Riskified API Rules
  rule_count: 55
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 9
  slug: riskified-rules
score:
  band: strong
  composite: 62.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 20.4
      score: 23.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.8
  coverage:
    artifact_dirs: 39
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 78.4
    developer_ergonomics: 72.1
    discoverability: 71.4
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 62.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/riskified/riskified-2026-06-20T193133.png
security:
- kind: domain-security
  name: Riskified Domain Security
  slug: riskified-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Riskified Trust Center
  slug: riskified-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, GDPR
slug: riskified
solutions:
- Chargeback Guarantee — guaranteed fraud chargeback protection
- Adaptive Checkout — checkout authentication and authorization optimization
- Account Secure — account takeover and identity abuse prevention
- Policy Protect — refund, return, and promotion abuse prevention
- Dispute Resolve — chargeback recovery and dispute representment
tags:
- Fraud Prevention
- Chargebacks
- E-Commerce
- Payments
- Risk Management
- Machine Learning
- Account Takeover
- Policy Abuse
- 3D
- PSD2
- Returns
use_cases:
- Pre-authorization fraud screening at checkout with Riskified-guaranteed APPROVE / DECLINE decisions
- Post-authorization order review with asynchronous Submit and Decide flows
- PSD2 / SCA exemption optimization for European card payments
- 3DS step-up routing for non-regulated geographies based on risk score
- Account takeover prevention across login, password reset, and customer profile updates
- Refund and return abuse detection with claim-level adjudication
- Automated chargeback representment through CGI connectors to Adyen, Braintree, PayPal, Shopify Payments, and Stripe
- Promotion and reseller abuse detection through Policy Protect
- High-friction step-up via OTP for high-risk recovery events
- Cross-channel device intelligence on web, iOS, Android, React Native, and Unity surfaces
website: https://www.riskified.com/
---
