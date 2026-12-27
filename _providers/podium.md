---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.6
  scored_at: '2026-12-26'
api_count: 12
apis:
- baseURL: https://api.podium.com/v4/
  baseurl_source: declared
  description: The Appointment API from Podium — 1 operation(s) for appointment.
  name: Podium Appointment API
  phrasing_intents:
  - id: appointment.create
    intent: Schedule an appointment
    question: How do I book a customer in for an appointment?
  phrasing_ops: 1
  slug: podium-appointment-api
- baseURL: https://api.podium.com/v4/
  baseurl_source: declared
  description: The Call API from Podium — 1 operation(s) for call.
  name: Podium Call API
  phrasing_intents:
  - id: call.get
    intent: Get a phone call
    question: How do I look up a phone call by its UID?
  phrasing_ops: 1
  slug: podium-call-api
- baseURL: https://api.podium.com/v4/
  baseurl_source: declared
  description: The Campaign API from Podium — 2 operation(s) for campaign.
  name: Podium Campaign API
  phrasing_intents:
  - id: campaign.index
    intent: List my SMS campaigns
    question: Which SMS campaigns have I set up?
  - id: campaign.create
    intent: Create an SMS campaign
    question: How do I send a text message to subscribers at my locations?
  - id: campaign.delete
    intent: Delete an SMS campaign
    question: How do I delete a campaign I no longer need?
  - id: campaign.get
    intent: Get an SMS campaign
    question: What message and status does a specific campaign have?
  - id: campaign.update
    intent: Update an SMS campaign
    question: Can I change the message of an existing campaign?
  phrasing_ops: 5
  slug: podium-campaign-api
- baseURL: https://api.podium.com/v4/
  baseurl_source: declared
  description: The Campaign Interaction API from Podium — 1 operation(s) for campaign interaction.
  name: Podium Campaign Interaction API
  phrasing_intents:
  - id: campaign_interaction.index
    intent: List interactions with a campaign
    question: What has a contact done with a campaign?
  phrasing_ops: 1
  slug: podium-campaign-interaction-api
- baseURL: https://api.podium.com/v4/
  baseurl_source: declared
  description: The Contact API from Podium — 6 operation(s) for contact.
  name: Podium Contact API
  phrasing_intents:
  - id: contact.index
    intent: List contacts
    question: Which contacts do I have in my Podium account?
  - id: contact.create
    intent: Create or update a contact
    question: How do I add a new contact by phone number or email?
  - id: contact.opt_in
    intent: Opt a contact into campaign messages
    question: How do I opt a contact into receiving campaign messages?
  - id: contact.opt_out
    intent: Opt a contact out of campaign messages
    question: How do I stop a contact from getting campaign messages?
  - id: contact.delete
    intent: Delete a contact
    question: How do I delete a contact by phone number or email?
  - id: contact.get
    intent: Look up a contact
    question: How do I find a contact by phone number or email?
  - id: contact.update
    intent: Update a contact
    question: How do I change a contact's phone number or email?
  - id: contact_attribute.delete
    intent: Remove an attribute from a contact
    question: How do I remove an attribute from a contact?
  phrasing_ops: 12
  slug: podium-contact-api
- baseURL: https://api.podium.com/v4/
  baseurl_source: declared
  description: The Contact Attribute API from Podium — 2 operation(s) for contact attribute.
  name: Podium Contact Attribute API
  phrasing_intents:
  - id: contact_entity_attribute.index
    intent: List contact attributes
    question: Which custom attributes have been defined on my contacts?
  - id: contact_entity_attribute.create
    intent: Create a contact attribute
    question: How do I add a custom field to contacts?
  - id: contact_entity_attribute.delete
    intent: Delete a contact attribute
    question: How do I remove a custom field from contacts?
  - id: contact_entity_attribute.get
    intent: Get a contact attribute
    question: What type and label does one contact attribute have?
  - id: contact_entity_attribute.update
    intent: Update a contact attribute
    question: Can I change the data type of an existing contact attribute?
  phrasing_ops: 5
  slug: podium-contact-attribute-api
- baseURL: https://api.podium.com/v4/
  baseurl_source: declared
  description: The Contact Tag API from Podium — 2 operation(s) for contact tag.
  name: Podium Contact Tag API
  phrasing_intents:
  - id: contact_entity_tag.list
    intent: List contact tags
    question: What contact tags exist in my organization?
  - id: contact_entity_tag.create
    intent: Create a contact tag
    question: How do I create a new tag to group contacts?
  - id: contact_entity_tag.get
    intent: Get a contact tag
    question: What label and description does a specific contact tag have?
  - id: contact_entity_tag.update
    intent: Update a contact tag
    question: How do I rename an existing contact tag?
  phrasing_ops: 4
  slug: podium-contact-tag-api
- baseURL: https://api.podium.com/v4/
  baseurl_source: declared
  description: The Conversation API from Podium — 4 operation(s) for conversation.
  name: Podium Conversation API
  phrasing_intents:
  - id: conversation.index
    intent: List conversations
    question: Which conversations have been had with a location's guests?
  - id: conversation.get
    intent: Get a conversation
    question: Can I read the messages in a conversation?
  - id: conversation.update
    intent: Assign or close a conversation
    question: Can I assign a conversation to a team member?
  - id: lead_writeback.get
    intent: Write a lead back to the CRM
    question: Can I send a conversation lead back to the connected CRM?
  - id: conversation_note.create_conversation_note
    intent: Add a note to a conversation
    question: Can I add a note to a conversation?
  phrasing_ops: 5
  slug: podium-conversation-api
- baseURL: https://api.podium.com/v4/
  baseurl_source: declared
  description: The Conversation Assignee API from Podium — 1 operation(s) for conversation assignee.
  name: Podium Conversation Assignee API
  phrasing_intents:
  - id: conversation_assignee.get
    intent: List assignees on a conversation
    question: Who is assigned to a particular conversation?
  - id: conversation_assignee.update
    intent: Assign users to a conversation
    question: How do I assign a team member to a conversation?
  phrasing_ops: 2
  slug: podium-conversation-assignee-api
- baseURL: https://api.podium.com/v4/
  baseurl_source: declared
  description: The Feedback API from Podium — 1 operation(s) for feedback.
  name: Podium Feedback API
  phrasing_intents:
  - id: feedback.index
    intent: List feedback surveys
    question: Which feedback surveys do I have access to?
  - id: feedback_creation.create
    intent: Create a feedback survey
    question: How do I ask a customer for feedback after a visit?
  phrasing_ops: 2
  slug: podium-feedback-api
- baseURL: https://api.podium.com/v4/
  baseurl_source: declared
  description: The Invoice API from Podium — 6 operation(s) for invoice.
  name: Podium Invoice API
  phrasing_intents:
  - id: invoice.index
    intent: List invoices
    question: Which invoices have been paid or refunded on a given date?
  - id: invoice.create
    intent: Create a card-present or card-not-present invoice
    question: How do I create an invoice that a card reader will process?
  - id: invoice.get
    intent: Get an invoice
    question: What are the details of an invoice I created earlier?
  - id: invoice.cancel
    intent: Cancel an invoice
    question: How do I cancel an invoice so no more payments can be collected?
  - id: invoice.charge
    intent: Charge an invoice with a payment method
    question: How do I charge an invoice using a payment method ID from Stripe?
  - id: invoice.refund
    intent: Refund an invoice
    question: How do I refund a paid invoice?
  - id: invoice.setup
    intent: Create a setup intent for an invoice
    question: How do I create a setup intent so I can tokenize card details for an invoice?
  phrasing_ops: 7
  slug: podium-invoice-api
- baseURL: https://api.podium.com/v4/
  baseurl_source: declared
  description: The Location API from Podium — 2 operation(s) for location.
  name: Podium Location API
  phrasing_intents:
  - id: location.index
    intent: List my locations
    question: Which locations do I have access to?
  - id: location.get
    intent: Get a location
    question: How do I look up one location by its uid?
  - id: location.update
    intent: Update a location
    question: How do I change a location's name or phone number?
  phrasing_ops: 3
  slug: podium-location-api
- baseURL: https://api.podium.com/v4/
  baseurl_source: declared
  description: The Message API from Podium — 6 operation(s) for message.
  name: Podium Message API
  phrasing_intents:
  - id: message.create_campaign_message
    intent: Send a message through a campaign
    question: How do I send a text to a customer through a campaign?
  - id: message.index
    intent: List messages in a conversation
    question: How do I read the messages in a conversation?
  - id: message.get
    intent: Get one message from a conversation
    question: How do I fetch a single message from a conversation?
  - id: message.import
    intent: Import a message from another system
    question: How do I import a message from my old system into a conversation?
  - id: message.send
    intent: Send a message to a contact
    question: How do I send a text to a customer from my own account?
  - id: message.send_with_attachment
    intent: Send a message with an attachment
    question: How do I send a photo or file along with a text?
  phrasing_ops: 6
  slug: podium-message-api
- baseURL: https://api.podium.com/v4/
  baseurl_source: declared
  description: The Organization API from Podium — 1 operation(s) for organization.
  name: Podium Organization API
  phrasing_intents:
  - id: organization.get
    intent: Get an organization
    question: How do I look up an organization by its uid?
  phrasing_ops: 1
  slug: podium-organization-api
- baseURL: https://api.podium.com/v4/
  baseurl_source: declared
  description: The Payment API from Podium — 1 operation(s) for payment.
  name: Podium Payment API
  phrasing_intents:
  - id: payment.get
    intent: Get a payment
    question: How do I look up one payment by its uid?
  phrasing_ops: 1
  slug: podium-payment-api
- baseURL: https://api.podium.com/v4/
  baseurl_source: declared
  description: The Product API from Podium — 4 operation(s) for product.
  name: Podium Product API
  phrasing_intents:
  - id: Product.index
    intent: List products
    question: Which products do I have access to?
  - id: Product.get
    intent: Get a product
    question: How do I look up one product by its ID?
  - id: product_image.delete
    intent: Delete images from a product
    question: How do I remove photos from a product?
  - id: Product.upload_images
    intent: Upload images to a product
    question: How do I add photos to a product?
  phrasing_ops: 4
  slug: podium-product-api
- baseURL: https://api.podium.com/v4/
  baseurl_source: declared
  description: The Reader API from Podium — 1 operation(s) for reader.
  name: Podium Reader API
  phrasing_intents:
  - id: reader.get
    intent: Get a card reader
    question: How do I look up a card reader by its uid?
  phrasing_ops: 1
  slug: podium-reader-api
- baseURL: https://api.podium.com/v4/
  baseurl_source: declared
  description: The Refund API from Podium — 2 operation(s) for refund.
  name: Podium Refund API
  phrasing_intents:
  - id: Refund.create
    intent: Refund a card payment
    question: How do I refund a customer's card payment through a card reader?
  - id: Refund.get
    intent: Get a refund
    question: Has a refund I created been processed?
  phrasing_ops: 2
  slug: podium-refund-api
- baseURL: https://api.podium.com/v4/
  baseurl_source: declared
  description: The Review API from Podium — 2 operation(s) for review.
  name: Podium Review API
  phrasing_intents:
  - id: review.index
    intent: List all reviews
    question: What reviews have I received?
  - id: review.get
    intent: Get a single review
    question: Can I fetch one review by its uid?
  phrasing_ops: 2
  slug: podium-review-api
- baseURL: https://api.podium.com/v4/
  baseurl_source: declared
  description: The Review Attribution API from Podium — 1 operation(s) for review attribution.
  name: Podium Review Attribution API
  phrasing_intents:
  - id: review_attribution.delete
    intent: Remove a user attribution from a review
    question: How do I unattribute a user from a review?
  - id: review_attribution.create
    intent: Attribute a user to a review
    question: How do I attribute a reviewer to a review?
  phrasing_ops: 2
  slug: podium-review-attribution-api
- baseURL: https://api.podium.com/v4/
  baseurl_source: declared
  description: The Review Invite API from Podium — 2 operation(s) for review invite.
  name: Podium Review Invite API
  phrasing_intents:
  - id: review_invite.index
    intent: List review invites
    question: Which review invites have I sent out?
  - id: review_invite.create
    intent: Send a review invite
    question: How do I ask a customer to leave a review?
  - id: review_invite.get
    intent: Get a review invite
    question: What are the details of one review invite?
  phrasing_ops: 3
  slug: podium-review-invite-api
- baseURL: https://api.podium.com/v4/
  baseurl_source: declared
  description: The Review Response API from Podium — 2 operation(s) for review response.
  name: Podium Review Response API
  phrasing_intents:
  - id: review_response.update
    intent: Update a review response
    question: How do I edit a response I already posted to a review?
  - id: review_response.index
    intent: List responses to a review
    question: What responses have been posted to a review?
  - id: review_response.create
    intent: Respond to a review
    question: How do I reply to a customer review?
  phrasing_ops: 3
  slug: podium-review-response-api
- baseURL: https://api.podium.com/v4/
  baseurl_source: declared
  description: The Review Sites Summary API from Podium — 1 operation(s) for review sites summary.
  name: Podium Review Sites Summary API
  phrasing_intents:
  - id: review_sites_summary.index
    intent: Summarize reviews by site
    question: How many reviews have I received on each review site?
  phrasing_ops: 1
  slug: podium-review-sites-summary-api
- baseURL: https://api.podium.com/v4/
  baseurl_source: declared
  description: The Review Summary API from Podium — 1 operation(s) for review summary.
  name: Podium Review Summary API
  phrasing_intents:
  - id: review_summary.index
    intent: Summarize reviews across locations
    question: How do I get a summary of reviews for each location?
  phrasing_ops: 1
  slug: podium-review-summary-api
- baseURL: https://api.podium.com/v4/
  baseurl_source: declared
  description: The Template API from Podium — 2 operation(s) for template.
  name: Podium Template API
  phrasing_intents:
  - id: Template.index
    intent: List message templates
    question: What message templates are available for my locations?
  - id: Template.create
    intent: Create a message template
    question: How do I create a reusable text template for my locations?
  - id: Template.delete
    intent: Delete a message template
    question: How do I delete a template I no longer use?
  - id: Template.update
    intent: Update a message template
    question: Can I change the text of an existing template?
  phrasing_ops: 4
  slug: podium-template-api
- baseURL: https://api.podium.com/v4/
  baseurl_source: declared
  description: The User API from Podium — 2 operation(s) for user.
  name: Podium User API
  phrasing_intents:
  - id: user.index
    intent: List users across my locations
    question: Which people have accounts across all the locations I can access?
  - id: user.get
    intent: Get a user
    question: How do I look up one user by ID?
  phrasing_ops: 2
  slug: podium-user-api
- baseURL: https://api.podium.com/v4/
  baseurl_source: declared
  description: The Webhook API from Podium — 2 operation(s) for webhook.
  name: Podium Webhook API
  phrasing_intents:
  - id: webhook.index
    intent: List my webhooks
    question: Which webhooks am I receiving events for?
  - id: webhook.create
    intent: Subscribe a URL to events
    question: How do I get Podium events sent to my server URL?
  - id: webhook.delete
    intent: Delete a webhook
    question: How do I stop receiving events by removing a webhook?
  - id: webhook.get
    intent: Get a webhook
    question: What URL and events does a particular webhook use?
  - id: webhook.update
    intent: Change a webhook's URL or secret
    question: How do I point an existing webhook at a new URL?
  phrasing_ops: 5
  slug: podium-webhook-api
artifact_total: 52
asyncapis:
- description: ''
  name: Podium Webhooks
  slug: podium-webhooks
collections:
- collection_type: open
  name: Accounts
  slug: open-podium-accounts
- collection_type: open
  name: Appointments
  slug: open-podium-appointments
- collection_type: open
  name: Campaigns
  slug: open-podium-campaigns
- collection_type: open
  name: Contacts
  slug: open-podium-contacts
- collection_type: open
  name: Conversations
  slug: open-podium-conversations
- collection_type: open
  name: Feedback (Surveys)
  slug: open-podium-feedback-surveys
- collection_type: open
  name: Messenger
  slug: open-podium-messenger
- collection_type: open
  name: Payments
  slug: open-podium-payments
- collection_type: open
  name: Phones
  slug: open-podium-phones
- collection_type: open
  name: Products
  slug: open-podium-products
- collection_type: open
  name: Webhooks
  slug: open-podium-webhooks
common:
- group: other
  href: https://artifacts.apis.io/podium/capabilities/podium-capability-edges.yml
  title: Podium Business Capability Map
  type: CapabilityMap
  url: capabilities/podium-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/podium/overlays/podium-accounts-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/podium-accounts-overlay.yaml
- group: other
  href: https://artifacts.apis.io/podium/overlays/podium-appointments-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/podium-appointments-overlay.yaml
- group: other
  href: https://artifacts.apis.io/podium/overlays/podium-campaigns-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/podium-campaigns-overlay.yaml
- group: other
  href: https://artifacts.apis.io/podium/overlays/podium-contacts-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/podium-contacts-overlay.yaml
- group: other
  href: https://artifacts.apis.io/podium/overlays/podium-conversations-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/podium-conversations-overlay.yaml
- group: other
  href: https://artifacts.apis.io/podium/overlays/podium-feedback-surveys-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/podium-feedback-surveys-overlay.yaml
- group: other
  href: https://artifacts.apis.io/podium/overlays/podium-messenger-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/podium-messenger-overlay.yaml
- group: other
  href: https://artifacts.apis.io/podium/overlays/podium-payments-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/podium-payments-overlay.yaml
- group: other
  href: https://artifacts.apis.io/podium/overlays/podium-phones-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/podium-phones-overlay.yaml
- group: other
  href: https://artifacts.apis.io/podium/overlays/podium-products-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/podium-products-overlay.yaml
- group: other
  href: https://artifacts.apis.io/podium/overlays/podium-reviews-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/podium-reviews-overlay.yaml
- group: other
  href: https://artifacts.apis.io/podium/overlays/podium-webhooks-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/podium-webhooks-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/podium/security/podium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/podium-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.podium.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.podium.com/reference/introduction
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.podium.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/podium
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/podiumhq/
- group: company
  title: ''
  type: Blog
  url: https://www.podium.com/resource-center
- group: commercial
  title: ''
  type: Pricing
  url: https://www.podium.com/getpricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.podium.com
- group: other
  title: ''
  type: X
  url: https://twitter.com/podiumhq/
- group: commercial
  href: https://artifacts.apis.io/podium/plans/podium-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/podium-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/podium/rate-limits/podium-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/podium-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/podium/finops/podium-finops.yml
  title: ''
  type: FinOps
  url: finops/podium-finops.yml
- group: auth
  href: https://artifacts.apis.io/podium/authentication/podium-authentication.yml
  title: ''
  type: Authentication
  url: authentication/podium-authentication.yml
- group: auth
  href: https://artifacts.apis.io/podium/scopes/podium-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/podium-scopes.yml
- group: design
  href: https://artifacts.apis.io/podium/conventions/podium-conventions.yml
  title: ''
  type: Conventions
  url: conventions/podium-conventions.yml
- group: design
  href: https://artifacts.apis.io/podium/conventions/podium-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/podium-conventions.yml
- group: design
  href: https://artifacts.apis.io/podium/errors/podium-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/podium-problem-types.yml
- group: design
  href: https://artifacts.apis.io/podium/lifecycle/podium-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/podium-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/podium/changelog/podium-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/podium-changelog.yml
- group: design
  href: https://artifacts.apis.io/podium/conformance/podium-conformance.yml
  title: ''
  type: Conformance
  url: conformance/podium-conformance.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.podium.com
- group: start
  href: https://artifacts.apis.io/podium/sandbox/podium-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/podium-sandbox.yml
- group: design
  href: https://artifacts.apis.io/podium/data-model/podium-data-model.yml
  title: ''
  type: DataModel
  url: data-model/podium-data-model.yml
- group: build
  href: https://artifacts.apis.io/podium/packages/podium-packages.yml
  title: ''
  type: Packages
  url: packages/podium-packages.yml
- group: build
  href: https://artifacts.apis.io/podium/packages/podium-packages.yml
  title: ''
  type: SDKs
  url: packages/podium-packages.yml
- group: design
  href: https://artifacts.apis.io/podium/asyncapi/podium-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/podium-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/podium/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/podium/llms/podium-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/podium-llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://docs.podium.com/reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.podium.com/docs/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/podium
- group: operate
  title: ''
  type: Support
  url: https://www.podium.com/knowledgebase/s
- group: start
  title: ''
  type: Login
  url: https://auth.podium.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legal.podium.com/#termsofservice-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.podium.com/#privacypolicy-us
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/podiumhq/podium-s-api-workspace
- group: commercial
  href: https://artifacts.apis.io/podium/terms/podium-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/podium-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/podium/privacy/podium-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/podium-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/podium/compliance/podium-compliance.yml
  title: ''
  type: Attestations
  url: compliance/podium-compliance.yml
- group: other
  href: https://artifacts.apis.io/podium/eligibility/podium-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/podium-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/podium/ai-preferences/podium-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/podium-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/podium/data-license/podium-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/podium-data-license.yml
created: '2026-06-13'
description: Podium is a customer communication platform providing a REST API for local businesses to manage text-based conversations, reviews, payment requests, lead capture forms, webchat, and AI-driven lead conversion. The API is organized around REST with predictable resource-oriented URLs, JSON-encoded responses, and OAuth 2.0 authentication.
finops:
- has_sources: true
  method: derived
  name: Podium Finops
  primary_unit: ''
  service_category: ''
  slug: podium-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/podium.png
jsonld:
- class_count: 18
  name: Podium Context
  property_count: 3
  slug: podium-context
layout: provider
modified: '2026-08-14'
name: Podium
nav: Providers
network: true
overview: 'Podium publishes 12 API contracts, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Appointment API, Call API, Campaign API, and 24 more. Tagged areas include Customer Communication, Reviews, Messaging, Payments, and Web Chat.


  The Podium catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Podium''s developer surface includes documentation, engineering blog, pricing, authentication, changelog, sandbox, API reference, and 49 more developer resources.'
plans:
- name: Podium Plans Pricing
  plan_count: 1
  slug: podium-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 1
  name: Podium Rate Limits
  slug: podium-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Podium API Rules
  rule_count: 51
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 5
  slug: podium-rules
scopes:
- name: Podium Scopes
  scope_count: 25
  slug: podium-scopes
  summary_line: 25 scopes · authorizationCode
score:
  band: strong
  composite: 56.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.95
      facet: regulatory
      mean: 20.4
      score: 26.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.49
  coverage:
    artifact_dirs: 42
    catalog_earned: 68.5
    catalog_earned_first_party: 16.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 59.5
    developer_ergonomics: 64.5
    discoverability: 71.4
    operational_transparency: 52.4
  previous_composite: 56.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 27
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/podium/podium-2026-06-20T191840.png
security:
- kind: authentication
  name: Podium Authentication
  slug: podium-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Podium Domain Security
  slug: podium-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Podium Trust Center
  slug: podium-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: Invoice a customer and collect payment
  slug: podium-invoice-and-collect-payment
  url: https://artifacts.apis.io/podium/skills/podium-invoice-and-collect-payment.md
- name: Request a review and respond to it
  slug: podium-request-and-respond-to-reviews
  url: https://artifacts.apis.io/podium/skills/podium-request-and-respond-to-reviews.md
- name: Send a message to a customer
  slug: podium-send-a-message
  url: https://artifacts.apis.io/podium/skills/podium-send-a-message.md
- name: Sync contacts, attributes and tags
  slug: podium-sync-contacts
  url: https://artifacts.apis.io/podium/skills/podium-sync-contacts.md
slug: podium
tags:
- Customer Communication
- Reviews
- Messaging
- Payments
- Web Chat
- Local Business
- SMS
- Lead Generation
website: https://www.podium.com/
---
