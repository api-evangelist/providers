---
access_model:
  confidence: medium
  label: Contact Sales
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://www.emotive.io/pricing/sms
  - https://help.emotive.io/docs/integrations/open-api-integration-orders
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.4
  scored_at: '2026-12-26'
api_count: 13
apis:
- description: 'Anonymous remote MCP server published by Emotive''s Mintlify knowledge base. Three tools — documentation search, a read-only virtual filesystem over the docs, and documentation feedback. Verified live '
  name: Emotive Knowledge Base MCP Server
  slug: emotive-knowledge-base-mcp-server
- baseURL: https://api.emotiveapp.co
  baseurl_source: declared
  description: The Admin API from Emotive — 1 operation(s) for admin.
  name: Emotive Admin API
  phrasing_intents:
  - id: controllers.resource.admin_token
    intent: Log in to the admin portal
    question: How do I get an admin session cookie to access the admin portal?
  phrasing_ops: 1
  slug: emotive-admin-api
- baseURL: https://api.emotiveapp.co
  baseurl_source: declared
  description: The Auth0 API from Emotive — 5 operation(s) for auth0.
  name: Emotive Auth0 API
  phrasing_intents:
  - id: controllers.auth0.issue_token_for_google_login
    intent: Create an admin JWT from a Google login token
    question: How do I get an admin JWT after a user logs in with Google?
  - id: controllers.auth0.login
    intent: Authenticate a username and password with Auth0
    question: How do I sign a user into Emotive with their username and password?
  - id: controllers.auth0.password_reset
    intent: Reset a user's password
    question: How do I reset a user's password through Auth0?
  - id: controllers.auth0.issue_token
    intent: Create an Emotive JWT from an Auth0 token
    question: How do I turn an Auth0 access and ID token into an Emotive JWT?
  - id: controllers.auth0.get_user
    intent: Look up a user's profile for password reset
    question: How do I fetch a user's profile to confirm their email before a password reset?
  phrasing_ops: 5
  slug: emotive-auth0-api
- baseURL: https://api.emotiveapp.co
  baseurl_source: declared
  description: The Authentication Source API API from Emotive — 2 operation(s) for authentication source api.
  name: Emotive Authentication Source API
  phrasing_intents:
  - id: controllers.resource.list_authentication_sources
    intent: List a user's authentication sources
    question: Which authentication sources are set up for a user?
  - id: controllers.resource.create_authentication_source
    intent: Add an authentication source
    question: How do I add a new sign-in method for a user?
  - id: controllers.resource.delete_authentication_source
    intent: Delete an authentication source
    question: How do I remove a sign-in method from a user?
  - id: controllers.resource.get_authentication_source
    intent: Get an authentication source
    question: What details are stored for one authentication source?
  - id: controllers.resource.update_authentication_source
    intent: Update an authentication source
    question: Can I change the details of an existing authentication source?
  phrasing_ops: 5
  slug: emotive-authentication-source-api-api
- baseURL: https://api.emotiveapp.co
  baseurl_source: declared
  description: The Brand API from Emotive — 1 operation(s) for brand.
  name: Emotive Brand API
  phrasing_intents:
  - id: controllers.resource.get_brand_info
    intent: Get a brand's information
    question: What information is stored for a brand?
  phrasing_ops: 1
  slug: emotive-brand-api
- baseURL: https://api.emotiveapp.co
  baseurl_source: declared
  description: The Brands API from Emotive — 9 operation(s) for brands.
  name: Emotive Brands API
  phrasing_intents:
  - id: controllers.resource.list_brands
    intent: List brand names and IDs
    question: Which brands exist in my account?
  - id: controllers.resource.list_brand_invitations
    intent: List pending invitations for a brand
    question: Who has been invited to my brand?
  - id: controllers.resource.create_brand_invitation
    intent: Invite someone to a brand
    question: How do I invite a teammate to my brand?
  - id: controllers.resource.delete_brand_invitation
    intent: Revoke a brand invitation
    question: How do I cancel an invitation sent to a teammate?
  - id: controllers.resource.get_brand_invitation
    intent: Get one brand invitation
    question: What are the details of a specific brand invitation?
  - id: controllers.brands.list_brand_products
    intent: List a brand's products
    question: Which products does a brand sell?
  - id: controllers.brands.update_brand_products
    intent: Replace a brand's products
    question: How do I change which products a brand sells?
  - id: controllers.users.list_users
    intent: List users in a brand
    question: Who are the users in my brand?
  phrasing_ops: 17
  slug: emotive-brands-api
- baseURL: https://api.emotiveapp.co
  baseurl_source: declared
  description: The Bulk Subscriber API from Emotive — 1 operation(s) for bulk subscriber.
  name: Emotive Bulk Subscriber API
  phrasing_intents:
  - id: controllers.webhooks.bulk_subscriber_handler
    intent: Create subscribers in bulk
    question: How do I add many subscribers to a webhook at once?
  phrasing_ops: 1
  slug: emotive-bulk-subscriber-api
- baseURL: https://api.emotiveapp.co
  baseurl_source: declared
  description: The Connections API from Emotive — 4 operation(s) for connections.
  name: Emotive Connections API
  phrasing_intents:
  - id: controllers.connections.get_brand_connections
    intent: List helpdesk connections for a brand
    question: Which helpdesk connections are set up for my brand?
  - id: controllers.connections.post
    intent: Connect a helpdesk to a brand
    question: How do I connect a ticketing system to a brand?
  - id: controllers.connections.delete
    intent: Delete a helpdesk connection
    question: How do I disconnect a helpdesk system from my brand?
  - id: controllers.connections.get
    intent: Get a helpdesk connection
    question: What are the details of one helpdesk connection?
  - id: controllers.connections.post_internal
    intent: Create a helpdesk connection with internal credentials
    question: Can I create a helpdesk connection using my own internal credentials?
  - id: controllers.connections.check_brand_connection
    intent: Check the active helpdesk connection
    question: Is my API token valid for the helpdesk connection?
  phrasing_ops: 6
  slug: emotive-connections-api
- baseURL: https://api.emotiveapp.co
  baseurl_source: declared
  description: Push arbitrary customer events that can trigger an Emotive Flow.
  name: Emotive Custom Events API
  phrasing_intents:
  - id: createCustomEvent
    intent: Push a custom event for a subscriber
    question: How do I fire a custom event for a subscriber so it triggers a Flow?
  phrasing_ops: 1
  slug: emotive-custom-events-api
- baseURL: https://api.emotiveapp.co
  baseurl_source: declared
  description: The Experience API from Emotive — 2 operation(s) for experience.
  name: Emotive Experience API
  phrasing_intents:
  - id: app.routes.get_campaign_analytics
    intent: Get campaign analytics
    question: How many people engaged with a campaign?
  - id: app.routes.get_campaign_step_analytics
    intent: Get analytics for one campaign step
    question: How did one step of a campaign perform?
  phrasing_ops: 2
  slug: emotive-experience-api
- baseURL: https://api.emotiveapp.co
  baseurl_source: declared
  description: The Google API from Emotive — 6 operation(s) for google.
  name: Emotive Google API
  phrasing_intents:
  - id: controllers.auth.google_auth
    intent: Start Google login for a user
    question: How does a regular user sign in with their Google account?
  - id: controllers.auth.google_token
    intent: Complete Google login and return an Emotive JWT
    question: After a user signs in with Google, how do I get an Emotive JWT token?
  - id: controllers.auth_v2.google_admin_auth
    intent: Start Google admin login
    question: How does a Google Workspace admin sign in to Emotive?
  - id: controllers.auth_v2.google_admin_token
    intent: Complete Google admin login and redirect
    question: After an admin signs in with Google, how do I finish the login and redirect them?
  - id: controllers.auth_v2.google_auth
    intent: Log in with my Google account
    question: How do I log in to my account using Google?
  - id: controllers.auth_v2.google_token
    intent: Complete Google login and redirect (v2)
    question: After a user signs in with Google, how do I finish the v2 login and redirect them?
  phrasing_ops: 6
  slug: emotive-google-api
- baseURL: https://api.emotiveapp.co
  baseurl_source: declared
  description: The Impersonate API from Emotive — 2 operation(s) for impersonate.
  name: Emotive Impersonate API
  phrasing_intents:
  - id: controllers.resource.impersonate_brand
    intent: Get a JWT to impersonate a brand
    question: How do I get a JWT that impersonates a brand?
  - id: controllers.resource.impersonate_brand_user
    intent: Get a JWT to impersonate a brand user
    question: How do I impersonate a specific user within a brand?
  phrasing_ops: 2
  slug: emotive-impersonate-api
- baseURL: https://api.emotiveapp.co
  baseurl_source: declared
  description: The Jwt API from Emotive — 1 operation(s) for jwt.
  name: Emotive JWT API
  phrasing_intents:
  - id: controllers.auth.get_jwt_claims
    intent: Decode a JWT token
    question: What does a given JWT contain when decoded?
  phrasing_ops: 1
  slug: emotive-jwt-api
- baseURL: https://api.emotiveapp.co
  baseurl_source: declared
  description: The Logout API from Emotive — 2 operation(s) for logout.
  name: Emotive Logout API
  phrasing_intents:
  - id: controllers.auth0.logout
    intent: Log out and send to Auth0
    question: How do I log a user out of Emotive and send them to the Auth0 logout page?
  - id: controllers.auth_v2.logout
    intent: Log out and redirect to the login page
    question: How do I log a user out and send them to the login page?
  phrasing_ops: 2
  slug: emotive-logout-api
- baseURL: https://api.emotiveapp.co
  baseurl_source: declared
  description: The Messaging API from Emotive — 1 operation(s) for messaging.
  name: Emotive Messaging API
  phrasing_intents:
  - id: controllers.webhooks.twilio_callback_handler
    intent: Handle a Twilio message callback
    question: How does Emotive receive delivery status for a message sent through Twilio?
  phrasing_ops: 1
  slug: emotive-messaging-api
- baseURL: https://api.emotiveapp.co
  baseurl_source: declared
  description: Manual unsubscribe of a phone number.
  name: Emotive Opt Outs API
  phrasing_intents:
  - id: manualOptOut
    intent: Opt a subscriber out of SMS
    question: How do I stop SMS messages going to a phone number?
  phrasing_ops: 1
  slug: emotive-opt-outs-api
- baseURL: https://api.emotiveapp.co
  baseurl_source: declared
  description: Order tracking for custom eCommerce sites.
  name: Emotive Orders API
  phrasing_intents:
  - id: createOrder
    intent: Track an order for SMS attribution
    question: How do I send an order so it can be attributed to a subscriber?
  phrasing_ops: 1
  slug: emotive-orders-api
- baseURL: https://api.emotiveapp.co
  baseurl_source: declared
  description: The Password API from Emotive — 2 operation(s) for password.
  name: Emotive Password API
  phrasing_intents:
  - id: controllers.auth_v2.check_password_reset_token
    intent: Check a password reset token
    question: Is a password reset token still valid?
  - id: controllers.auth_v2.password_change
    intent: Change a password with a reset token
    question: How do I set a new password after receiving a reset link?
  - id: controllers.auth_v2.password_reset_request
    intent: Request a password reset email
    question: How do I get a password reset link sent to my email?
  phrasing_ops: 3
  slug: emotive-password-api
- baseURL: https://api.emotiveapp.co
  baseurl_source: declared
  description: The Product API API from Emotive — 2 operation(s) for product api.
  name: Emotive Product API
  phrasing_intents:
  - id: controllers.products.list_products
    intent: List product names and IDs
    question: Which products are available in the product catalog?
  - id: controllers.products.create_product
    intent: Create a product
    question: How do I add a new product to the catalog?
  - id: controllers.products.delete_product
    intent: Delete a product
    question: How do I remove a product from the catalog?
  - id: controllers.products.get_product
    intent: Get a product's information
    question: What roles and description does a product have?
  - id: controllers.products.update_product
    intent: Update a product
    question: Can I change the description of an existing product?
  phrasing_ops: 5
  slug: emotive-product-api-api
- baseURL: https://api.emotiveapp.co
  baseurl_source: declared
  description: The Profile Properties API from Emotive — 2 operation(s) for profile properties.
  name: Emotive Profile Properties API
  phrasing_intents:
  - id: controllers.webhooks.alloy_error_handler
    intent: Log an Alloy workflow error
    question: How do I report an error from an Alloy workflow execution?
  - id: controllers.webhooks.profile_handler
    intent: Create a profile property
    question: How do I create a profile property for a user?
  phrasing_ops: 2
  slug: emotive-profile-properties-api
- baseURL: https://api.emotiveapp.co
  baseurl_source: declared
  description: The QA API from Emotive — 1 operation(s) for qa.
  name: Emotive QA API
  phrasing_intents:
  - id: controllers.webhooks.qa_callback_handler
    intent: Handle a QA message callback
    question: How do I process a QA message callback from a phone number?
  phrasing_ops: 1
  slug: emotive-qa-api
- baseURL: https://api.emotiveapp.co
  baseurl_source: declared
  description: The Search API from Emotive — 2 operation(s) for search.
  name: Emotive Search API
  phrasing_intents:
  - id: controllers.resource.search_brands
    intent: Search brand names
    question: Which brand names match a brand name fragment?
  - id: controllers.resource.search_users
    intent: Search user names
    question: Which user names match a name fragment?
  phrasing_ops: 2
  slug: emotive-search-api
- baseURL: https://api.emotiveapp.co
  baseurl_source: declared
  description: The Segment Filter API from Emotive — 1 operation(s) for segment filter.
  name: Emotive Segment Filter API
  phrasing_intents:
  - id: controllers.segments.get_segments
    intent: List saved segments
    question: Which saved segments do I have?
  phrasing_ops: 1
  slug: emotive-segment-filter-api
- baseURL: https://api.emotiveapp.co
  baseurl_source: declared
  description: The Sensus Webhooks API from Emotive — 1 operation(s) for sensus webhooks.
  name: Emotive Sensus Webhooks API
  phrasing_intents:
  - id: controllers.base.home
    intent: Say hello to Emotive
    question: What does the Emotive root endpoint return?
  phrasing_ops: 1
  slug: emotive-sensus-webhooks-api
- baseURL: https://api.emotiveapp.co
  baseurl_source: declared
  description: The Shopify API from Emotive — 5 operation(s) for shopify.
  name: Emotive Shopify API
  phrasing_intents:
  - id: controllers.auth.shopify_auth
    intent: Start Shopify login
    question: How do I connect my shop to Emotive?
  - id: controllers.auth.shopify_token
    intent: Complete Shopify login and return a JWT
    question: How do I finish the Shopify login and get an Emotive JWT?
  - id: controllers.auth_v2.shopify_auth
    intent: Begin Shopify login using the v2 auth endpoint
    question: How do I begin logging a store into Emotive through the v2 Shopify auth endpoint?
  - id: controllers.auth_v2.shopify_token
    intent: Complete the Shopify login and get a JWT
    question: After the user approves the app in Shopify, how do I get the access token and emoj token?
  - id: controllers.webhooks.shopify_webhook_handler
    intent: Handle Shopify webhooks
    question: How do I receive Shopify order or product webhooks?
  phrasing_ops: 5
  slug: emotive-shopify-api
- baseURL: https://api.emotiveapp.co
  baseurl_source: declared
  description: The Single Segment API from Emotive — 2 operation(s) for single segment.
  name: Emotive Single Segment API
  phrasing_intents:
  - id: controllers.segments.post_segments
    intent: Create a segment
    question: How do I create a segment from a set of rules?
  - id: controllers.segments.delete_segment
    intent: Archive a segment
    question: How do I archive a segment I no longer use?
  - id: controllers.segments.get_segment
    intent: Get a segment
    question: What rules does a segment contain?
  - id: controllers.segments.patch_segment
    intent: Mark a segment as a favorite
    question: Can I favorite a segment so it shows up first?
  phrasing_ops: 4
  slug: emotive-single-segment-api
- baseURL: https://api.emotiveapp.co
  baseurl_source: declared
  description: The Subscriber API from Emotive — 1 operation(s) for subscriber.
  name: Emotive Subscriber API
  phrasing_intents:
  - id: controllers.webhooks.subscriber_handler
    intent: Create a subscriber from a webhook
    question: How do I create a subscriber when a webhook arrives?
  phrasing_ops: 1
  slug: emotive-subscriber-api
- baseURL: https://api.emotiveapp.co
  baseurl_source: declared
  description: The subscriber_engine Subscriber API from Emotive — 1 operation(s) for subscriber_engine subscriber.
  name: Emotive subscriber_engine Subscriber API
  phrasing_intents:
  - id: getSubscriberEngineApiV1SourcesSubscriberLists
    intent: List active signup sources
    question: Which signup sources are currently active?
  phrasing_ops: 1
  slug: emotive-subscriber-engine-subscriber-api
- baseURL: https://api.emotiveapp.co
  baseurl_source: declared
  description: The Sync API from Emotive — 1 operation(s) for sync.
  name: Emotive Sync API
  phrasing_intents:
  - id: controllers.brands.start_brand_sync
    intent: Synchronize brands on the database
    question: How do I sync brands from the auth server into the database?
  phrasing_ops: 1
  slug: emotive-sync-api
- baseURL: https://api.emotiveapp.co
  baseurl_source: declared
  description: The Ticket Systems API from Emotive — 2 operation(s) for ticket systems.
  name: Emotive Ticket Systems API
  phrasing_intents:
  - id: controllers.ticket_systems.get
    intent: List ticketing system types
    question: What ticketing system types are available?
  - id: controllers.ticket_system_flows.list_objects
    intent: List flows of a ticketing system
    question: What flows are configured on a ticketing system?
  phrasing_ops: 2
  slug: emotive-ticket-systems-api
- baseURL: https://api.emotiveapp.co
  baseurl_source: declared
  description: The Tickets API from Emotive — 6 operation(s) for tickets.
  name: Emotive Tickets API
  phrasing_intents:
  - id: controllers.tickets.search
    intent: List helpdesk tickets
    question: What tickets have been opened in our helpdesk?
  - id: controllers.ticket_events.post_external
    intent: Record an event on an external ticket
    question: How do I log a status change on a ticket from an external helpdesk system?
  - id: controllers.tickets.post_internal
    intent: Create an internal ticket from another system
    question: How does a system create a ticket on behalf of a user?
  - id: controllers.tickets.webhook_trigger_data
    intent: Get test data for helpdesk webhooks
    question: Can I get dummy ticket and event data to test my helpdesk webhook Zap?
  - id: controllers.tickets.get
    intent: Get a helpdesk ticket
    question: What are the details of a specific helpdesk ticket?
  - id: controllers.tickets.update
    intent: Update a helpdesk ticket
    question: How do I change the status of an existing helpdesk ticket?
  - id: controllers.ticket_events.post_process_external_event_with_ticket_id
    intent: Record an external event on an internal ticket
    question: How do I log an event from a helpdesk system that has no external ticket id?
  phrasing_ops: 7
  slug: emotive-tickets-api
- baseURL: https://api.emotiveapp.co
  baseurl_source: declared
  description: The Token API from Emotive — 1 operation(s) for token.
  name: Emotive Token API
  phrasing_intents:
  - id: controllers.resource.create_brand_token
    intent: Switch a user to a brand with a JWT
    question: How does a user switch to a different brand?
  phrasing_ops: 1
  slug: emotive-token-api
- baseURL: https://api.emotiveapp.co
  baseurl_source: declared
  description: The User API API from Emotive — 3 operation(s) for user api.
  name: Emotive User API
  phrasing_intents:
  - id: controllers.resource.list_users
    intent: List users
    question: Who are the users in my account?
  - id: controllers.resource.create_user
    intent: Create a user
    question: How do I add a new user to my account?
  - id: controllers.users.users_me
    intent: Get my user profile
    question: What are my own user details?
  - id: controllers.resource.delete_user
    intent: Delete a user
    question: How do I remove a user from my account?
  - id: controllers.resource.get_user
    intent: Get a user
    question: How do I look up one user by ID?
  - id: controllers.resource.update_user
    intent: Update a user
    question: How do I change a user's email or password?
  phrasing_ops: 6
  slug: emotive-user-api-api
- baseURL: https://api.emotiveapp.co
  baseurl_source: declared
  description: The Webhooks API from Emotive — 2 operation(s) for webhooks.
  name: Emotive Webhooks API
  phrasing_intents:
  - id: controllers.webhooks.get
    intent: List a brand's webhook subscriptions
    question: Which webhook subscriptions are set up for my brand?
  - id: controllers.webhooks.post
    intent: Subscribe a webhook URL to a trigger
    question: How do I send a webhook to my server when a ticket is created?
  - id: controllers.webhooks.delete
    intent: Unsubscribe a webhook
    question: How do I stop a webhook from firing?
  phrasing_ops: 3
  slug: emotive-webhooks-api
- baseURL: https://api.emotiveapp.co
  baseurl_source: declared
  description: The Zapier Me API API from Emotive — 1 operation(s) for zapier me api.
  name: Emotive Zapier Me API
  phrasing_intents:
  - id: controllers.auth.zapier_me
    intent: Authenticate the Zapier app API key
    question: How do I authenticate my Zapier app with the Emotive Helpdesk and Orders API keys?
  phrasing_ops: 1
  slug: emotive-zapier-me-api-api
- baseURL: https://help.emotive.io/mcp
  baseurl_source: declared
  description: The Oauth API from Emotive — 2 operation(s) for oauth.
  name: Emotive OAUTH API
  phrasing_intents:
  - id: controllers.auth.issue_token
    intent: Get an OAuth access token (legacy)
    question: How do I get an OAuth access token with the older v1 endpoint?
  - id: controllers.auth_v2.issue_token
    intent: Get an OAuth access token (v2)
    question: How do I get an OAuth access token with the v2 endpoint?
  phrasing_ops: 2
  slug: emotive-oauth-api
artifact_total: 50
asyncapis:
- description: ''
  name: Emotive Webhooks
  slug: emotive-webhooks
common:
- group: other
  title: Privy
  type: ParentCompany
  url: https://apis.io/providers/privy/
- group: other
  href: https://artifacts.apis.io/emotive/capabilities/emotive-capability-edges.yml
  title: Emotive Business Capability Map
  type: CapabilityMap
  url: capabilities/emotive-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/emotive/overlays/emotive-open-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emotive-open-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/emotive/overlays/emotive-subscriber-engine-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emotive-subscriber-engine-overlay.yaml
- group: other
  href: https://artifacts.apis.io/emotive/overlays/emotive-sensus-webhook-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emotive-sensus-webhook-overlay.yaml
- group: other
  href: https://artifacts.apis.io/emotive/overlays/emotive-helpdesk-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emotive-helpdesk-overlay.yaml
- group: other
  href: https://artifacts.apis.io/emotive/overlays/emotive-auth-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emotive-auth-overlay.yaml
- group: other
  href: https://artifacts.apis.io/emotive/overlays/emotive-segments-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emotive-segments-overlay.yaml
- group: other
  href: https://artifacts.apis.io/emotive/overlays/emotive-experiences-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emotive-experiences-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.emotive.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.emotive.io/pricing/sms
- group: company
  title: ''
  type: Blog
  url: https://www.emotive.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.emotive.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.emotive.io/privacy
- group: start
  title: ''
  type: Login
  url: https://www.emotiveapp.co/
- group: operate
  title: ''
  type: Support
  url: https://www.emotive.io/customer-success
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.emotive.io/
- group: docs
  title: ''
  type: Documentation
  url: https://help.emotive.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://emotive.gitbook.io/emotive-lists
- group: docs
  title: ''
  type: APIReference
  url: https://emotive.gitbook.io/emotive-lists/reference/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://emotive.gitbook.io/emotive-lists/integration-setup-instructions
- group: operate
  title: ''
  type: StatusPage
  url: https://status.emotive.io/
- group: design
  href: https://artifacts.apis.io/emotive/lifecycle/emotive-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/emotive-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/emotive/security/emotive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emotive-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/emotive/llms/emotive-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emotive-llms.txt
- group: agent
  href: https://artifacts.apis.io/emotive/well-known/emotive-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/emotive-well-known.yml
- group: other
  href: https://artifacts.apis.io/emotive/a2a/emotive-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/emotive-a2a.yml
- group: agent
  href: https://artifacts.apis.io/emotive/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/emotive/conformance/emotive-conformance.yml
  title: ''
  type: Conformance
  url: conformance/emotive-conformance.yml
- group: auth
  href: https://artifacts.apis.io/emotive/conformance/emotive-conformance.yml
  title: ''
  type: Compliance
  url: conformance/emotive-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/emotive/plans/emotive-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/emotive-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/emotive/rate-limits/emotive-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/emotive-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/emotive/components/emotive-components.yml
  title: ''
  type: Components
  url: components/emotive-components.yml
- group: operate
  title: ''
  type: Contact
  url: mailto:info@emotive.io
- group: commercial
  href: https://artifacts.apis.io/emotive/terms/emotive-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/emotive-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/emotive/privacy/emotive-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/emotive-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/emotive/eligibility/emotive-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/emotive-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/emotive/ai-preferences/emotive-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/emotive-ai-preferences.yml
created: '2026-07-17'
description: 'Emotive is an SMS marketing platform for eCommerce brands, combining two-way conversational text messaging, behavioral triggers, and automation with a dedicated managed service (TextPros) of ex-agency SMS strategists and copywriters. Its products include SMS Marketing campaigns and flows, CartAI cart-recovery pixel technology, multi-touch Attribution analytics, RealLink branded short links, and integrations with eCommerce platforms, email service providers, and business tools. Emotive markets a "5X ROI guarantee" to Shopify and other direct-to-consumer merchants. The company was surfaced as a portfolio company of CRV and was acquired by Privy. Emotive runs a real, publicly documented developer surface: an Open API for order tracking, manual opt-outs and custom events on api.emotiveapp.co; a Lists / Subscriber API documented in GitBook; and an API gateway at api-gw.emotiveapp.co that serves five OpenAPI 3.0.2 documents (Helpdesk, Sensus Webhooks, Auth Server, Segments, Experiences).
  Its Mintlify knowledge base publishes an llms.txt, an A2A agent card, a packaged Agent Skill and an anonymous remote MCP server.'
finops:
- has_sources: true
  method: derived
  name: Emotive Finops
  primary_unit: subscription
  service_category: ''
  slug: emotive-finops
  template: false
image: https://www.emotive.io/assets/brand/emotive-symbol-blue-on-transparent.png
layout: provider
mcp_servers:
- description: Remote MCP server at help.emotive.io over streamable HTTP; 3 tools listed.
  name: Emotive Knowledge Base MCP Server
  slug: emotive-knowledge-base-mcp-server
modified: '2026-08-13'
name: Emotive
nav: Providers
network: true
overview: 'Emotive publishes 13 API contracts, indexed on the [APIs.io](https://apis.io/) network as 36 APIs, including Admin API, Auth0 API, Authentication Source API, and 33 more. Tagged areas include Company, Marketing, SMS, Messaging, and E-Commerce.


  The Emotive catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Emotive''s developer surface includes pricing, engineering blog, support, documentation, API reference, getting-started guide, and 32 more developer resources.'
plans:
- name: Emotive Plans Pricing
  plan_count: 4
  slug: emotive-plans-pricing
- name: Emotive Price Estimates
  plan_count: 0
  slug: emotive-price-estimates
random_paper: 1
rate_limits:
- limit_count: 0
  name: Emotive Rate Limits
  slug: emotive-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Emotive API Rules
  rule_count: 54
  severity_counts:
    error: 35
    hint: 0
    info: 3
    warn: 16
  slug: emotive-rules
score:
  band: strong
  composite: 57.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 20.4
      score: 20.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.73
  coverage:
    artifact_dirs: 37
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 31.8
    contract_quality: 55.6
    developer_ergonomics: 62.8
    discoverability: 80.0
    operational_transparency: 21.4
  previous_composite: 57.7
  provenance:
    conformance: first-party
    contracts:
      callable: 10.7
      derived: 0
      marker_coverage: 85.7
      total: 35
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/emotive/emotive-2026-07-25T213253.png
security:
- kind: authentication
  name: Emotive Authentication
  slug: emotive-authentication
  summary_line: apiKey/http · 6 schemes
- kind: domain-security
  name: Emotive Domain Security
  slug: emotive-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: emotive-connect-a-custom-helpdesk
  slug: emotive-connect-a-custom-helpdesk
  url: https://artifacts.apis.io/emotive/skills/emotive-connect-a-custom-helpdesk.md
- name: emotive-opt-in-a-subscriber
  slug: emotive-opt-in-a-subscriber
  url: https://artifacts.apis.io/emotive/skills/emotive-opt-in-a-subscriber.md
- name: Emotive
  slug: emotive-provider-published-skill
  url: https://artifacts.apis.io/emotive/skills/emotive-provider-published-skill.md
- name: emotive-track-an-order
  slug: emotive-track-an-order
  url: https://artifacts.apis.io/emotive/skills/emotive-track-an-order.md
- name: emotive-unsubscribe-and-events
  slug: emotive-unsubscribe-and-events
  url: https://artifacts.apis.io/emotive/skills/emotive-unsubscribe-and-events.md
slug: emotive
tags:
- Company
- Marketing
- SMS
- Messaging
- E-Commerce
- Marketing Automation
- Text Message Marketing
- Conversational Commerce
- Webhook
- Customer Data
- Segmentation
- Attribution
- A2A
website: https://www.emotive.io/
---
