---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 49.8
  scored_at: '2026-12-26'
api_count: 9
apis:
- baseURL: https://api.tackle.io
  baseurl_source: declared
  description: Operations for API Authentication
  name: Tackle.io Authentication API
  phrasing_intents:
  - id: v1-get-token
    intent: Get an access token for the API
    question: How do I get an access token to call the Tackle API?
  phrasing_ops: 1
  slug: tackleio-authentication-api
- baseURL: https://contracts.tackle.io
  baseurl_source: contract
  description: The Contracts API from Tackle.io — 2 operation(s) for contracts.
  name: Tackle.io Contracts API
  phrasing_intents:
  - id: listContracts
    intent: List contracts available to my account
    question: Which contracts are available to my Tackle account?
  - id: getContract
    intent: Describe a contract
    question: What are the details of a specific contract?
  phrasing_ops: 2
  slug: tackleio-contracts-api
- baseURL: https://msft.offers.tackle.io
  baseurl_source: contract
  description: Microsoft marketplace currency and conversion helpers.
  name: Tackle.io Currencies API
  phrasing_intents:
  - id: getMarketCurrencies
    intent: List currencies accepted in the Microsoft marketplace
    question: Which currencies and countries does the Microsoft marketplace accept?
  - id: convertCurrencies
    intent: Convert amounts between currencies
    question: How do I convert a price from USD to EUR using Microsoft exchange rates?
  phrasing_ops: 2
  slug: tackleio-currencies-api
- baseURL: https://msft.cosell.tackle.io
  baseurl_source: contract
  description: 'Look up customer accounts in Microsoft Partner Center before creating a referral. Use these endpoints to determine `customerProfile.ids` and the `dealSensitivity` value (`USFed` vs `None`) you should '
  name: Tackle.io Customers API
  phrasing_intents:
  - id: customerInfo
    intent: Check if a customer is a US federal account
    question: Is a given company tagged as a US federal customer in Partner Center?
  - id: customerLookup
    intent: Find a customer account in Partner Center
    question: How do I find a customer's account in Partner Center by company name and country?
  phrasing_ops: 2
  slug: tackleio-customers-api
- baseURL: https://api.tackle.io
  baseurl_source: declared
  description: The Disbursements API from Tackle.io — 1 operation(s) for disbursements.
  name: Tackle.io Disbursements API
  phrasing_intents:
  - id: v1-get-disbursements
    intent: List disbursements for a cloud marketplace
    question: Which payments were disbursed to a cloud marketplace in a date range?
  phrasing_ops: 1
  slug: tackleio-disbursements-api
- baseURL: https://scim.tackle.io
  baseurl_source: contract
  description: Legacy entitlements endpoint - returns flat role objects
  name: Tackle.io Entitlements API
  phrasing_intents:
  - id: getEntitlements
    intent: List entitlements (legacy)
    question: What roles are available as entitlements through the legacy entitlements endpoint?
  phrasing_ops: 1
  slug: tackleio-entitlements-api
- baseURL: https://scim.tackle.io
  baseurl_source: contract
  description: SCIM 2.0 Groups endpoint - returns full Group resources (RFC 7643 §4.2)
  name: Tackle.io Groups API
  phrasing_intents:
  - id: getGroups
    intent: List roles and groups in the organization
    question: What roles and groups are available in my organization?
  phrasing_ops: 1
  slug: tackleio-groups-api
- baseURL: https://aws.cosell.tackle.io
  baseurl_source: contract
  description: Create (test-environment-only), read, update, and list co-sell invitations — AWS-led requests to partner with you on a specific opportunity. Use the update operation to accept or reject an invitation,
  name: Tackle.io Invitations API
  phrasing_intents:
  - id: listInvitationEvents
    intent: List events for a co-sell invitation
    question: What has happened to a co-sell invitation over time?
  - id: listInvitations
    intent: List co-sell invitations
    question: Which co-sell invitations have I been sent?
  - id: createInvitation
    intent: Create a test co-sell invitation
    question: Can I create a simulated co-sell invitation for testing?
  - id: getInvitation
    intent: Get a co-sell invitation
    question: What are the details of a co-sell invitation?
  - id: updateInvitation
    intent: Accept or reject a co-sell invitation
    question: How do I accept a co-sell invitation?
  phrasing_ops: 5
  slug: tackleio-invitations-api
- baseURL: https://api.tackle.io
  baseurl_source: declared
  description: The Invoices API from Tackle.io — 1 operation(s) for invoices.
  name: Tackle.io Invoices API
  phrasing_intents:
  - id: v1-get-invoices
    intent: List invoices for a date range
    question: How do I pull invoices from a cloud marketplace for a specific period?
  phrasing_ops: 1
  slug: tackleio-invoices-api
- baseURL: https://aws.offers.tackle.io/api
  baseurl_source: contract
  description: AWS Marketplace context endpoints used to assemble offers and amendments.
  name: Tackle.io Marketplace API
  phrasing_intents:
  - id: listAgreements
    intent: List AWS Marketplace agreements
    question: Which AWS Marketplace agreements exist between my seller account and buyers?
  - id: listProducts
    intent: List products for private offers
    question: Which products can I create private offers for?
  - id: getProductPricing
    intent: Get a product's pricing for offers
    question: What pricing dimensions and billing terms does a product have?
  - id: listAllowedCurrencies
    intent: List currencies a seller may quote
    question: Which currencies can I quote in a private offer?
  phrasing_ops: 4
  slug: tackleio-marketplace-api
- baseURL: https://api.tackle.io
  baseurl_source: declared
  description: The Metering API from Tackle.io — 2 operation(s) for metering.
  name: Tackle.io Metering API
  phrasing_intents:
  - id: v1-create-metering-usage-records
    intent: Create metering usage records (POST)
    question: Can I create usage records for a subscription using POST?
  - id: v1-create-update-metering-usage-records
    intent: Create or update metering usage records
    question: How do I issue usage-based charges to a customer?
  - id: v1-list-metering-usage-records
    intent: List metering usage records
    question: How do I see the usage records for one product dimension?
  - id: v1-get-metering-usage-record
    intent: Get a metering usage record
    question: How do I look up one usage record by ID?
  - id: v1-delete-metering-usage-record
    intent: Delete a metering usage record
    question: How do I delete a usage record?
  phrasing_ops: 5
  slug: tackleio-metering-api
- baseURL: https://msft.offers.tackle.io
  baseurl_source: contract
  description: Buyer instruction notification operations.
  name: Tackle.io Notifications API
  phrasing_intents:
  - id: createPrivateOfferNotification
    intent: Send buyer instructions for a private offer
    question: How do I email a buyer the instructions for a private offer?
  phrasing_ops: 1
  slug: tackleio-notifications-api
- baseURL: https://aws.cosell.tackle.io
  baseurl_source: contract
  description: 'Create, read, update, and list co-sell opportunities — the partner- originated (Outbound / Partner Referral) and AWS-originated (Inbound / AWS Referral) deals tracked in AWS Partner Central. Includes '
  name: Tackle.io Opportunities API
  phrasing_intents:
  - id: listOpportunities
    intent: List co-sell opportunities
    question: Which AWS co-sell opportunities are still pending review?
  - id: createOpportunity
    intent: Create a co-sell opportunity
    question: How do I queue a new co-sell opportunity for AWS Partner Central?
  - id: getOpportunity
    intent: Get a co-sell opportunity
    question: What is the current state of a co-sell opportunity I queued?
  - id: updateOpportunity
    intent: Update a co-sell opportunity
    question: How do I update an existing co-sell opportunity with new AWS submission details?
  - id: listOpportunityEvents
    intent: List events for a co-sell opportunity
    question: What has happened to a co-sell opportunity I created, in order?
  - id: getApiOpportunitiesById
    intent: Get a Cloud Channel opportunity
    question: What is the full Cloud Channel view of an opportunity, including its latest payload?
  - id: postApiOpportunitiesById
    intent: Update a Cloud Channel opportunity
    question: How do I update a Cloud Channel opportunity through the API?
  - id: listOpportunityHistory
    intent: List event history for a Cloud Channel opportunity
    question: What operations have been recorded against a Cloud Channel opportunity?
  phrasing_ops: 8
  slug: tackleio-opportunities-api
- baseURL: https://msft.cosell.tackle.io
  baseurl_source: contract
  description: Look up partner organizations in Microsoft Partner Center. Use the returned `organizationId` when adding a non-Microsoft partner via `inviteContexts`.
  name: Tackle.io Partners API
  phrasing_intents:
  - id: partnerLookup
    intent: Look up a partner organization in Partner Center
    question: How do I find a partner organization's ID for a referral?
  - id: listPartners
    intent: List AWS Marketplace resale partners
    question: Which AWS Marketplace partners can I resell offers through?
  phrasing_ops: 2
  slug: tackleio-partners-api
- baseURL: https://msft.offers.tackle.io
  baseurl_source: contract
  description: Private offer lifecycle actions such as archive, cancel, and sync.
  name: Tackle.io Private Offer Actions API
  phrasing_intents:
  - id: archivePrivateOffer
    intent: Archive a private offer
    question: How do I archive a private offer without changing its state?
  - id: unarchivePrivateOffer
    intent: Unarchive a private offer
    question: How do I bring an archived private offer back?
  - id: cancelPrivateOffer
    intent: Cancel a private offer
    question: How do I cancel a private offer that hasn't reached Microsoft yet?
  - id: syncPrivateOffer
    intent: Sync a private offer from Microsoft
    question: How do I pull the latest version of a private offer from Microsoft?
  phrasing_ops: 4
  slug: tackleio-private-offer-actions-api
- baseURL: https://aws.offers.tackle.io/api
  baseurl_source: contract
  description: AWS private-offer lifecycle (create, read, update, cancel, push to marketplace).
  name: Tackle.io Private Offers API
  phrasing_intents:
  - id: listPrivateOffers
    intent: List private offers
    question: Which private offers have I created in Tackle?
  - id: createPrivateOffer
    intent: Create a private offer draft
    question: How do I create a private offer draft in Tackle?
  - id: getPrivateOffer
    intent: Get a private offer
    question: What are the details of one private offer?
  - id: updatePrivateOffer
    intent: Update a draft private offer
    question: Can I edit an existing private offer before it goes to the marketplace?
  - id: deletePrivateOffer
    intent: Delete a private offer draft
    question: How do I delete a private offer draft?
  - id: cancelPrivateOffer
    intent: Cancel a pushed private offer
    question: How do I cancel a private offer that was pushed to AWS Marketplace but not yet accepted?
  - id: marketplaceCreatePrivateOffer
    intent: Push a private offer to AWS Marketplace
    question: How do I push a Tackle private offer draft into AWS Marketplace?
  - id: postApiPrivateOffersById
    intent: Update or submit a Microsoft private offer
    question: How do I push a Microsoft private offer I already have in Tackle to the Microsoft marketplace?
  phrasing_ops: 11
  slug: tackleio-private-offers-api
- baseURL: https://msft.offers.tackle.io
  baseurl_source: contract
  description: Microsoft product and plan detail lookup.
  name: Tackle.io Products API
  phrasing_intents:
  - id: listProducts
    intent: List Microsoft products in the marketplace
    question: Which Microsoft products have I listed on the marketplace?
  - id: getProductDetails
    intent: Get plan and pricing details for a product
    question: What plans and pricing does a Microsoft product have?
  - id: v1-list-products
    intent: List the v1 product catalog
    question: What products are in the v1 product catalog?
  - id: v1-get-product
    intent: Get a v1 product's details
    question: What more detailed information does the v1 product endpoint return?
  - id: v1-get-product-registration-redirects
    intent: Get a product's registration redirect settings
    question: Where are the registration redirects configured for a product?
  - id: v1-put-products-registration-redirects
    intent: Set a product's registration redirects
    question: How do I point buyers to my own registration page?
  - id: v1-delete-product-registration-redirects
    intent: Clear all registration redirects on a product
    question: Can I remove every registration redirect from a product at once?
  - id: v1-get-product-registration-redirect
    intent: Get one registration redirect type
    question: What is the ISV-hosted registration redirect for a product?
  phrasing_ops: 9
  slug: tackleio-products-api
- baseURL: https://msft.cosell.tackle.io
  baseurl_source: contract
  description: Create, read, update, and list events on Microsoft Partner Center co-sell referrals (both outbound and inbound).
  name: Tackle.io Referrals API
  phrasing_intents:
  - id: createIPReferral
    intent: Create a co-sell referral
    question: How do I submit a co-sell referral to Microsoft Partner Center?
  - id: getReferral
    intent: Get a co-sell referral
    question: What is the current state of a co-sell referral?
  - id: updateIPReferral
    intent: Update a co-sell referral
    question: How do I update the sales stage of an existing co-sell referral?
  - id: listReferralEvents
    intent: List events for a co-sell referral
    question: What has happened to a co-sell referral over time?
  phrasing_ops: 4
  slug: tackleio-referrals-api
- baseURL: https://api.tackle.io
  baseurl_source: declared
  description: Operations for Order Registrations
  name: Tackle.io Registrations API
  phrasing_intents:
  - id: v1-create-registration
    intent: Register an order submission
    question: How do I notify Tackle when a customer submits an order on my self-hosted page?
  phrasing_ops: 1
  slug: tackleio-registrations-api
- baseURL: https://prospect.tackle.io
  baseurl_source: contract
  description: Score domains and search scored accounts.
  name: Tackle.io Scores API
  phrasing_intents:
  - id: scoreDomains
    intent: Score domains for buyer signals
    question: How do I score a batch of domains for cloud-marketplace buyer signals?
  - id: searchScoredDomains
    intent: Search scored domains
    question: Which scored domains match a domain name substring?
  phrasing_ops: 2
  slug: tackleio-scores-api
- baseURL: https://scim.tackle.io
  baseurl_source: contract
  description: Service provider configuration and capabilities
  name: Tackle.io Service Provider API
  phrasing_intents:
  - id: getServiceProviderConfig
    intent: Get the SCIM service provider configuration
    question: What capabilities does the SCIM service provider support?
  - id: getResourceTypes
    intent: List the resource types the SCIM service provider supports
    question: Which resource types does the SCIM service provider support?
  - id: getSchemas
    intent: List the SCIM schemas the service provider supports
    question: What schemas does the SCIM service provider support?
  - id: getSchemaById
    intent: Get a SCIM schema by its identifier
    question: Can I fetch the enterprise user extension schema by its URN?
  phrasing_ops: 4
  slug: tackleio-service-provider-api
- baseURL: https://gcp.cosell.tackle.io
  baseurl_source: contract
  description: Vendor-level reference data, including the picklist endpoint that supplies the acceptable values for opportunity fields.
  name: Tackle.io Settings API
  phrasing_intents:
  - id: getPicklistOptions
    intent: Get picklist options for opportunity fields
    question: What values are valid for the opportunity fields?
  phrasing_ops: 1
  slug: tackleio-settings-api
- baseURL: https://aws.cosell.tackle.io
  baseurl_source: contract
  description: List the co-sell solutions registered with AWS Partner Central for your account. Solution identifiers are referenced by `solutions` on opportunities.
  name: Tackle.io Solutions API
  phrasing_intents:
  - id: listSolutions
    intent: List co-sell solutions
    question: Which co-sell solutions have I registered?
  phrasing_ops: 1
  slug: tackleio-solutions-api
- baseURL: https://api.tackle.io
  baseurl_source: declared
  description: Operations for Subscriptions
  name: Tackle.io Subscriptions API
  phrasing_intents:
  - id: v1-list-subscriptions
    intent: List subscriptions
    question: Which subscriptions does a customer have?
  - id: v1-get-subscription
    intent: Get a subscription
    question: What are the details of one subscription?
  phrasing_ops: 2
  slug: tackleio-subscriptions-api
- baseURL: https://scim.tackle.io
  baseurl_source: contract
  description: User management operations
  name: Tackle.io Users API
  phrasing_intents:
  - id: getUsers
    intent: List users provisioned to Tackle
    question: How do I list all users provisioned to Tackle?
  - id: createUser
    intent: Provision a user to Tackle
    question: How do I provision a new user to Tackle?
  - id: getUserById
    intent: Get a provisioned user
    question: How do I look up one provisioned user by ID?
  - id: updateUser
    intent: Replace a provisioned user
    question: How do I fully replace a provisioned user's record?
  - id: patchUser
    intent: Patch a provisioned user
    question: How do I change a provisioned user's role without replacing them?
  - id: deleteUser
    intent: Deactivate and unprovision a user
    question: How do I deactivate a user so they can't access Tackle?
  phrasing_ops: 6
  slug: tackleio-users-api
- baseURL: https://api.tackle.io
  baseurl_source: declared
  conformant_ops: 0
  description: Operations for API Versions
  name: Tackle.io Version API
  phrasing_intents:
  - id: v1-get-version
    intent: Get the current API version
    question: Which version of the API is the server on?
  phrasing_ops: 1
  slug: tackleio-version-api
- baseURL: https://api.tackle.io
  baseurl_source: declared
  description: Operations for Webhooks
  name: Tackle.io Webhooks API
  phrasing_intents:
  - id: v1-create-or-update-webhook
    intent: Create or update a webhook
    question: How do I start receiving order events at my endpoint?
  - id: v1-get-all-webhooks
    intent: List all vendor and product webhooks
    question: Which webhooks are configured for my vendor?
  - id: v1-test-webhook
    intent: Send a test payload to a webhook
    question: Can I check my webhook endpoint is receiving events?
  - id: v1-delete-webhook
    intent: Delete the vendor-level webhook
    question: How do I stop vendor-wide events from being sent?
  - id: v1-get-vendor-webhook
    intent: Get the vendor-level webhook
    question: What vendor-level webhook is configured?
  - id: v1-delete-product-webhook
    intent: Delete a product-level webhook
    question: How do I stop events for one product from being sent?
  - id: v1-get-product-webhook
    intent: Get a product-level webhook
    question: What webhook is set up for one product?
  phrasing_ops: 7
  slug: tackleio-webhooks-api
artifact_total: 64
asyncapis:
- description: ''
  name: Tackleio Webhooks
  slug: tackleio-webhooks
collections:
- collection_type: open
  name: Tackle Public Contracts Authentication API
  slug: open-tackleio-authentication-api
- collection_type: open
  name: Tackle Public Authentication Contracts API
  slug: open-tackleio-contracts-api
- collection_type: open
  name: Tackle Public Contracts Authentication Currencies API
  slug: open-tackleio-currencies-api
- collection_type: open
  name: Tackle Public Contracts Authentication Customers API
  slug: open-tackleio-customers-api
- collection_type: open
  name: Tackle Public Contracts Authentication Disbursements API
  slug: open-tackleio-disbursements-api
- collection_type: open
  name: Tackle Public Contracts Authentication Entitlements API
  slug: open-tackleio-entitlements-api
- collection_type: open
  name: Tackle Public Contracts Authentication Groups API
  slug: open-tackleio-groups-api
- collection_type: open
  name: Tackle Public Contracts Authentication Invitations API
  slug: open-tackleio-invitations-api
- collection_type: open
  name: Tackle Public Contracts Authentication Invoices API
  slug: open-tackleio-invoices-api
- collection_type: open
  name: Tackle Public Contracts Authentication Marketplace API
  slug: open-tackleio-marketplace-api
- collection_type: open
  name: Tackle Public Contracts Authentication Metering API
  slug: open-tackleio-metering-api
- collection_type: open
  name: Tackle Public Contracts Authentication Notifications API
  slug: open-tackleio-notifications-api
- collection_type: open
  name: Tackle Public Contracts Authentication Opportunities API
  slug: open-tackleio-opportunities-api
- collection_type: open
  name: Tackle Public Contracts Authentication Partners API
  slug: open-tackleio-partners-api
- collection_type: open
  name: Tackle Public Contracts Authentication Private Offer Actions API
  slug: open-tackleio-private-offer-actions-api
- collection_type: open
  name: Tackle Public Contracts Authentication Private Offers API
  slug: open-tackleio-private-offers-api
- collection_type: open
  name: Tackle Public Contracts Authentication Products API
  slug: open-tackleio-products-api
- collection_type: open
  name: Tackle Contracts Authentication public API
  slug: open-tackleio-public-api
- collection_type: open
  name: Tackle Public Contracts Authentication Referrals API
  slug: open-tackleio-referrals-api
- collection_type: open
  name: Tackle Public Contracts Authentication Registrations API
  slug: open-tackleio-registrations-api
- collection_type: open
  name: Tackle Public Contracts Authentication Scores API
  slug: open-tackleio-scores-api
- collection_type: open
  name: Tackle Public Contracts Authentication Service Provider API
  slug: open-tackleio-service-provider-api
- collection_type: open
  name: Tackle Public Contracts Authentication Settings API
  slug: open-tackleio-settings-api
- collection_type: open
  name: Tackle Public Contracts Authentication Solutions API
  slug: open-tackleio-solutions-api
- collection_type: open
  name: Tackle Public Contracts Authentication Subscriptions API
  slug: open-tackleio-subscriptions-api
- collection_type: open
  name: Tackle Public Contracts Authentication Users API
  slug: open-tackleio-users-api
- collection_type: open
  name: Tackle Public Contracts Authentication Version API
  slug: open-tackleio-version-api
- collection_type: open
  name: Tackle Public Contracts Authentication Webhooks API
  slug: open-tackleio-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/tackleio/capabilities/tackleio-capability-edges.yml
  title: Tackle.io Business Capability Map
  type: CapabilityMap
  url: capabilities/tackleio-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/tackleio/overlays/tackleio-contracts-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tackleio-contracts-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.tackle.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.tackle.io/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developers.tackle.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.tackle.io/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/tackleio/authentication/tackleio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tackleio-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tackleio/scopes/tackleio-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tackleio-scopes.yml
- group: agent
  href: https://artifacts.apis.io/tackleio/well-known/tackleio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tackleio-well-known.yml
- group: agent
  href: https://artifacts.apis.io/tackleio/mcp/tackleio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tackleio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tackleio/llms/tackleio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tackleio-llms.txt
- group: agent
  href: https://artifacts.apis.io/tackleio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tackleio/conventions/tackleio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tackleio-conventions.yml
- group: design
  href: https://artifacts.apis.io/tackleio/errors/tackleio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tackleio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tackleio/conformance/tackleio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tackleio-conformance.yml
- group: auth
  href: https://artifacts.apis.io/tackleio/security/tackleio-trust-center.yml
  title: ''
  type: Compliance
  url: security/tackleio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tackleio/security/tackleio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tackleio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tackleio/security/tackleio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tackleio-domain-security.yml
- group: design
  href: https://artifacts.apis.io/tackleio/lifecycle/tackleio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tackleio-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/tackleio/lifecycle/tackleio-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/tackleio-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tackle.io
- group: operate
  href: https://artifacts.apis.io/tackleio/changelog/tackleio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tackleio-changelog.yml
- group: design
  href: https://artifacts.apis.io/tackleio/data-model/tackleio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tackleio-data-model.yml
- group: start
  href: https://artifacts.apis.io/tackleio/sandbox/tackleio-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tackleio-sandbox.yml
- group: design
  href: https://artifacts.apis.io/tackleio/asyncapi/tackleio-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tackleio-webhooks.yml
- group: operate
  title: ''
  type: Support
  url: https://help.tackle.io/
- group: company
  title: ''
  type: Blog
  url: https://tackle.io/resources-category/blogs/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tackle.io/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tackle.io/privacy-policy-tackle-platform/
- group: company
  title: ''
  type: Website
  url: https://tackle.io
- group: commercial
  href: https://artifacts.apis.io/tackleio/terms/tackleio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tackleio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tackleio/privacy/tackleio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tackleio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tackleio/eligibility/tackleio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tackleio-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tackleio/ai-preferences/tackleio-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tackleio-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tackleio/data-license/tackleio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tackleio-data-license.yml
created: '2026-07-17'
description: 'Tackle.io is the Cloud Marketplace and Co-Sell platform that helps software vendors list, sell, co-sell, and meter through the AWS, Microsoft Azure, and Google Cloud marketplaces. The Tackle developer surface spans nine services: a core Platform API (authentication, webhooks, metering/usage records, products, subscriptions, disbursements, invoices, registrations), a Prospect buyer-signal scoring API, Co-Sell APIs for AWS Partner Central, Microsoft Partner Center, and Google Cloud, Private Offer APIs for the AWS and Microsoft marketplaces, a public Contracts API, and a SCIM 2.0 user-provisioning API. Authentication is OAuth 2.0 client-credentials (machine-to-machine) issuing short-lived JWT bearer tokens gated by fine-grained RBAC permissions.'
image: https://files.readme.io/f0c77fe-tackle-logo-light_1.png
layout: provider
mcp_servers:
- description: Remote MCP server over streamable HTTP.
  name: Tackle API MCP Server
  slug: tackle-api-mcp-server
modified: '2026-07-21'
name: Tackle.io
nav: Providers
network: true
overview: 'Tackle.io publishes 9 API contracts, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Authentication API, Contracts API, Currencies API, and 24 more. Tagged areas include Company, Cloud, Cloud Marketplace, Co-Sell, and AWS Marketplace.


  The Tackle.io catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Tackle.io''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, sandbox, support, and 28 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Tackle.io API Rules
  rule_count: 61
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 17
  slug: tackleio-rules
score:
  band: strong
  composite: 59.2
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
    base: 53.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.21
  coverage:
    artifact_dirs: 34
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 66.1
    developer_ergonomics: 64.5
    discoverability: 76.7
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 27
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
screenshot: https://apis.io/screenshots/tackleio/tackleio-2026-08-17T082241.png
security:
- kind: authentication
  name: Tackle.io Authentication
  slug: tackleio-authentication
  summary_line: apiKey/http/oauth2 · 5 schemes
- kind: domain-security
  name: Tackle.io Domain Security
  slug: tackleio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Tackle.io Trust Center
  slug: tackleio-trust-center
  summary_line: SOC 2
skill_count: 3
skills:
- name: create-aws-cosell-opportunity
  slug: tackleio-create-aws-cosell-opportunity
  url: https://artifacts.apis.io/tackleio/skills/tackleio-create-aws-cosell-opportunity.md
- name: create-aws-private-offer
  slug: tackleio-create-aws-private-offer
  url: https://artifacts.apis.io/tackleio/skills/tackleio-create-aws-private-offer.md
- name: score-buyer-domains
  slug: tackleio-score-buyer-domains
  url: https://artifacts.apis.io/tackleio/skills/tackleio-score-buyer-domains.md
slug: tackleio
tags:
- Company
- Cloud
- Cloud Marketplace
- Co-Sell
- AWS Marketplace
- Azure Marketplace
- Google Cloud Marketplace
- Private Offers
- Metering
- SCIM
- Webhook
- B2B SaaS
website: https://tackle.io
---
