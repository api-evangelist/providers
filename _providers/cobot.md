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
  - scopes
  - security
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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The original Cobot REST API, still available and still the only surface that carries the webhook subscription API. Documented per-resource on dev.cobot.me/api-docs; Cobot directs new integrations to A
  name: Cobot API v1 (legacy)
  slug: cobot-api-v1
- description: A hosted, remote Model Context Protocol server operated by Cobot at api.cobot.me/mcp. It is live and OAuth 2.0 protected — an anonymous tools/list returns 401 with an RFC 9728 WWW-Authenticate challen
  name: Cobot MCP Server
  slug: cobot-mcp
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: A long-term allocation of a resource to a membership or team.
  name: Cobot Allocation API
  phrasing_intents:
  - id: get-allocation
    intent: Show one resource allocation
    question: What does a single allocation cover and when does it run?
  - id: get-space-allocations
    intent: List allocations overlapping a date range
    question: Which allocations in a space overlap a given date range?
  phrasing_ops: 2
  slug: cobot-allocation-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Approving terms & conditions, privacy policies etc. as a member of a space.
  name: Cobot Approval API
  phrasing_intents:
  - id: get-missing-terms-approvals
    intent: List terms I haven't approved
    question: Which terms have I not yet approved in a space?
  - id: create-terms-approvals
    intent: Approve terms for a space
    question: How do I accept the terms of service for a space?
  phrasing_ops: 2
  slug: cobot-approval-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: A help desk article explaning an aspect of the space.
  name: Cobot Article API
  phrasing_intents:
  - id: get-article
    intent: Get a single article
    question: How do I read one article by its ID?
  - id: list-space-articles
    intent: List articles in a space
    question: What articles are in a given space?
  phrasing_ops: 2
  slug: cobot-article-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: A booking of a resource in the booking calendar.
  name: Cobot Booking API
  phrasing_intents:
  - id: create-admin-booking
    intent: Book a space as an admin
    question: How does an admin book a space for a member?
  - id: get-recurring-bookings
    intent: List a recurring booking
    question: What recurring bookings belong to a recurring booking?
  - id: delete-following-recurring-bookings
    intent: Delete a recurring booking and its future instances
    question: How do I delete a recurring booking and all future instances?
  - id: post-bookings-preview
    intent: Preview bookings for a membership
    question: Can I preview what a membership booking would look like before creating it?
  - id: delete-space-booking
    intent: Delete a space booking
    question: How do I delete a booking I made in a space?
  - id: get-booking
    intent: Get a single booking
    question: How do I look up one booking by its ID?
  - id: update-space-booking
    intent: Update a space booking
    question: How do I change the time or details of a booking I made?
  - id: get-membership-bookings
    intent: List a membership's bookings in a time range
    question: Which bookings does a membership have in a given time range?
  phrasing_ops: 10
  slug: cobot-booking-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Booking credits are added to plans and give memberships free booking time or a fixed amount of free bookings. The hourly rate of a resource can also be customized.
  name: Cobot Booking Credit API
  phrasing_intents:
  - id: get-membership-booking-credits
    intent: List a membership's booking credits
    question: How many booking credits does a membership have left?
  phrasing_ops: 1
  slug: cobot-booking-credit-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Email customizations for emails that can be sent via Cobot.
  name: Cobot Built-in Email Customizations API
  phrasing_intents:
  - id: get-built-in-email-customizations
    intent: List built-in email customizations for a space
    question: Which built-in emails can I customize for my space?
  - id: get-built-in-email-customization
    intent: Get one built-in email customization
    question: How do I read a single built-in email customization by its key?
  phrasing_ops: 2
  slug: cobot-built-in-email-customizations-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Blocks off a space for member/external bookings and drop-in passes.
  name: Cobot Calendar Blocker API
  phrasing_intents:
  - id: get-calendar-blocker
    intent: Show one calendar blocker
    question: How do I see a single calendar blocker?
  - id: get-space-calendar-blockers
    intent: List a space's calendar blockers
    question: Which calendar blockers are set for a space in a date range?
  phrasing_ops: 2
  slug: cobot-calendar-blocker-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Members check in to a space for attendance tracking and for using up their time passes.
  name: Cobot Check In API
  phrasing_intents:
  - id: create-check-in
    intent: Check a membership into a space
    question: How do I check a member into a space?
  - id: create-check-out
    intent: Check out a member from a space
    question: How do I check a member out of a space when they leave?
  - id: get-membership-check-ins
    intent: List a membership's check-ins over a time range
    question: Which spaces has a member checked into over a date range?
  - id: list-space-check-ins-current
    intent: List current check-ins in a space
    question: Which members are still checked in at a space right now?
  phrasing_ops: 4
  slug: cobot-check-in-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Non-member contacts a space has.
  name: Cobot Contact API
  phrasing_intents:
  - id: get-contact
    intent: Get one contact
    question: Can I look up a single contact by id?
  - id: get-space-contacts
    intent: List contacts in a space
    question: Which contacts belong to a space?
  phrasing_ops: 2
  slug: cobot-contact-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Cost centers are used to categorize invoice items. Anything that can be invoiced can be assigned a cost center. When a service/charge is added to an invoice, its cost center will be assigned to the re
  name: Cobot Cost Center API
  phrasing_intents:
  - id: list-space-cost-centers
    intent: List a space's cost centers
    question: Which cost centers has my space set up?
  phrasing_ops: 1
  slug: cobot-cost-center-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: A trial space can be converted to a customer
  name: Cobot Customer API
  phrasing_intents:
  - id: create-customers
    intent: Convert a trial space to a paying customer
    question: How do I turn a trial space user into a paying customer?
  phrasing_ops: 1
  slug: cobot-customer-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: A discount code can be used to offer a discount for various products in a space.
  name: Cobot Discount Code API
  phrasing_intents:
  - id: find-space-discount-code
    intent: Look up a discount code
    question: Is a given discount code still valid for a plan or resource?
  phrasing_ops: 1
  slug: cobot-discount-code-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Purchased drop-in passes.
  name: Cobot Drop-In Pass API
  phrasing_intents:
  - id: get-drop-in-pass
    intent: Get a drop-in pass
    question: How do I look up one drop-in pass a member bought?
  - id: drop-in-pass-cancellation
    intent: Cancel a drop-in pass
    question: How do I cancel a drop-in pass a member bought?
  - id: list-space-drop-in-passes
    intent: List drop-in passes for a time range
    question: Which drop-in passes were sold at a space between two dates?
  phrasing_ops: 3
  slug: cobot-drop-in-pass-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: A purchase of drop-in-passes, currently only supports buying one pass at a time.
  name: Cobot Drop-In Pass Purchase API
  phrasing_intents:
  - id: create-drop-in-pass-purchase
    intent: Buy a drop-in pass
    question: How do I buy a drop-in pass for a member?
  phrasing_ops: 1
  slug: cobot-drop-in-pass-purchase-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Drop-in pass templates are templates for drop-in passes that can be bought by visitors.
  name: Cobot Drop-In Pass Template API
  phrasing_intents:
  - id: get-drop-in-pass-template
    intent: Get a drop-in pass template
    question: What does a drop-in pass template look like?
  - id: get-drop-in-pass-template-availability
    intent: Check a drop-in pass template's availability
    question: When is a drop-in pass template available to buy?
  phrasing_ops: 2
  slug: cobot-drop-in-pass-template-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Spaces can run events for their members or the public. Events are created and later published by admins, at which point members are able to see and attend them. Admins can also create messages for eve
  name: Cobot Event API
  phrasing_intents:
  - id: create-admin-event
    intent: Create an event as an admin
    question: How do I create an event as an admin and keep it a draft?
  - id: get-event
    intent: Get an event
    question: What are the details of a specific event?
  - id: update-event
    intent: Update an event
    question: How do I change the details of an existing event?
  - id: delete-event
    intent: Delete an event
    question: What happens to attendees when an event is deleted?
  - id: attend-event
    intent: Attend an event as a member
    question: How do I sign up for an event as a member?
  - id: get-event-attendance
    intent: Get one event attendance
    question: What are the details of a single event attendance?
  - id: unattend-event
    intent: Unattend an event
    question: How do I leave an event I attended?
  - id: list-event-attendances
    intent: List attendees of an event
    question: Who is attending a particular event?
  phrasing_ops: 18
  slug: cobot-event-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: After a resource has been enabled for external booking (see _External Resource_) it can be booked by visitors (non-members) using external booking endpoints. Making an external booking also results in
  name: Cobot External Booking API
  phrasing_intents:
  - id: create-external-booking
    intent: Create an external booking
    question: How do I create a booking from outside Cobot?
  - id: show-external-booking
    intent: Get an external booking
    question: What are the details of an external booking?
  - id: delete-external-booking
    intent: Cancel an external booking as admin
    question: How do I cancel an external booking as a space admin?
  - id: update-external-booking
    intent: Update an external booking
    question: How do I change an external booking?
  - id: external-booking-cancellation
    intent: Request cancellation of an external booking
    question: How does a visitor request to cancel an external booking?
  - id: preview-external-booking
    intent: Preview an external booking
    question: How do I preview an external booking before creating it?
  - id: get-space-external-bookings
    intent: List a space's external bookings
    question: Which external bookings does a space have?
  phrasing_ops: 7
  slug: cobot-external-booking-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: A space's resources can be enabled for external booking, which means they can be booked by guests without a Cobot account or space membership. All resources enabled for external booking appear under e
  name: Cobot External Resource API
  phrasing_intents:
  - id: create-external-resource
    intent: Create an external resource for a space
    question: How do I add an external booking resource to a space?
  - id: get-external-resource
    intent: Get an external resource
    question: What are the details of an external booking resource?
  - id: patch-external-resource
    intent: Update an external resource
    question: How do I edit an external booking resource?
  - id: delete-external-resource
    intent: Delete an external resource
    question: How do I remove an external booking resource from a space?
  - id: get-external-resource-availbility
    intent: Check an external resource's availability
    question: When is an external booking resource still free to book?
  - id: get-external-resources
    intent: List external resources for a space
    question: Which resources in a space can be booked by non-members?
  - id: get-available-external-resources
    intent: Find external resources available to book
    question: Which external resources are still bookable at a given time?
  phrasing_ops: 7
  slug: cobot-external-resource-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Invoices are automatically generated once a month, based on members' activity. In addition, manual invoices can be generated at any time.
  name: Cobot Invoice API
  phrasing_intents:
  - id: create-invoice-charges
    intent: Charge several invoices at once
    question: How do I charge a batch of invoices in the background?
  - id: post-invoices
    intent: Create a custom invoice
    question: How do I create a custom invoice for a membership?
  - id: get-invoice
    intent: Get one invoice
    question: What are the details of a specific invoice?
  - id: get-invoice-pdf
    intent: Get an invoice as a PDF
    question: How do I download an invoice as a PDF?
  - id: lock-invoice
    intent: Lock an invoice so it can't be edited
    question: How do I lock an invoice so it can't be changed?
  - id: unlock-invoice
    intent: Remove the lock on an invoice
    question: How do I unlock an invoice so I can edit it again?
  - id: create-e-invoice
    intent: Create an e-invoice for an invoice
    question: How do I create a German ZUGFeRD e-invoice for an invoice?
  - id: attach-invoice-pdf
    intent: Attach a PDF to an invoice
    question: Can I attach a PDF to an invoice after locking it, and what happens to the email?
  phrasing_ops: 12
  slug: cobot-invoice-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Admins can send invoice reminders for overdue invoices.
  name: Cobot Invoice Reminder API
  phrasing_intents:
  - id: create-invoice-reminder
    intent: Remind a customer of an overdue invoice
    question: How do I send a reminder to a customer whose invoice is overdue?
  phrasing_ops: 1
  slug: cobot-invoice-reminder-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Represents a person being a member in a space. Can optionally be connected to a User.
  name: Cobot Membership API
  phrasing_intents:
  - id: get-membership
    intent: Get a membership
    question: How do I look up one membership by ID?
  - id: get-network-memberships
    intent: List a network's memberships
    question: Which memberships belong to a network?
  - id: search-network-memberships
    intent: Search a network's memberships
    question: Can I search a network's memberships by name, company or email?
  - id: get-space-memberships
    intent: List a space's memberships
    question: Which memberships in a space have been confirmed before a date and not canceled?
  phrasing_ops: 4
  slug: cobot-membership-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: The plans belonging to a membership. When a membership is signed up one of the space's plans is selected and a copy is created for the membership. A membership's plan can be customized or changed over
  name: Cobot Membership Plan API
  phrasing_intents:
  - id: get-space-membership-plans
    intent: Get membership plan history for a time range
    question: Which membership plans were active for a space during a given period?
  phrasing_ops: 1
  slug: cobot-membership-plan-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Social profile for a membership.
  name: Cobot Membership Profile API
  phrasing_intents:
  - id: get-membership-profile
    intent: Get a membership profile
    question: How do I look up one membership profile by ID?
  - id: patch-membership-profile
    intent: Update a membership profile
    question: How do I edit my own membership profile?
  - id: get-network-membership-profiles
    intent: List membership profiles in a network
    question: Which membership profiles exist across a whole network?
  - id: search-network-membership-profiles
    intent: Search membership profiles in a network
    question: How do I search membership profiles across a network?
  - id: get-space-membership-profiles
    intent: List membership profiles in a space
    question: What membership profiles exist in a single space?
  - id: get-space-published-membership-profiles
    intent: List published membership profiles in a space
    question: Which membership profiles have been published in a space?
  phrasing_ops: 6
  slug: cobot-membership-profile-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Navigation links allow you to embed 3rd party apps on a space's Cobot UI. See also the single page app endpoints.
  name: Cobot Navigation Link API
  phrasing_intents:
  - id: create-navigation-link
    intent: Add a navigation link to a space
    question: How do I add a link to an external app in my Cobot space?
  - id: update-navigation-link
    intent: Update a navigation link
    question: How do I change the URL of a navigation link?
  - id: get-navigation-link
    intent: Get a navigation link
    question: What URL and label does a navigation link have?
  - id: get-space-navigation-links
    intent: List a space's navigation links
    question: Which navigation links has my app created in a space?
  phrasing_ops: 4
  slug: cobot-navigation-link-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Multiple spaces can form a network. This allows their members to access multiple spaces, for example to book resources.
  name: Cobot Network API
  phrasing_intents:
  - id: get-network
    intent: Get a network
    question: What are the details of a network?
  - id: get-network-resource-availabilities
    intent: Check resource availability across a network
    question: Which meeting rooms in my network are free this week?
  phrasing_ops: 2
  slug: cobot-network-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: '*The payment API is in development. Endpoints may be missing or not working yet.* Payments allow any user (i.e. non-members) to pay for items on Cobot via the payment methods a space has set up. For n'
  name: Cobot Payment API
  phrasing_intents:
  - id: create-payment
    intent: Initiate a payment for a purchase
    question: How do I start a payment for an external booking before making it?
  phrasing_ops: 1
  slug: cobot-payment-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Spaces can set up payment methods that members can use to make payments to the space. Payment methods can be automated via a payment provider such as Stripe or manual (e.g. cash, bank transfer).
  name: Cobot Payment Method API
  phrasing_intents:
  - id: get-space-external-bookings-payment-methods
    intent: List payment methods for external bookings
    question: Which payment methods can guests use to pay for an external booking?
  - id: get-space-payment-methods
    intent: List a space's payment methods
    question: What payment methods are set up for my space?
  phrasing_ops: 2
  slug: cobot-payment-method-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Products can be set up by a space and then used as booking extras or to create charges from. Examples are coffee, projectors, additional cleaning services etc.
  name: Cobot Product API
  phrasing_intents:
  - id: get-product
    intent: Get one product
    question: What are the details of a single product?
  - id: get-products
    intent: List products in a space
    question: Which products are available in a space?
  phrasing_ops: 2
  slug: cobot-product-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: A full or partial refund of an invoice.
  name: Cobot Refund API
  phrasing_intents:
  - id: post-refunds
    intent: Refund an invoice
    question: How do I refund a customer's invoice?
  phrasing_ops: 1
  slug: cobot-refund-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: A resource can be booked on an hourly basis using the booking calendar. Examples are conference rooms, presentation equipment, bikes etc.
  name: Cobot Resource API
  phrasing_intents:
  - id: get-network-resource-availabilities
    intent: Check resource availability across a network
    question: Which meeting rooms in my network have space across all locations for a time range?
  - id: get-network-resources
    intent: List all resources in a network
    question: What resources exist across every space in my network?
  - id: get-available-network-resources
    intent: Find bookable resources available in a network
    question: Which bookable resources in my network still have units free at a given time?
  - id: post-resources
    intent: Create a resource in a space
    question: How do I add a new conference room to a space?
  - id: get-resource
    intent: Get a resource's details
    question: What are the booking times and photo of a specific resource?
  - id: patch-resource
    intent: Update a resource's details
    question: How do I rename or change the photo of an existing resource?
  - id: get-resource-availbility
    intent: See how a bookable resource can be booked
    question: When are times available to book a room?
  - id: get-resources
    intent: List a space's resources
    question: What resources are in a particular space?
  phrasing_ops: 10
  slug: cobot-resource-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Revenue accounts are used to categorize invoice items. Anything that can be invoiced can be assigned a revenue account. When a service/charge is added to an invoice, its revenue account will be assign
  name: Cobot Revenue Account API
  phrasing_intents:
  - id: list-space-revenue-accounts
    intent: List a space's revenue accounts
    question: Which revenue accounts are set up for a space?
  phrasing_ops: 1
  slug: cobot-revenue-account-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: A single page app consists of HTML, CSS and JavaScript code. It can be embedded into the Cobot UI via navigation links.
  name: Cobot Single page app API
  phrasing_intents:
  - id: get-single-page-apps
    intent: List single page apps
    question: Which single page apps have I created?
  - id: create-single-page-app
    intent: Create a single page app
    question: How do I create a single page app for embedding?
  - id: update-single-page-app
    intent: Update a single page app's JavaScript and CSS
    question: Can I change the JavaScript or CSS of an existing embedded app?
  - id: get-single-page-app
    intent: Fetch a single page app
    question: What JavaScript and CSS does a single page app have?
  phrasing_ops: 4
  slug: cobot-single-page-app-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: A coworking space. Spaces can form a network to allow members access to multiple spaces.
  name: Cobot Space API
  phrasing_intents:
  - id: get-space
    intent: Get a space
    question: How do I look up a space by its ID?
  phrasing_ops: 1
  slug: cobot-space-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Billing details of a space.
  name: Cobot Space Billing Details API
  phrasing_intents:
  - id: get-space-billing-details
    intent: Get a space's billing details
    question: What billing details are on file for a space?
  - id: update-space-billing-details
    intent: Update a space's billing details
    question: How do I change the billing address on a space?
  phrasing_ops: 2
  slug: cobot-space-billing-details-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: The payment method a space uses to pay their Cobot subscription.
  name: Cobot Space Payment Method API
  phrasing_intents:
  - id: get-space-payment-method
    intent: Get a space's payment method
    question: What payment method is set up for my Cobot space?
  - id: update-space-payment-method
    intent: Change a space's payment method
    question: How do I change the card a space is charged on?
  phrasing_ops: 2
  slug: cobot-space-payment-method-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Preview of a to-be-created space.
  name: Cobot Space Preview API
  phrasing_intents:
  - id: preview-space
    intent: Preview a space name for a subdomain
    question: Can I check whether a space name is available before creating it?
  phrasing_ops: 1
  slug: cobot-space-preview-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Public profile information such as location, phone, website, social media links.
  name: Cobot Space Profile API
  phrasing_intents:
  - id: get-space-profile
    intent: Get a space profile
    question: Where can I find the profile link for a space?
  phrasing_ops: 1
  slug: cobot-space-profile-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: How much a space pays Cobot, how many members they can have and the extras they have booked.
  name: Cobot Subscription API
  phrasing_intents:
  - id: preview-subscription
    intent: Preview a space's subscription cost
    question: How much would a space's subscription cost for a given number of members?
  - id: get-current-subscription
    intent: Get a space's current subscription
    question: What is the current subscription of a space, including its member limit?
  - id: change-subscription
    intent: Change a space's subscription
    question: How do I upgrade a space to a different subscription tier?
  - id: get-subscriptions
    intent: List all subscription tiers for a space
    question: Which subscription tiers are available to a space?
  phrasing_ops: 4
  slug: cobot-subscription-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: The Team API from Cobot — 2 operation(s) for team.
  name: Cobot Team API
  phrasing_intents:
  - id: get-space-teams
    intent: List teams in a space
    question: Which teams are active in a space?
  - id: get-team
    intent: Get a team
    question: How do I look up one team by ID?
  phrasing_ops: 2
  slug: cobot-team-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: 'These URLs/URL templates enable API clients to provide links to the Cobot web interface without having to hard-code them. Each Url includes a unique, never changing `identifier` and either a `url` or '
  name: Cobot URL API
  phrasing_intents:
  - id: get-space-urls
    intent: List URLs and URL templates for a space
    question: What URLs and URL templates are available in my Cobot space?
  phrasing_ops: 1
  slug: cobot-url-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: A user is used to log in to Cobot via email/password. Users can be admins/members (see Membership) in multiple spaces.
  name: Cobot User API
  phrasing_intents:
  - id: get-user
    intent: Get the current user
    question: Which spaces am I a member of or admin of?
  phrasing_ops: 1
  slug: cobot-user-api
- baseURL: https://api.cobot.me
  baseurl_source: declared
  description: Confirms if a given email address is free to take.
  name: Cobot User Email Preview API
  phrasing_intents:
  - id: preview-user-email
    intent: Check whether an email address is free
    question: Is a given email address already taken in Cobot?
  phrasing_ops: 1
  slug: cobot-user-email-preview-api
artifact_total: 96
asyncapis:
- description: ''
  name: Cobot Webhooks
  slug: cobot-webhooks
collections:
- collection_type: open
  name: Cobot Allocation API
  slug: open-cobot-allocation-api
- collection_type: open
  name: Cobot Approval API
  slug: open-cobot-approval-api
- collection_type: open
  name: Cobot Article API
  slug: open-cobot-article-api
- collection_type: open
  name: Cobot Booking API
  slug: open-cobot-booking-api
- collection_type: open
  name: Cobot Booking Credit API
  slug: open-cobot-booking-credit-api
- collection_type: open
  name: Cobot Built-in Email Customizations API
  slug: open-cobot-built-in-email-customizations-api
- collection_type: open
  name: Cobot Calendar Blocker API
  slug: open-cobot-calendar-blocker-api
- collection_type: open
  name: Cobot Check In API
  slug: open-cobot-check-in-api
- collection_type: open
  name: Cobot Contact API
  slug: open-cobot-contact-api
- collection_type: open
  name: Cobot Cost Center API
  slug: open-cobot-cost-center-api
- collection_type: open
  name: Cobot Customer API
  slug: open-cobot-customer-api
- collection_type: open
  name: Cobot Discount Code API
  slug: open-cobot-discount-code-api
- collection_type: open
  name: Cobot Drop-In Pass API
  slug: open-cobot-drop-in-pass-api
- collection_type: open
  name: Cobot Drop-In Pass Purchase API
  slug: open-cobot-drop-in-pass-purchase-api
- collection_type: open
  name: Cobot Drop-In Pass Template API
  slug: open-cobot-drop-in-pass-template-api
- collection_type: open
  name: Cobot Event API
  slug: open-cobot-event-api
- collection_type: open
  name: Cobot External Booking API
  slug: open-cobot-external-booking-api
- collection_type: open
  name: Cobot External Resource API
  slug: open-cobot-external-resource-api
- collection_type: open
  name: Cobot Invoice API
  slug: open-cobot-invoice-api
- collection_type: open
  name: Cobot Invoice Reminder API
  slug: open-cobot-invoice-reminder-api
- collection_type: open
  name: Cobot Membership API
  slug: open-cobot-membership-api
- collection_type: open
  name: Cobot Membership Plan API
  slug: open-cobot-membership-plan-api
- collection_type: open
  name: Cobot Membership Profile API
  slug: open-cobot-membership-profile-api
- collection_type: open
  name: Cobot Navigation Link API
  slug: open-cobot-navigation-link-api
- collection_type: open
  name: Cobot Network API
  slug: open-cobot-network-api
- collection_type: open
  name: Cobot Payment API
  slug: open-cobot-payment-api
- collection_type: open
  name: Cobot Payment Method API
  slug: open-cobot-payment-method-api
- collection_type: open
  name: Cobot Product API
  slug: open-cobot-product-api
- collection_type: open
  name: Cobot Refund API
  slug: open-cobot-refund-api
- collection_type: open
  name: Cobot Resource API
  slug: open-cobot-resource-api
- collection_type: open
  name: Cobot Revenue Account API
  slug: open-cobot-revenue-account-api
- collection_type: open
  name: Cobot Single page app API
  slug: open-cobot-single-page-app-api
- collection_type: open
  name: Cobot Space API
  slug: open-cobot-space-api
- collection_type: open
  name: Cobot Space Billing Details API
  slug: open-cobot-space-billing-details-api
- collection_type: open
  name: Cobot Space Payment Method API
  slug: open-cobot-space-payment-method-api
- collection_type: open
  name: Cobot Space Profile API
  slug: open-cobot-space-profile-api
- collection_type: open
  name: Cobot Subscription API
  slug: open-cobot-subscription-api
- collection_type: open
  name: Cobot Team API
  slug: open-cobot-team-api
- collection_type: open
  name: Cobot URL API
  slug: open-cobot-url-api
- collection_type: open
  name: Cobot User API
  slug: open-cobot-user-api
common:
- group: commercial
  href: https://artifacts.apis.io/cobot/plans/cobot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cobot-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/cobot/capabilities/cobot-capability-edges.yml
  title: Cobot Business Capability Map
  type: CapabilityMap
  url: capabilities/cobot-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/cobot/overlays/cobot-api2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cobot-api2-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.cobot.me/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.cobot.me/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.cobot.me/api2
- group: docs
  title: ''
  type: APIReference
  url: https://dev.cobot.me/api2
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.cobot.me/page/extending-cobot
- group: operate
  title: ''
  type: Support
  url: https://www.cobot.me/en/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://helpcenter.cobot.me/en/
- group: company
  title: ''
  type: Blog
  url: https://blog.cobot.me/
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.cobot.me/rss/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cobot
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cobot.me/en/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.cobot.me/sign-up-space
- group: start
  title: ''
  type: Login
  url: https://www.cobot.me/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cobot.me/en/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cobot.me/en/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://www.cobotstatus.me/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.cobot.me/pages/api_changes
- group: build
  title: ''
  type: Integrations
  url: https://www.cobot.me/en/integrations
- group: build
  href: https://artifacts.apis.io/cobot/packages/cobot-packages.yml
  title: ''
  type: Packages
  url: packages/cobot-packages.yml
- group: build
  href: https://artifacts.apis.io/cobot/packages/cobot-packages.yml
  title: ''
  type: SDKs
  url: packages/cobot-packages.yml
- group: agent
  href: https://artifacts.apis.io/cobot/well-known/cobot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cobot-well-known.yml
- group: agent
  href: https://artifacts.apis.io/cobot/llms/cobot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cobot-llms.txt
- group: agent
  href: https://artifacts.apis.io/cobot/mcp/cobot-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cobot-mcp.yml
- group: build
  href: https://artifacts.apis.io/cobot/mcp/cobot-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cobot-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/cobot/asyncapi/cobot-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cobot-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/cobot/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cobot/conventions/cobot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cobot-conventions.yml
- group: design
  href: https://artifacts.apis.io/cobot/conformance/cobot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cobot-conformance.yml
- group: design
  href: https://artifacts.apis.io/cobot/errors/cobot-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cobot-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cobot/lifecycle/cobot-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cobot-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cobot/data-model/cobot-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cobot-data-model.yml
- group: operate
  href: https://artifacts.apis.io/cobot/changelog/cobot-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cobot-changelog.yml
- group: auth
  href: https://artifacts.apis.io/cobot/security/cobot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cobot-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cobot/authentication/cobot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cobot-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cobot/scopes/cobot-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cobot-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/cobot/terms/cobot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cobot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cobot/privacy/cobot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cobot-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cobot/eligibility/cobot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cobot-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cobot/data-license/cobot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cobot-data-license.yml
created: '2026-08-09'
description: 'Cobot is coworking and flexible-workspace management software, built and operated by Upstream - Agile GmbH in Berlin, Germany. It runs the day-to-day of a coworking space or space network from one platform: memberships and plans, resource and meeting-room bookings, drop-in passes, events and ticketing, check-ins, automated invoicing and online payments, a white-label member portal and mobile app, analytics, and door access-control integrations (Kisi, Salto KS, Tapkey, Sensorberg, dormakaba Exivo). Cobot publishes a genuinely open developer surface: a 134-operation OpenAPI 3.1 contract for API 2 that follows the JSON:API standard, a legacy v1 REST API with a documented webhook event catalog, OAuth 2.0 with authorization-code + PKCE and dynamic client registration, OpenID Connect, an RFC 9727 api-catalog document, RFC 9728 protected-resource metadata, an llms.txt, and an OAuth-protected hosted MCP server at api.cobot.me/mcp.'
finops:
- has_sources: true
  method: derived
  name: Cobot Finops
  primary_unit: subscription
  service_category: ''
  slug: cobot-finops
  template: false
image: https://dev.cobot.me/api2_logo.webp
layout: provider
mcp_servers:
- description: Cobot operates a hosted, remote MCP server at https://api.cobot.me/mcp. It is UNDOCUMENTED — it appears in no Cobot docs page, no blog post, no llms.txt and no search result — and was found by probing
  name: Cobot MCP
  slug: cobot-mcp
modified: '2026-08-09'
name: Cobot
nav: Providers
network: true
overview: 'Cobot publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 44 APIs, including Allocation API, Approval API, Article API, and 41 more. Tagged areas include Company, Co-Working, Workspace Management, Space Management, and Real Estate.


  The Cobot catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Cobot''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 35 more developer resources.'
plans:
- name: Cobot Plans Pricing
  plan_count: 5
  slug: cobot-plans-pricing
- name: Cobot Price Estimates
  plan_count: 0
  slug: cobot-price-estimates
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Cobot API Rules
  rule_count: 71
  severity_counts:
    error: 56
    hint: 0
    info: 2
    warn: 13
  slug: cobot-rules
scopes:
- name: Cobot Scopes
  scope_count: 60
  slug: cobot-scopes
  summary_line: 60 scopes · authorizationCode
score:
  band: strong
  composite: 60.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.73
      facet: regulatory
      mean: 19.5
      score: 31.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.65
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 31.8
    contract_quality: 68.2
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 60.7
  provenance:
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
    score: 31.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cobot/cobot-2026-08-17T080822.png
security:
- kind: authentication
  name: Cobot Authentication
  slug: cobot-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Cobot Domain Security
  slug: cobot-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
skill_count: 3
skills:
- name: cobot-book-a-meeting-room
  slug: cobot-book-a-meeting-room
  url: https://artifacts.apis.io/cobot/skills/cobot-book-a-meeting-room.md
- name: cobot-check-in-a-member
  slug: cobot-check-in-a-member
  url: https://artifacts.apis.io/cobot/skills/cobot-check-in-a-member.md
- name: cobot-invoice-a-member
  slug: cobot-invoice-a-member
  url: https://artifacts.apis.io/cobot/skills/cobot-invoice-a-member.md
slug: cobot
tags:
- Company
- Co-Working
- Workspace Management
- Space Management
- Real Estate
- Booking
- Reservations
- Membership
- Invoicing
- Payments
- Event
- Access Control
- Software-as-a-Service
- Germany
- JSON:API
- OAuth
- Authentication
website: https://www.cobot.me/
---
