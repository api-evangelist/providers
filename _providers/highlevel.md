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
    auth_clarity: bearer
    cli: half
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
    operation_distinctiveness: mostly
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
  score: 39.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 321
  human_in_the_loop: 3
  name: HighLevel Agentic Access
  operation_count: 575
  slug: highlevel-agentic-access
  summary_line: 575 operations · 321 acting · 3 human-in-the-loop
api_count: 40
apis:
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Social Media Posting API
  name: HighLevel Account API
  phrasing_intents:
  - id: get-account
    intent: List social media accounts for a location
    question: Which social media accounts are connected to a location?
  - id: delete-account
    intent: Disconnect a social media account
    question: How do I disconnect a social media account from a location?
  phrasing_ops: 2
  slug: highlevel-account-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for AI Employees API
  name: HighLevel Actions API
  phrasing_intents:
  - id: create-action
    intent: Add an action to a conversation AI agent
    question: How do I make a conversation AI agent book appointments or send follow-ups?
  - id: list-actions
    intent: List an agent's conversation AI actions
    question: What actions are attached to my conversation AI agent?
  - id: get-action-by-id
    intent: Get a conversation AI action
    question: How do I see the full configuration of one agent action?
  - id: update-action
    intent: Update a conversation AI action
    question: Can I change the trigger conditions of an existing agent action?
  - id: delete-action
    intent: Delete an agent action
    question: How do I permanently remove an action from a conversation agent?
  - id: update-followup-settings
    intent: Change followup settings for conversation actions
    question: How do I adjust followup settings for several conversation actions at once?
  - id: postVoiceAiActions
    intent: Create an action for a voice AI agent
    question: How do I give a voice AI agent the ability to take a call and collect information?
  - id: putVoiceAiActionsByActionId
    intent: Update a voice AI action
    question: Can I change the parameters of an existing voice AI action?
  phrasing_ops: 10
  slug: highlevel-actions-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Affiliate Manager API
  name: HighLevel Affiliates API
  phrasing_intents:
  - id: list-affiliates
    intent: List a location's affiliates
    question: Which affiliates are signed up at a location?
  - id: get-affiliate
    intent: Get one affiliate
    question: How do I look up a single affiliate by id?
  phrasing_ops: 2
  slug: highlevel-affiliates-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Agent Studio APIs
  name: HighLevel Agents API
  phrasing_intents:
  - id: createAgent
    intent: Create a Studio agent with a staging version
    question: How do I create a new agent in Studio with a staging version?
  - id: getAgents
    intent: List Studio agents with a published version
    question: Which Studio agents have a published production version?
  - id: updateAgentVersion
    intent: Update a Studio agent version
    question: How do I change the nodes or edges of an existing Studio agent version?
  - id: updateAgentMetadata
    intent: Rename or re-describe a Studio agent
    question: How do I rename a Studio agent?
  - id: deleteAgent
    intent: Delete a Studio agent and all its versions
    question: How do I delete a Studio agent and every version it has?
  - id: getAgentById
    intent: Get a Studio agent and its versions
    question: What versions does a Studio agent have, and what is its status?
  - id: promoteAndPublish
    intent: Promote a Studio draft version to production
    question: How do I promote a Studio draft version to production?
  - id: executeAgent
    intent: Run a Studio agent and get its output
    question: How do I send a message to a Studio agent and get its reply?
  phrasing_ops: 21
  slug: highlevel-agents-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Marketplace API
  name: HighLevel App Billing Management API
  phrasing_intents:
  - id: get-rebilling-config-for-app
    intent: Get an app's rebilling config
    question: What subscription and usage plans are set up for an app on a sub-account location?
  phrasing_ops: 1
  slug: highlevel-app-billing-management-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Marketplace API
  name: HighLevel App Management API
  phrasing_intents:
  - id: uninstall-application
    intent: Uninstall a marketplace app
    question: How do I remove a marketplace app from my company?
  - id: get-installer-details
    intent: Get the installer of a marketplace app
    question: Which company, location and user installed a marketplace app?
  phrasing_ops: 2
  slug: highlevel-app-management-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Calendars API
  name: HighLevel Appointment Notes API
  phrasing_intents:
  - id: get-appointment-notes
    intent: List notes on an appointment
    question: What notes have been added to a booked appointment?
  - id: create-appointment-note
    intent: Add a note to an appointment
    question: How do I record a note on a booked appointment?
  - id: update-appointment-note
    intent: Edit an appointment note
    question: Can I edit a note already on an appointment?
  - id: delete-appointment-note
    intent: Delete an appointment note
    question: How do I remove a note from an appointment?
  phrasing_ops: 4
  slug: highlevel-appointment-notes-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Contacts API
  name: HighLevel Appointments API
  phrasing_intents:
  - id: get-appointments-for-contact
    intent: List a contact's appointments
    question: What appointments does a contact have scheduled?
  phrasing_ops: 1
  slug: highlevel-appointments-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Associations API
  name: HighLevel Associations API
  phrasing_intents:
  - id: get-association-key-by-key-name
    intent: Look up an association by its key name
    question: How do I find a standard or user-defined association using its key name?
  - id: get-association-by-object-keys
    intent: Find an association by object keys
    question: How do I find the association between two contacts or a contact and a custom object?
  - id: update-association
    intent: Rename the labels on an association
    question: How do I change the labels shown on an association?
  - id: delete-association
    intent: Delete a user-defined association
    question: How do I delete a user-defined association?
  - id: get-association-by-ID
    intent: Get an association by its ID
    question: How do I fetch a system or user-defined association by its ID?
  - id: create-association
    intent: Create a contact-to-custom-object association
    question: How do I link a custom object to a specific contact?
  - id: find-associations
    intent: List all associations for a location
    question: What associations exist for a location?
  phrasing_ops: 7
  slug: highlevel-associations-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Calendars API
  name: HighLevel Availability API
  phrasing_intents:
  - id: getAllSchedules
    intent: List a user's availability schedules
    question: Which calendars is a given user available on?
  - id: getScheduleById
    intent: Get a user availability schedule
    question: What rules and timezone does a specific availability schedule use?
  - id: updateSchedule
    intent: Update a user availability schedule
    question: Can I change the rules or timezone of an existing availability schedule?
  - id: deleteSchedule
    intent: Delete a user availability schedule
    question: Can I permanently remove an availability schedule?
  - id: createSchedule
    intent: Create a user availability schedule
    question: How do I create a new availability schedule for a user?
  - id: add-calendar-to-schedule
    intent: Apply a schedule to a calendar
    question: How do I make an availability schedule apply to a team calendar?
  - id: remove-calendar-from-schedule
    intent: Remove a schedule from a calendar
    question: How do I stop an availability schedule from applying to a calendar?
  phrasing_ops: 7
  slug: highlevel-availability-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Blogs
  name: HighLevel Blogs API
  phrasing_intents:
  - id: check-url-slug-exists
    intent: Check whether a blog post slug is taken
    question: Is a blog post slug already in use on this location?
  - id: update-blog-post
    intent: Update a blog post
    question: How do I edit an existing blog post?
  - id: create-blog-post
    intent: Create a blog post
    question: Can I publish a brand-new blog post to a blog site?
  - id: get-all-blog-authors-by-location
    intent: List blog authors for a location
    question: Who are the blog authors for a location?
  - id: get-all-categories-by-location
    intent: List blog categories for a location
    question: What blog categories exist for a location?
  - id: get-blog-post
    intent: List blog posts on a blog
    question: Which blog posts are published on a blog?
  - id: get-blogs
    intent: List blog sites for a location
    question: Which blog sites exist for a location?
  phrasing_ops: 7
  slug: highlevel-blogs-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Brand Boards API
  name: HighLevel Brand Boards API
  phrasing_intents:
  - id: getBrandBoardsByLocation
    intent: List brand boards for a location
    question: What brand boards exist for a location?
  - id: getBrandBoardById
    intent: Get a brand board
    question: How do I view one brand board's colors and fonts?
  - id: updateBrandBoard
    intent: Update a brand board
    question: How do I change the colors on an existing brand board?
  - id: deleteBrandBoard
    intent: Delete a brand board
    question: How do I delete a brand board?
  - id: createBrandBoard
    intent: Create a brand board
    question: How do I create a brand board with my own logos and colors?
  phrasing_ops: 5
  slug: highlevel-brand-boards-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Contacts API
  name: HighLevel Bulk API
  phrasing_intents:
  - id: create-association
    intent: Bulk update tags on contacts
    question: Can I add or remove several tags on many contacts at once?
  - id: add-remove-contact-from-business
    intent: Add or remove a business from contacts
    question: How do I assign a business to a batch of contacts?
  phrasing_ops: 2
  slug: highlevel-bulk-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for business API
  name: HighLevel Businesses API
  phrasing_intents:
  - id: update-business
    intent: Update a business
    question: How do I change a business's phone number or address?
  - id: delete-Business
    intent: Delete a business
    question: How do I delete a business?
  - id: get-business
    intent: Get a business
    question: How do I look up a business by its ID?
  - id: get-businesses-by-location
    intent: List businesses in a location
    question: Which businesses are in a given location?
  - id: create-business
    intent: Create a business
    question: How do I add a new business to a location?
  phrasing_ops: 5
  slug: highlevel-businesses-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Calendars API
  name: HighLevel Calendar Events API
  phrasing_intents:
  - id: create-appointment
    intent: Schedule an appointment for a contact
    question: How do I book a meeting with a client in a calendar?
  - id: edit-appointment
    intent: Update an appointment
    question: How do I reschedule an existing appointment?
  - id: get-appointment
    intent: Get an appointment
    question: What are the details of a scheduled appointment?
  - id: get-calendar-events
    intent: List appointments in a time range
    question: Which appointments are booked at a location this week?
  - id: get-blocked-slots
    intent: List blocked slots
    question: What time slots are blocked at a location?
  - id: create-block-slot
    intent: Block a time slot
    question: How do I block off a time slot so no appointments can be booked?
  - id: edit-block-slot
    intent: Update a block slot
    question: How do I change the time of an existing block slot?
  - id: delete-event
    intent: Delete an appointment
    question: How do I cancel an appointment?
  phrasing_ops: 8
  slug: highlevel-calendar-events-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Calendars API
  name: HighLevel Calendar Groups API
  phrasing_intents:
  - id: get-groups
    intent: List calendar groups
    question: Which calendar groups exist for my location?
  - id: create-calendar-group
    intent: Create a calendar group
    question: How do I create a new calendar group?
  - id: validate-groups-slug
    intent: Check if a calendar group slug is available
    question: Is a calendar group slug already taken?
  - id: delete-group
    intent: Delete a calendar group
    question: How do I delete a calendar group?
  - id: edit-group
    intent: Rename or edit a calendar group
    question: How do I rename an existing calendar group?
  - id: disable-group
    intent: Deactivate a calendar group
    question: How do I deactivate a calendar group?
  phrasing_ops: 6
  slug: highlevel-calendar-groups-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Calendars API
  name: HighLevel Calendar Notifications API
  phrasing_intents:
  - id: get-event-notification
    intent: List a calendar's notifications
    question: Which email and SMS notifications are set up for a calendar?
  - id: create-event-notification
    intent: Create a calendar notification
    question: How do I add an email notification to a calendar?
  - id: find-event-notification
    intent: Get one calendar notification
    question: What are the settings of a single calendar notification?
  - id: update-event-notification
    intent: Update a calendar notification
    question: How do I change who gets a calendar notification?
  - id: delete-event-notification
    intent: Delete a calendar notification
    question: How do I remove a calendar notification?
  phrasing_ops: 5
  slug: highlevel-calendar-notifications-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Calendars API
  name: 'HighLevel Calendar Resources: Rooms & Equipments API'
  phrasing_intents:
  - id: get-calendar-resource
    intent: Get a calendar resource
    question: How do I look up a room or equipment resource by its ID?
  - id: update-calendar-resource
    intent: Update a calendar resource
    question: Can I change the capacity of a room resource?
  - id: delete-calendar-resource
    intent: Delete a calendar resource
    question: How do I remove a room or equipment resource?
  - id: fetch-calendar-resources
    intent: List calendar resources at a location
    question: Which rooms and equipment are available at a location?
  - id: create-calendar-resource
    intent: Create a calendar resource
    question: How do I add a new room or equipment resource?
  phrasing_ops: 5
  slug: highlevel-calendar-resources-rooms-equipments-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Calendars API
  name: HighLevel Calendars API
  phrasing_intents:
  - id: get-slots
    intent: Get free slots on a calendar
    question: Which time slots are free on a calendar for a date range?
  - id: update-calendar
    intent: Update a calendar
    question: How do I change the slot duration on an existing calendar?
  - id: get-calendar
    intent: Get a calendar
    question: How do I look up one calendar by its ID?
  - id: delete-calendar
    intent: Delete a calendar
    question: How do I delete a calendar I no longer use?
  - id: get-calendars
    intent: List calendars in a location
    question: Which calendars exist in a location?
  - id: create-calendar
    intent: Create a calendar
    question: How do I create a new booking calendar for a location?
  phrasing_ops: 6
  slug: highlevel-calendars-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Contacts API
  name: HighLevel Campaigns API
  phrasing_intents:
  - id: add-contact-to-campaign
    intent: Add a contact to a campaign
    question: How do I add a contact to a campaign?
  - id: remove-contact-from-campaign
    intent: Remove a contact from a campaign
    question: How do I take a contact out of a campaign?
  - id: remove-contact-from-every-campaign
    intent: Remove a contact from all campaigns
    question: How do I take a contact out of every campaign at once?
  - id: fetch-campaigns
    intent: List email campaigns
    question: Which email campaigns are scheduled?
  phrasing_ops: 4
  slug: highlevel-campaigns-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Social Media Posting API
  name: HighLevel Category API
  phrasing_intents:
  - id: get-categories-location-id
    intent: List social media posting categories
    question: What social media posting categories are available for a location?
  - id: get-categories-id
    intent: Get a social media posting category
    question: How do I look up one social media posting category by id?
  phrasing_ops: 2
  slug: highlevel-category-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for products API
  name: HighLevel Collections API
  phrasing_intents:
  - id: get-product-collection
    intent: List product collections
    question: Which product collections exist for a location?
  - id: create-product-collection
    intent: Create a product collection
    question: How do I group products into a collection?
  - id: get-product-collection-id
    intent: Get a product collection
    question: What are the details of one product collection?
  - id: update-product-collection
    intent: Update a product collection
    question: How do I rename a product collection?
  - id: delete-product-collection
    intent: Delete a product collection
    question: How do I remove a product collection?
  phrasing_ops: 5
  slug: highlevel-collections-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Affiliate Manager API
  name: HighLevel Commissions API
  phrasing_intents:
  - id: list-commissions
    intent: List affiliate commissions
    question: How do I see the commissions paid to affiliates?
  phrasing_ops: 1
  slug: highlevel-commissions-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Companies API
  name: HighLevel Companies API
  phrasing_intents:
  - id: get-company
    intent: Get a company
    question: How do I look up a company by its ID?
  phrasing_ops: 1
  slug: highlevel-companies-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Contacts API
  name: HighLevel Contacts API
  phrasing_intents:
  - id: get-contact
    intent: Get a contact
    question: How do I look up one contact by ID?
  - id: update-contact
    intent: Update a contact
    question: Can I change a contact's phone number or email?
  - id: delete-contact
    intent: Delete a contact
    question: How do I remove a contact from a location?
  - id: upsert-contact
    intent: Create or update a contact by email or phone
    question: How do I create a contact or update an existing one by email?
  - id: get-contacts-by-businessId
    intent: List contacts for a business
    question: Which contacts belong to a business?
  - id: create-contact
    intent: Create a contact
    question: How do I add a new contact to a location?
  - id: get-contacts
    intent: List contacts (deprecated)
    question: Is the old contacts list endpoint still available?
  phrasing_ops: 7
  slug: highlevel-contacts-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Conversations API
  name: HighLevel Conversations API
  phrasing_intents:
  - id: get-conversation
    intent: Get a conversation
    question: How do I see the details of a conversation?
  - id: update-conversation
    intent: Update a conversation
    question: How do I mark a conversation as unread?
  - id: delete-conversation
    intent: Delete a conversation
    question: How do I delete a conversation?
  - id: create-conversation
    intent: Create a conversation
    question: How do I start a new conversation with a contact?
  phrasing_ops: 4
  slug: highlevel-conversations-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for payments API
  name: HighLevel Coupons API
  phrasing_intents:
  - id: list-coupons
    intent: List promotional coupons
    question: What promotional coupons are available in my location?
  - id: create-coupon
    intent: Create a promotional coupon
    question: How do I create a new discount coupon for my products?
  - id: update-coupon
    intent: Update an existing coupon
    question: How do I change the discount value on a coupon?
  - id: delete-coupon
    intent: Delete a coupon
    question: How do I permanently remove a coupon from a location?
  - id: get-coupon
    intent: Look up a coupon by its code
    question: How do I see a coupon's details from its promotional code?
  phrasing_ops: 5
  slug: highlevel-coupons-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: API Service for Courses and Memberships
  name: HighLevel Courses API
  phrasing_intents:
  - id: import-courses
    intent: Import courses from a public export
    question: Can I import a batch of courses from a public channel?
  phrasing_ops: 1
  slug: highlevel-courses-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Social Media Posting API
  name: HighLevel CSV API
  phrasing_intents:
  - id: upload-csv
    intent: Upload a social media CSV
    question: How do I upload a CSV of social media posts?
  - id: get-upload-status
    intent: Check social media CSV upload status
    question: Has my social media CSV of scheduled posts finished uploading?
  - id: set-accounts
    intent: Link social media accounts to a CSV
    question: How do I link my social media accounts to a CSV of posts?
  - id: get-csv-post
    intent: Get one social media CSV post
    question: What does a single social media post in my CSV contain?
  - id: start-csv-finalize
    intent: Finalize a social media CSV
    question: How do I finalize a social media CSV so it can be posted?
  - id: delete-csv
    intent: Delete a social media CSV
    question: How do I delete a social media CSV I uploaded?
  - id: delete-csv-post
    intent: Delete one post from a social media CSV
    question: How do I remove a single post from a social media CSV?
  phrasing_ops: 7
  slug: highlevel-csv-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Sub-Account (Formerly location) API
  name: HighLevel Custom Field API
  phrasing_intents:
  - id: get-custom-fields
    intent: List a location's custom fields
    question: What custom fields are defined for a location?
  - id: create-custom-field
    intent: Create a custom field on a location
    question: How do I add a new custom field to a location?
  - id: get-custom-field
    intent: Get a location custom field
    question: How do I look up one custom field on a location?
  - id: update-custom-field
    intent: Update a location custom field
    question: How do I rename a custom field on a location?
  - id: delete-custom-field
    intent: Delete a location custom field
    question: How do I remove a custom field from a location?
  - id: upload-file-customFields
    intent: Upload files to a location's custom fields
    question: How do I upload files to a custom field on a location?
  phrasing_ops: 6
  slug: highlevel-custom-field-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Custom fields are data points that allow you to capture and store specific information tailored to your business requirements. You can create fields across field types like text, numeric, selection op
  name: HighLevel Custom Fields V2 API
  phrasing_intents:
  - id: get-custom-field-by-id
    intent: Get a custom field or folder
    question: How do I look up a custom field by its ID?
  - id: update-custom-field
    intent: Update a custom field
    question: How do I rename a custom field or change its placeholder?
  - id: delete-custom-field
    intent: Delete a custom field
    question: How do I remove a custom field?
  - id: get-custom-fields-by-object-key
    intent: List custom fields for an object
    question: What custom fields exist on a custom object?
  - id: create-custom-field-folder
    intent: Create a custom field folder
    question: How do I group custom fields into a folder?
  - id: update-custom-field-folder
    intent: Rename a custom field folder
    question: How do I rename an existing custom field folder?
  - id: delete-custom-field-folder
    intent: Delete a custom field folder
    question: How do I delete a custom field folder?
  - id: create-custom-field
    intent: Create a custom field
    question: How do I add a new custom field to a custom object?
  phrasing_ops: 8
  slug: highlevel-custom-fields-v2-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Custom menus API
  name: HighLevel Custom Menu Links API
  phrasing_intents:
  - id: get-custom-menu-by-id
    intent: Get a custom menu link
    question: How do I fetch one custom menu link by its ID?
  - id: delete-custom-menu
    intent: Delete a custom menu link
    question: How do I remove a custom menu link from the system?
  - id: update-custom-menu
    intent: Update a custom menu link
    question: How do I change the URL of an existing custom menu link?
  - id: get-custom-menus
    intent: List custom menu links
    question: Which custom menu links exist in my company?
  - id: create-custom-menu
    intent: Create a custom menu link
    question: How do I add a new custom menu link to my company?
  phrasing_ops: 5
  slug: highlevel-custom-menu-links-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for payments API
  name: HighLevel Custom Provider API
  phrasing_intents:
  - id: create-integration
    intent: Create a custom payments integration
    question: How do I add a custom payment gateway to a location?
  - id: delete-integration
    intent: Delete a custom payments integration
    question: How do I remove a custom payment gateway from a location?
  - id: fetch-config
    intent: Get a custom provider's config
    question: What settings does a custom provider use at a location?
  - id: create-config
    intent: Create a custom provider config
    question: How do I set up test and live keys for a custom provider?
  - id: disconnect-config
    intent: Disconnect a custom provider config
    question: How do I disconnect a custom provider from a location?
  - id: custom-provider-marketplace-app-update-capabilities
    intent: Update marketplace app capabilities
    question: How do I turn on subscription schedules for a marketplace app?
  phrasing_ops: 6
  slug: highlevel-custom-provider-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Sub-Account (Formerly location) API
  name: HighLevel Custom Value API
  phrasing_intents:
  - id: get-custom-values
    intent: List a location's custom values
    question: What custom fields are set on a location?
  - id: create-custom-value
    intent: Add a custom value to a location
    question: How do I add a custom field to a location?
  - id: get-custom-value
    intent: Get one custom value on a location
    question: What is the value of one custom field on a location?
  - id: update-custom-value
    intent: Update a custom value on a location
    question: How do I change the value of a custom field on a location?
  - id: delete-custom-value
    intent: Delete a custom value from a location
    question: How do I remove a custom field from a location?
  phrasing_ops: 5
  slug: highlevel-custom-value-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Voice AI API
  name: HighLevel Dashboard API
  phrasing_intents:
  - id: get-call-logs
    intent: List Voice AI call logs for a location
    question: How do I see the call logs of my Voice AI agents at one location?
  - id: getCallLog
    intent: Get one Voice AI call log
    question: How do I look up a single call log by its ID?
  phrasing_ops: 2
  slug: highlevel-dashboard-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: The Documents API from HighLevel — 2 operation(s) for documents.
  name: HighLevel Documents API
  phrasing_intents:
  - id: list-documents-contracts
    intent: List proposals and contracts
    question: Which proposals and contracts are signed or unsigned for a location?
  - id: send-documents-contracts
    intent: Send a contract to a client
    question: How do I send a signed contract to a client?
  phrasing_ops: 2
  slug: highlevel-documents-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Conversations API
  name: HighLevel Email API
  phrasing_intents:
  - id: get-email-by-id
    intent: Get an email message by ID
    question: How do I fetch a single email message by its ID?
  - id: cancel-scheduled-email-message
    intent: Cancel a scheduled email message
    question: How do I cancel an email that is scheduled to go out?
  phrasing_ops: 2
  slug: highlevel-email-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Email ISV API
  name: HighLevel Email Verification API
  phrasing_intents:
  - id: verify-email
    intent: Verify an email address
    question: How do I check whether an email address is valid before sending to it?
  phrasing_ops: 1
  slug: highlevel-email-verification-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for invoice API
  name: HighLevel Estimate API
  phrasing_intents:
  - id: create-new-estimate
    intent: Create an estimate
    question: How do I create a new estimate for a customer?
  - id: update-estimate
    intent: Update an existing estimate
    question: How do I change the items or discount on an estimate I already created?
  - id: delete-estimate
    intent: Delete an estimate
    question: How do I delete an estimate I no longer need?
  - id: generate-estimate-number
    intent: Get the next estimate number
    question: What is the next available estimate number for my location?
  - id: send-estimate
    intent: Send an estimate by id
    question: How do I send an estimate to a customer by its ID?
  - id: create-invoice-from-estimate
    intent: Convert an estimate into an invoice
    question: How do I turn an estimate into an invoice?
  - id: list-estimates
    intent: List estimates
    question: Which estimates have I created for a customer?
  - id: update-estimate-last-visited-at
    intent: Record when an estimate was last viewed
    question: How do I track when a client last opened an estimate?
  phrasing_ops: 13
  slug: highlevel-estimate-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Marketplace API
  name: HighLevel External Auth Migration API
  phrasing_intents:
  - id: migrateConnection
    intent: Migrate an app's external auth connection
    question: How do I move an external authentication connection into the CRM's encrypted storage?
  phrasing_ops: 1
  slug: highlevel-external-auth-migration-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Ad-publishing API
  name: HighLevel Facebook Ads API
  phrasing_intents:
  - id: fb-search-targeting
    intent: Search Facebook targeting options
    question: How do I find Facebook locations and interests to target?
  - id: fb-publish-campaign
    intent: Publish a Facebook campaign
    question: How do I push a Facebook campaign live?
  - id: fb-get-pixels
    intent: Get Facebook conversion pixels
    question: Which Facebook conversion pixels are set up for a location?
  - id: fb-upsert-pixel
    intent: Create or update a Facebook conversion pixel
    question: How do I create a new Facebook conversion pixel?
  - id: fb-get-custom-audiences
    intent: List Facebook custom audiences
    question: What custom audiences exist for a location?
  - id: fb-delete-custom-audience
    intent: Delete a custom audience
    question: How do I delete a custom audience?
  - id: fb-update-custom-audience
    intent: Rename or redescribe a custom audience
    question: How do I rename a custom audience?
  - id: fb-get-custom-audience-by-id
    intent: Get a Facebook custom audience
    question: How do I look up one custom audience by its ID?
  phrasing_ops: 28
  slug: highlevel-facebook-ads-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Ad-publishing API
  name: HighLevel Facebook Integration API
  phrasing_intents:
  - id: fb-get-current-user
    intent: Get the connected Facebook user
    question: Which Facebook user is my location connected to?
  - id: fb-get-pages
    intent: List Facebook pages linked to a location
    question: Which Facebook pages are connected to my location?
  - id: fb-get-instagram-accounts
    intent: List Instagram accounts linked to a Facebook page
    question: Which Instagram accounts are connected to a Facebook page?
  - id: fb-get-page-lead-forms
    intent: List lead gen forms on a Facebook page
    question: What lead gen forms exist on a Facebook page?
  - id: fb-create-page-lead-form
    intent: Create a lead gen form on a Facebook page
    question: How do I create a lead gen form on a Facebook page?
  - id: fb-get-ad-accounts
    intent: List ad accounts for a location
    question: Which Facebook ad accounts are available to a location?
  - id: fb-get-ad-account
    intent: Get details of one ad account
    question: What are the details of a specific Facebook ad account?
  - id: fb-delete-ad-account
    intent: Disconnect an ad account from a location
    question: How do I disconnect a Facebook ad account from a location?
  phrasing_ops: 16
  slug: highlevel-facebook-integration-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Ad-publishing API
  name: HighLevel Facebook Reporting API
  phrasing_intents:
  - id: fb-get-reporting
    intent: Get aggregated Facebook ad reporting
    question: How do I pull aggregated Facebook ad metrics for a location?
  - id: fb-get-campaign-reporting
    intent: Get reporting for one Facebook campaign
    question: How do I see reporting for a single Facebook ad campaign?
  - id: fb-get-reporting-list
    intent: List Facebook campaigns, adsets or ads with reporting
    question: Which Facebook campaigns, adsets or ads have reporting data?
  phrasing_ops: 3
  slug: highlevel-facebook-reporting-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Knowledge Base API
  name: HighLevel Faqs API
  phrasing_intents:
  - id: list
    intent: List FAQs in a knowledge base
    question: What frequently asked questions are in my knowledge base?
  - id: create
    intent: Add a FAQ to a knowledge base
    question: How do I add a new FAQ to a knowledge base?
  - id: update
    intent: Update a knowledge base FAQ
    question: How do I correct a question or answer in a knowledge base?
  - id: delete
    intent: Delete a knowledge base FAQ
    question: How do I remove a FAQ from a knowledge base?
  phrasing_ops: 4
  slug: highlevel-faqs-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Contacts API
  name: HighLevel Followers API
  phrasing_intents:
  - id: add-followers-contact
    intent: Add followers to a contact
    question: How do I add followers to a contact?
  - id: remove-followers-contact
    intent: Remove followers from a contact
    question: How do I stop followers from following a contact?
  - id: add-followers-opportunity
    intent: Add followers to an opportunity
    question: How do I add followers to an opportunity?
  - id: remove-followers-opportunity
    intent: Remove followers from an opportunity
    question: How do I remove followers from an opportunity?
  phrasing_ops: 4
  slug: highlevel-followers-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for forms API
  name: HighLevel Forms API
  phrasing_intents:
  - id: get-forms-submissions
    intent: List form submissions
    question: How do I pull form submissions from a location?
  - id: upload-to-custom-fields
    intent: Upload files to custom fields
    question: How do I attach files to a contact's custom fields?
  - id: get-forms
    intent: List forms
    question: Which forms are set up for a location?
  phrasing_ops: 3
  slug: highlevel-forms-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for funnels API
  name: HighLevel Funnel API
  phrasing_intents:
  - id: getFunnels
    intent: List funnels
    question: What funnels exist in a location?
  - id: getPagesByFunnelId
    intent: List pages in a funnel
    question: What pages are in a funnel?
  - id: getPagesCountByFunnelId
    intent: Count pages in a funnel
    question: How many pages does a funnel have?
  phrasing_ops: 3
  slug: highlevel-funnel-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for AI Employees API
  name: HighLevel Generations API
  phrasing_intents:
  - id: get-generation-details
    intent: Get details of an AI response generation
    question: What system prompt and conversation history went into an AI response?
  phrasing_ops: 1
  slug: highlevel-generations-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Ad-publishing API
  name: HighLevel Google Ads API
  phrasing_intents:
  - id: google-get-conversions
    intent: List Google Ads conversion actions
    question: Which conversion actions are set up in my Google Ads account?
  - id: google-upsert-conversion
    intent: Create or update a Google Ads conversion
    question: How do I add a new conversion action to Google Ads?
  - id: google-get-conversion-by-id
    intent: Get one Google Ads conversion action
    question: What settings does a specific Google Ads conversion have?
  - id: google-delete-conversion
    intent: Delete a Google Ads conversion action
    question: How do I remove a conversion action from Google Ads?
  - id: google-publish-ad
    intent: Publish a Google ad
    question: How do I push a Google ad live?
  - id: google-search-targeting
    intent: Search Google geo-locations for targeting
    question: Which locations can I target with Google ads?
  - id: google-get-keyword-ideas
    intent: Get keyword suggestions for Google Ads
    question: What keywords should I target for a landing page?
  - id: google-get-assets
    intent: List Google Ads creative assets
    question: Which images, videos or call assets are in my Google Ads account?
  phrasing_ops: 22
  slug: highlevel-google-ads-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Ad-publishing API
  name: HighLevel Google Integration API
  phrasing_intents:
  - id: google-get-integration
    intent: Get a location's Google Ads integration
    question: Is Google Ads connected to my location?
  - id: google-create-integration
    intent: Connect a Google Ads account to a location
    question: How do I link a Google Ads account to a location?
  - id: google-get-current-user
    intent: Get the Google user connected to a location
    question: Which Google user is signed in to a location?
  - id: google-get-ad-accounts
    intent: List Google Ads accounts for a location
    question: Which Google Ads accounts can I publish ads from?
  - id: google-get-ad-account-details
    intent: Get details of a Google Ads account
    question: What are the details of a specific Google Ads account?
  - id: google-delete-ad-account
    intent: Disconnect a Google Ads account from a location
    question: How do I unlink a Google Ads account from a location?
  phrasing_ops: 6
  slug: highlevel-google-integration-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Ad-publishing API
  name: HighLevel Google Reporting API
  phrasing_intents:
  - id: google-get-reporting
    intent: Get aggregated Google Ads reporting
    question: How do I pull aggregated Google Ads metrics for a location?
  - id: google-get-reporting-list
    intent: List Google campaigns or ad groups with reporting
    question: Which Google campaigns or ad groups have reporting data?
  - id: google-get-campaign-reporting
    intent: Get reporting for one Google campaign
    question: How do I see reporting metrics for a single Google campaign?
  phrasing_ops: 3
  slug: highlevel-google-reporting-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for payments API
  name: HighLevel Integrations API
  phrasing_intents:
  - id: create-integrationProvider
    intent: Create a white-label payment integration provider
    question: How do I add a new white-label payment provider built on Authorize.net or NMI?
  - id: list-integration-providers
    intent: List white-label payment integration providers
    question: Which payment providers are available as white-label integrations?
  phrasing_ops: 2
  slug: highlevel-integrations-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for invoice API
  name: HighLevel Invoice API
  phrasing_intents:
  - id: generate-invoice-number
    intent: Get the next invoice number for a location
    question: What is the next invoice number for my location?
  - id: get-invoice-settings
    intent: Get invoice settings for a location
    question: What invoice settings are configured for a location?
  - id: get-invoice
    intent: Get an invoice
    question: How do I view one invoice by its ID?
  - id: update-invoice
    intent: Update an existing invoice
    question: Can I change the line items on an invoice after it's created?
  - id: delete-invoice
    intent: Delete an invoice
    question: How do I permanently delete an invoice?
  - id: update-invoice-late-fees-configuration
    intent: Set late fees on an invoice
    question: How do I charge late fees on an invoice?
  - id: void-invoice
    intent: Void an invoice
    question: How do I cancel an invoice without deleting it?
  - id: send-invoice
    intent: Send an invoice to a customer
    question: How do I actually send a created invoice to a customer?
  phrasing_ops: 12
  slug: highlevel-invoice-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Knowledge Base API
  name: HighLevel Knowledge Base API
  phrasing_intents:
  - id: getKnowledgeBaseById
    intent: Get a knowledge base
    question: How do I look up one knowledge base by its ID?
  - id: deleteKnowledgeBase
    intent: Delete a knowledge base
    question: How do I delete a knowledge base?
  - id: updateKnowledgeBase
    intent: Update a knowledge base
    question: How do I rename a knowledge base?
  - id: listAllKnowledgeBasesPaginated
    intent: List knowledge bases for a location
    question: Which knowledge bases exist for a location?
  - id: createKnowledgeBase
    intent: Create a knowledge base
    question: How do I create a new knowledge base?
  phrasing_ops: 5
  slug: highlevel-knowledge-base-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Ad-publishing API
  name: HighLevel LinkedIn Ads API
  phrasing_intents:
  - id: li-get-campaign-group
    intent: Get a LinkedIn ad campaign group
    question: How do I look up a LinkedIn ad campaign group by ID?
  - id: li-publish-campaign-group
    intent: Publish a LinkedIn ad campaign group
    question: How do I push a LinkedIn ad campaign group live?
  - id: li-upsert-campaign-group
    intent: Create or update a LinkedIn ad campaign group
    question: How do I create a LinkedIn ad campaign group with campaigns?
  - id: li-search-targeting
    intent: Search LinkedIn targeting options
    question: How do I find LinkedIn job titles or industries to target?
  - id: li-get-lead-forms
    intent: Get LinkedIn lead gen forms
    question: Which lead gen forms exist for my LinkedIn ad account?
  - id: li-create-lead-form
    intent: Create a LinkedIn lead gen form
    question: How do I create a new lead gen form for LinkedIn ads?
  - id: li-update-ad-status
    intent: Pause or resume a LinkedIn ad
    question: How do I pause a LinkedIn ad or campaign?
  phrasing_ops: 7
  slug: highlevel-linkedin-ads-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Ad-publishing API
  name: HighLevel LinkedIn Integration API
  phrasing_intents:
  - id: li-get-integration
    intent: Get a location's LinkedIn Ads integration
    question: Has this location got a LinkedIn Ads account linked?
  - id: li-create-integration
    intent: Connect a LinkedIn ad account to a location
    question: How do I link a LinkedIn Ads account to a location?
  - id: li-get-ad-accounts
    intent: List LinkedIn ad accounts available to a location
    question: Which LinkedIn Ads accounts can I choose from for a location?
  - id: li-get-ad-account-details
    intent: Get details of one LinkedIn ad account
    question: What are the details of a specific LinkedIn ad account?
  - id: li-delete-ad-account
    intent: Disconnect a LinkedIn ad account from a location
    question: How do I unlink a LinkedIn Ads account from a location?
  - id: li-get-current-user
    intent: Get the LinkedIn user behind a location's connection
    question: Which LinkedIn user is connected to my location?
  phrasing_ops: 6
  slug: highlevel-linkedin-integration-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Ad-publishing API
  name: HighLevel LinkedIn Reporting API
  phrasing_intents:
  - id: li-get-ad-analytics
    intent: Get LinkedIn ad analytics
    question: How do I pull LinkedIn ad performance data for a date range?
  - id: li-get-reporting-list
    intent: List LinkedIn campaigns with reporting
    question: Can I get reporting data for a single LinkedIn campaign?
  - id: li-get-campaign-group-reporting
    intent: Get reporting for a campaign group
    question: Can I get reporting metrics for one LinkedIn campaign group?
  phrasing_ops: 3
  slug: highlevel-linkedin-reporting-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Opportunities API
  name: HighLevel Lost reason API
  phrasing_intents:
  - id: get-lost-reason
    intent: Look up why an opportunity was lost
    question: What reason was given when an opportunity was lost?
  phrasing_ops: 1
  slug: highlevel-lost-reason-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Files API
  name: HighLevel Medias API
  phrasing_intents:
  - id: fetch-media-content
    intent: List files and folders in media storage
    question: How do I list all the files and folders stored in my media library?
  - id: upload-media-content
    intent: Upload file into media storage
    question: How do I upload an image or document to my media library?
  - id: delete-media-content
    intent: Delete a file or folder
    question: How do I permanently delete a file or folder from media storage?
  - id: update-media-object
    intent: Rename a file or folder
    question: How do I rename an existing file or folder in media storage?
  - id: create-media-folder
    intent: Create a folder in media storage
    question: How do I create a new folder inside my media storage?
  - id: bulk-update-media-objects
    intent: Update metadata of many files or folders
    question: How do I update the metadata of several files or folders at once?
  - id: bulk-delete-media-objects
    intent: Trash or delete many files or folders
    question: How do I trash multiple files or folders in one request?
  phrasing_ops: 7
  slug: highlevel-medias-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Conversations API
  name: HighLevel Messages API
  phrasing_intents:
  - id: export-messages-by-location
    intent: Export a location's conversation messages
    question: Can I pull all messages from a location's conversations for a date range?
  - id: get-message
    intent: Get a conversation message
    question: How do I read the details of one message in a conversation?
  - id: get-messages
    intent: Get messages in a conversation
    question: How do I fetch all messages in a conversation?
  - id: send-a-new-message
    intent: Send a message to a contact
    question: How do I send a text or email to a contact through the conversation API?
  - id: add-an-inbound-message
    intent: Add an inbound message to a conversation
    question: How do I record an inbound email or text that came into a conversation?
  - id: add-an-outbound-message
    intent: Add an outbound call to a conversation
    question: How do I log an outbound phone call made from a conversation?
  - id: send-review-reply
    intent: Reply to a Google review
    question: How do I post a public reply to a customer review on Google My Business?
  - id: cancel-scheduled-message
    intent: Cancel a scheduled message
    question: How do I cancel a message that is scheduled to go out later?
  phrasing_ops: 16
  slug: highlevel-messages-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Contacts API
  name: HighLevel Notes API
  phrasing_intents:
  - id: get-all-notes
    intent: List a contact's notes
    question: What notes have been left on a contact?
  - id: create-note
    intent: Add a note to a contact
    question: How do I jot a note on a contact's profile?
  - id: get-note
    intent: Get one note on a contact
    question: What does a specific note on a contact say?
  - id: update-note
    intent: Edit a note on a contact
    question: Can I change the text of a note on a contact?
  - id: delete-note
    intent: Delete a note from a contact
    question: How do I remove a note from a contact?
  phrasing_ops: 5
  slug: highlevel-notes-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for number pools management
  name: HighLevel Number Pools API
  phrasing_intents:
  - id: getNumberPoolList
    intent: List phone number pools
    question: Which phone number pools are available for my location?
  phrasing_ops: 1
  slug: highlevel-number-pools-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for OAuth 2.0 API
  name: HighLevel OAuth 2.0 API
  phrasing_intents:
  - id: get-access-token
    intent: Exchange an authorization code for an access token
    question: How do I get an access token for a location after authorizing my app?
  - id: get-location-access-token
    intent: Get a location access token from an agency token
    question: How do I get a location access token for a specific location?
  - id: get-installed-location
    intent: Find where an app is installed
    question: Which locations have my app installed?
  phrasing_ops: 3
  slug: highlevel-oauth-2-0-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Social Media Posting API
  name: HighLevel Oauth | Facebook API
  phrasing_intents:
  - id: start-facebook-oauth
    intent: Start Facebook OAuth for a location
    question: How do I connect a Facebook page to a location for social posting?
  - id: get-facebook-page-group
    intent: List Facebook pages for a location
    question: Which Facebook pages are connected to a location?
  - id: attach-facebook-page-group
    intent: Attach a Facebook page to a location
    question: How do I attach a Facebook page to a location?
  phrasing_ops: 3
  slug: highlevel-oauth-facebook-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Social Media Posting API
  name: HighLevel Oauth | Google API
  phrasing_intents:
  - id: start-google-oauth
    intent: Start Google OAuth for social media posting
    question: How do I connect a Google account for social media posting?
  - id: get-google-locations
    intent: List Google business locations
    question: Which Google Business locations are connected to a location?
  - id: set-google-locations
    intent: Connect Google business locations to posting
    question: How do I link Google Business locations to social media posting?
  phrasing_ops: 3
  slug: highlevel-oauth-google-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Social Media Posting API
  name: HighLevel Oauth | Instagram API
  phrasing_intents:
  - id: start-instagram-oauth
    intent: Start Instagram OAuth for a location
    question: How do I connect an Instagram account to a location?
  - id: get-instagram-page-group
    intent: Get Instagram professional accounts for a location
    question: Which Instagram professional accounts are linked to a location?
  - id: attach-instagram-page-group
    intent: Attach an Instagram account to a Facebook Page
    question: What do I need to finish linking a chosen Instagram professional account once OAuth is done?
  phrasing_ops: 3
  slug: highlevel-oauth-instagram-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Social Media Posting API
  name: HighLevel Oauth | LinkedIn API
  phrasing_intents:
  - id: start-linkedin-oauth
    intent: Start LinkedIn OAuth for a location
    question: How do I connect a LinkedIn page to a location?
  - id: get-linkedin-page-profile
    intent: Get LinkedIn pages for a location
    question: Which LinkedIn pages are available for a location?
  - id: attach-linkedin-page-profile
    intent: Attach a LinkedIn page to a location
    question: How do I attach a LinkedIn page to a location?
  phrasing_ops: 3
  slug: highlevel-oauth-linkedin-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Social Media Posting API
  name: HighLevel Oauth | Tiktok API
  phrasing_intents:
  - id: start-tiktok-oauth
    intent: Start TikTok social media OAuth
    question: How do I connect a TikTok account to a location?
  - id: get-tiktok-profile
    intent: Get a TikTok account's profile
    question: What profile details are stored for a TikTok account?
  - id: attach-tiktok-profile
    intent: Attach a TikTok account to a location
    question: How do I attach a TikTok account to a location?
  - id: start-tiktok-business-oauth
    intent: Start TikTok business account OAuth
    question: How do I connect my business TikTok account to social media posting?
  - id: get-tiktok-business-profile
    intent: Get a TikTok Business profile
    question: What does the TikTok Business profile endpoint return for a connected business account?
  phrasing_ops: 5
  slug: highlevel-oauth-tiktok-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Social Media Posting API
  name: HighLevel Oauth | Twitter API
  phrasing_intents:
  - id: start-twitter-oauth
    intent: Start Twitter OAuth for a location
    question: How do I connect a Twitter account to a location through social media posting?
  - id: get-twitter-profile
    intent: Get a Twitter account's profile
    question: What are the details of a Twitter account attached to a location?
  - id: attach-twitter-profile
    intent: Attach a Twitter account to a location
    question: How do I attach a Twitter account to a location?
  phrasing_ops: 3
  slug: highlevel-oauth-twitter-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Custom objects are completely customizable objects that allow you to store and manage information tailored to your unique business needs. With custom objects, you can create custom fields, establish r
  name: HighLevel Object Schema API
  phrasing_intents:
  - id: get-object-schema-by-key
    intent: Get a custom object's schema
    question: What fields and properties does a custom object have?
  - id: update-custom-object
    intent: Update a custom object's schema
    question: How do I make a custom object searchable?
  - id: get-object-by-location-id
    intent: List all objects at a location
    question: Which custom objects exist in a location?
  - id: create-custom-object-schema
    intent: Create a custom object
    question: How do I create a custom object?
  phrasing_ops: 4
  slug: highlevel-object-schema-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Opportunities API
  name: HighLevel Opportunities API
  phrasing_intents:
  - id: get-opportunity
    intent: Get an opportunity
    question: How do I look up one opportunity by its ID?
  - id: delete-opportunity
    intent: Delete an opportunity
    question: How do I delete an opportunity I no longer need?
  - id: update-opportunity
    intent: Update an opportunity
    question: Can I change the pipeline stage or monetary value of an opportunity?
  - id: update-opportunity-status
    intent: Change an opportunity's status
    question: How do I mark an opportunity as won or lost?
  - id: Upsert-opportunity
    intent: Upsert an opportunity
    question: How do I create an opportunity or update it if it already exists?
  - id: create-opportunity
    intent: Create an opportunity
    question: How do I create a new sales opportunity for a contact?
  phrasing_ops: 6
  slug: highlevel-opportunities-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for payments API
  name: HighLevel Order fulfillments API
  phrasing_intents:
  - id: create-order-fulfillment
    intent: Ship items for a payment order
    question: How do I record that an order has been shipped?
  - id: list-order-fulfillment
    intent: List an order's fulfillment history
    question: What has been shipped for an order so far?
  phrasing_ops: 2
  slug: highlevel-order-fulfillments-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for payments API
  name: HighLevel Order Notes API
  phrasing_intents:
  - id: list-order-notes
    intent: List notes on an order
    question: Can I see the notes left on an order?
  phrasing_ops: 1
  slug: highlevel-order-notes-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for payments API
  name: HighLevel Orders API
  phrasing_intents:
  - id: list-orders
    intent: List payment orders
    question: How do I see all the payments orders for a location?
  - id: get-order-by-id
    intent: Get a payment order
    question: What are the details of one payment order?
  - id: record-order-payment
    intent: Record a payment on an order
    question: How do I mark an order as paid?
  phrasing_ops: 3
  slug: highlevel-orders-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Affiliate Manager API
  name: HighLevel Payouts API
  phrasing_intents:
  - id: list-payouts
    intent: List affiliate payouts for a location
    question: Which affiliate payouts have been sent to my location?
  phrasing_ops: 1
  slug: highlevel-payouts-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for phone numbers management
  name: HighLevel Phone Numbers API
  phrasing_intents:
  - id: available-numbers
    intent: Search available phone numbers for a location
    question: Which phone numbers are still available to buy for my location?
  - id: purchase-phone-number
    intent: Purchase a phone number for a location
    question: How do I buy a phone number for a location?
  - id: active-numbers
    intent: List a location's active phone numbers
    question: What phone numbers are currently active on my location?
  phrasing_ops: 3
  slug: highlevel-phone-numbers-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Opportunities API
  name: HighLevel Pipelines API
  phrasing_intents:
  - id: get-pipelines
    intent: List opportunity pipelines
    question: What opportunity pipelines exist for a location?
  phrasing_ops: 1
  slug: highlevel-pipelines-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Social Media Posting API
  name: HighLevel Post API
  phrasing_intents:
  - id: get-posts
    intent: List social media posts
    question: Which social media posts have been scheduled or published at a location?
  - id: create-post
    intent: Create a social media post
    question: How do I schedule a post for a social account?
  - id: get-post
    intent: Get a social media post
    question: What content and status does one social media post have?
  - id: edit-post
    intent: Edit a social media post
    question: How do I change the text or media of an existing social post?
  - id: delete-post
    intent: Delete a social media post
    question: How do I delete a social media post?
  - id: bulk-delete-social-planner-posts
    intent: Delete several social media posts at once
    question: Can I clear out many failed or deleted social posts in one request?
  phrasing_ops: 6
  slug: highlevel-post-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Conversations API
  name: HighLevel Preference Management API
  phrasing_intents:
  - id: get-all-custom-subtypes
    intent: List custom conversation subtypes
    question: What custom conversation subtypes are configured for a location?
  - id: create-custom-subtype
    intent: Create a custom conversation subtype
    question: How do I add a custom subtype for a communication channel?
  - id: update-custom-subtype
    intent: Update or archive a custom conversation subtype
    question: How do I archive a custom conversation subtype?
  - id: get-contact-unsubscription-status
    intent: Check a contact's email subscription status
    question: Is a contact subscribed to a particular email?
  - id: user-subscription-change
    intent: Process a user-initiated subscription change
    question: How does a contact unsubscribe from a custom subscription?
  phrasing_ops: 5
  slug: highlevel-preference-management-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for products API
  name: HighLevel Prices API
  phrasing_intents:
  - id: create-price-for-product
    intent: Create a price for a product
    question: How do I add a price to a product?
  - id: list-prices-for-product
    intent: List a product's prices
    question: What prices are set for a product?
  - id: get-list-inventory
    intent: List a location's inventory
    question: What products are in stock at a location?
  - id: update-inventory
    intent: Update stock for several products
    question: How do I adjust stock levels for multiple products at once?
  - id: get-price-by-id-for-product
    intent: Get one price of a product
    question: What are the details of a single price on a product?
  - id: update-price-by-id-for-product
    intent: Update one price of a product
    question: How do I change the amount of a product price?
  - id: delete-price-by-id-for-product
    intent: Delete a price from a product
    question: How do I remove a price from a product?
  phrasing_ops: 7
  slug: highlevel-prices-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for products API
  name: HighLevel Products API
  phrasing_intents:
  - id: bulkUpdate
    intent: Bulk update products in a location
    question: How do I change the price of many products in one location at once?
  - id: bulkEdit
    intent: Bulk edit product prices
    question: Can I edit the prices of several products in a single request?
  - id: get-product-by-id
    intent: Get a product by ID
    question: How do I fetch one product's details by its ID?
  - id: delete-product-by-id
    intent: Delete a product
    question: How do I remove a product from a location?
  - id: update-product-by-id
    intent: Update a product's details
    question: How do I change a product's name, description or price?
  - id: create-product
    intent: Create a product
    question: How do I add a new product to a location?
  - id: list-invoices
    intent: List products
    question: Which products are in a particular store?
  phrasing_ops: 7
  slug: highlevel-products-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Conversations API
  name: HighLevel Providers API
  phrasing_intents:
  - id: live-chat-agent-typing
    intent: Send a typing indicator in live chat
    question: How do I tell the live chat visitor that the agent is typing?
  phrasing_ops: 1
  slug: highlevel-providers-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Custom objects are completely customizable objects that allow you to store and manage information tailored to your unique business needs. With custom objects, you can create custom fields, establish r
  name: HighLevel Records API
  phrasing_intents:
  - id: get-record-by-id
    intent: Get a custom object record
    question: How do I look up a custom object record by its ID?
  - id: update-object-record
    intent: Update a custom object record
    question: How do I edit a custom object record?
  - id: delete-object-record
    intent: Delete a custom object record
    question: How do I delete a custom object record?
  - id: create-object-record
    intent: Create a custom object record
    question: How do I create a record in a custom object?
  phrasing_ops: 4
  slug: highlevel-records-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Sub-Account (Formerly location) API
  name: HighLevel Recurring Tasks API
  phrasing_intents:
  - id: get-recurring-task-by-id
    intent: Get a recurring task
    question: What does a recurring task look like for a location?
  - id: update-recurring-task
    intent: Update a recurring task
    question: Can I change the title or description of a recurring task?
  - id: delete-recurring-task
    intent: Delete a recurring task
    question: Can I stop a recurring task by deleting it?
  - id: create-recurring-task
    intent: Create a recurring task
    question: How do I set up a recurring task for a location?
  phrasing_ops: 4
  slug: highlevel-recurring-tasks-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for funnels API
  name: HighLevel Redirect API
  phrasing_intents:
  - id: create-redirect
    intent: Create a URL redirect
    question: How do I add a new URL redirect for a domain?
  - id: update-redirect-by-id
    intent: Update a URL redirect
    question: How do I change the target of an existing redirect?
  - id: delete-redirect-by-id
    intent: Delete a URL redirect
    question: How do I remove a redirect by its ID?
  - id: fetch-redirects-list
    intent: List URL redirects
    question: What URL redirects are set up for a location?
  phrasing_ops: 4
  slug: highlevel-redirect-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Associations API
  name: HighLevel Relations API
  phrasing_intents:
  - id: create-relation
    intent: Associate two records
    question: How do I link a contact to a custom object record?
  - id: get-relations-by-record-id
    intent: List relations for a record
    question: Which records are linked to a given contact?
  - id: delete-relation
    intent: Delete a relation
    question: How do I unlink two records?
  phrasing_ops: 3
  slug: highlevel-relations-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for products API
  name: HighLevel Reviews API
  phrasing_intents:
  - id: get-product-reviews
    intent: List product reviews
    question: What are the reviews left on my products?
  - id: get-reviews-count
    intent: Count product reviews by status
    question: How many product reviews are waiting on my location?
  - id: update-product-review
    intent: Update a product review
    question: Can I reply to a customer review on a product?
  - id: delete-product-review
    intent: Delete a product review
    question: Can I remove a bad review from a product?
  - id: bulk-update-product-review
    intent: Update product reviews in bulk
    question: How do I change the status of several product reviews at once?
  phrasing_ops: 5
  slug: highlevel-reviews-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: API Service for SaaS
  name: HighLevel Saas API
  phrasing_intents:
  - id: locations-deprecated
    intent: Find locations by Stripe customer or subscription
    question: Which locations belong to a given Stripe customer ID?
  - id: update-saas-subscription-deprecated
    intent: Update a location's SaaS subscription
    question: How do I change the subscription on a location?
  - id: bulk-disable-saas-deprecated
    intent: Disable SaaS for several locations
    question: How do I turn off SaaS for many locations at once?
  - id: enable-saas-location-deprecated
    intent: Enable SaaS on a location
    question: How do I enable SaaS on a sub-account location?
  - id: pause-location-deprecated
    intent: Pause a location's SaaS
    question: How do I pause a location's SaaS subscription?
  - id: update-rebilling-deprecated
    intent: Update rebilling settings for locations
    question: How do I change how a product is rebilled across locations?
  - id: get-agency-plans-deprecated
    intent: List agency subscription plans
    question: What subscription plans are available to my agency?
  - id: get-location-subscription-deprecated
    intent: Get a location's SaaS subscription
    question: What subscription is a location on?
  phrasing_ops: 22
  slug: highlevel-saas-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for invoice API
  name: HighLevel Schedule API
  phrasing_intents:
  - id: create-invoice-schedule
    intent: Create a recurring invoice schedule
    question: How do I set up a recurring invoice for a customer?
  - id: list-invoice-schedules
    intent: List recurring invoice schedules
    question: Which recurring invoice schedules are set up for a location?
  - id: get-invoice-schedule
    intent: Get a recurring invoice schedule
    question: What are the details of one recurring invoice schedule?
  - id: update-invoice-schedule
    intent: Update a recurring invoice schedule
    question: Can I change the schedule or items on an existing recurring invoice?
  - id: delete-invoice-schedule
    intent: Delete a recurring invoice schedule
    question: How do I stop a recurring invoice schedule permanently?
  - id: update-and-schedule-invoice-schedule
    intent: Update a recurring invoice and reschedule it
    question: Can I change a recurring invoice and have it start sending again?
  - id: schedule-invoice-schedule
    intent: Send a recurring invoice schedule to the customer
    question: How do I start sending a recurring invoice to a customer?
  - id: auto-payment-invoice-schedule
    intent: Manage auto-payment on a recurring invoice
    question: Can I turn on or off auto-payment for a recurring invoice?
  phrasing_ops: 9
  slug: highlevel-schedule-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Contacts API
  name: HighLevel Search API
  phrasing_intents:
  - id: search-contacts-advanced
    intent: Search contacts with advanced filters
    question: How do I search contacts by combining several filters at once?
  - id: get-duplicate-contact
    intent: Find a duplicate contact
    question: How do I find a contact that already exists by phone or email?
  - id: search-conversation
    intent: Search conversations
    question: How do I find conversations with a specific contact or assigned user?
  - id: search-locations
    intent: Search sub-accounts (locations)
    question: How do I find a sub-account by email?
  - id: search-opportunity
    intent: Search opportunities
    question: How do I find opportunities in a pipeline stage?
  - id: search-opportunities-advanced
    intent: Search opportunities with advanced filters
    question: How do I search opportunities with advanced filters and pagination?
  - id: search-users
    intent: Search users
    question: How do I find a user by name, email or phone?
  - id: filter-users-by-email
    intent: Find users by email
    question: How do I find users at a company by their email addresses?
  phrasing_ops: 8
  slug: highlevel-search-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Custom objects are completely customizable objects that allow you to store and manage information tailored to your unique business needs. With custom objects, you can create custom fields, establish r
  name: HighLevel Search Object Records API
  phrasing_intents:
  - id: search-object-records
    intent: Search records of a custom object
    question: How do I search a custom object by name or other searchable property?
  phrasing_ops: 1
  slug: highlevel-search-object-records-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: The Shipping Carrier API from HighLevel — 2 operation(s) for shipping carrier.
  name: HighLevel Shipping Carrier API
  phrasing_intents:
  - id: create-shipping-carrier
    intent: Add a shipping carrier
    question: How do I add a new shipping carrier for my location?
  - id: list-shipping-carriers
    intent: List shipping carriers
    question: Which shipping carriers are configured for my location?
  - id: get-shipping-carriers
    intent: Get a shipping carrier
    question: What are the details of one shipping carrier?
  - id: update-shipping-carrier
    intent: Update a shipping carrier
    question: Can I change the callback URL of an existing carrier?
  - id: delete-shipping-carrier
    intent: Delete a shipping carrier
    question: How do I remove a shipping carrier?
  phrasing_ops: 5
  slug: highlevel-shipping-carrier-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: The Shipping Zone API from HighLevel — 3 operation(s) for shipping zone.
  name: HighLevel Shipping Zone API
  phrasing_intents:
  - id: create-shipping-zone
    intent: Create a shipping zone
    question: How do I add a new shipping zone for a location?
  - id: list-shipping-zones
    intent: List shipping zones
    question: Which shipping zones are set up for a location?
  - id: get-shipping-zones
    intent: Get a shipping zone
    question: What countries are in a specific shipping zone?
  - id: update-shipping-zone
    intent: Update a shipping zone
    question: Can I change the countries in an existing shipping zone?
  - id: delete-shipping-zone
    intent: Delete a shipping zone
    question: How do I remove a shipping zone?
  - id: get-available-shipping-zones
    intent: Get shipping rates for an order
    question: What shipping rates are available for an order in a given country?
  phrasing_ops: 6
  slug: highlevel-shipping-zone-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: The Shipping Zone Rates API from HighLevel — 2 operation(s) for shipping zone rates.
  name: HighLevel Shipping Zone Rates API
  phrasing_intents:
  - id: create-shipping-rate
    intent: Create a shipping rate
    question: How do I add a new shipping rate for a store location?
  - id: list-shipping-rates
    intent: List shipping rates in a zone
    question: What shipping rates are set up for a store location?
  - id: get-shipping-rates
    intent: Get one shipping rate
    question: What are the details of a single shipping rate?
  - id: update-shipping-rate
    intent: Update a shipping rate
    question: Can I change the amount of an existing shipping rate?
  - id: delete-shipping-rate
    intent: Delete a shipping rate
    question: How do I remove a shipping rate from a store location?
  phrasing_ops: 5
  slug: highlevel-shipping-zone-rates-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Snapshots API
  name: HighLevel Snapshots API
  phrasing_intents:
  - id: get-custom-snapshots
    intent: List snapshots
    question: Which snapshots have been imported into my company?
  - id: create-snapshot-share-link
    intent: Create a snapshot share link
    question: How do I share a snapshot with a partner?
  - id: get-snapshot-push
    intent: List sub-accounts a snapshot was pushed to
    question: Which sub-accounts received a snapshot push between two dates?
  - id: get-latest-snapshot-push
    intent: Check the latest snapshot push for a location
    question: When did a location last receive a snapshot push?
  phrasing_ops: 4
  slug: highlevel-snapshots-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Social Media Posting API
  name: HighLevel Statistics API
  phrasing_intents:
  - id: get-social-media-statistics
    intent: Get social media analytics for accounts
    question: How do I see posting analytics for my social media accounts?
  phrasing_ops: 1
  slug: highlevel-statistics-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for products API
  name: HighLevel Store API
  phrasing_intents:
  - id: get-product-store-stats
    intent: Get product store stats
    question: How many products are included versus excluded in a store?
  - id: update-store-status
    intent: Include or exclude products in a store
    question: How do I make a product visible or hidden in a store?
  - id: update-display-priority
    intent: Set product display priorities in a store
    question: How do I change the order products appear in a store?
  phrasing_ops: 3
  slug: highlevel-store-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: The Store Setting API from HighLevel — 1 operation(s) for store setting.
  name: HighLevel Store Setting API
  phrasing_intents:
  - id: create-store-setting
    intent: Set a store's shipping origin and notifications
    question: How do I set the shipping origin for a store?
  - id: get-store-settings
    intent: Get a store's settings
    question: What are the settings for a location or agency store?
  phrasing_ops: 2
  slug: highlevel-store-setting-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Sub-Account (Formerly location) API
  name: HighLevel Sub-Account (Formerly Location) API
  phrasing_intents:
  - id: get-location
    intent: Get a sub-account (former location)
    question: What are the details of a sub-account I created?
  - id: put-location
    intent: Update a sub-account (former location)
    question: How do I change the phone number on a location?
  - id: delete-location
    intent: Delete a sub-account (former location)
    question: How do I remove a location from my agency?
  - id: create-location
    intent: Create a sub-account (former location)
    question: Can I create a new location for a client?
  phrasing_ops: 4
  slug: highlevel-sub-account-formerly-location-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for payments API
  name: HighLevel Subscriptions API
  phrasing_intents:
  - id: list-subscriptions
    intent: List subscriptions
    question: Which subscriptions are active on a location?
  - id: get-subscription-by-id
    intent: Get a subscription
    question: How do I look up one subscription by ID?
  phrasing_ops: 2
  slug: highlevel-subscriptions-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for surveys API
  name: HighLevel Surveys API
  phrasing_intents:
  - id: get-surveys-submissions
    intent: List survey submissions
    question: How do I see the responses people gave to a survey?
  - id: get-surveys
    intent: List surveys
    question: What surveys have been created for a location?
  phrasing_ops: 2
  slug: highlevel-surveys-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Social Media Posting API
  name: HighLevel Tag API
  phrasing_intents:
  - id: get-tags-location-id
    intent: List social media tags for a location
    question: What social media tags are set up for a location?
  - id: get-tags-by-ids
    intent: Get social media tags by id
    question: How do I fetch several social media tags by their ids at once?
  phrasing_ops: 2
  slug: highlevel-tag-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Contacts API
  name: HighLevel Tags API
  phrasing_intents:
  - id: add-tags
    intent: Add tags to a contact
    question: How do I tag a contact in Highlevel?
  - id: remove-tags
    intent: Remove tags from a contact
    question: How do I untag a contact?
  - id: get-location-tags
    intent: List tags on a location
    question: What tags are set on a location?
  - id: create-tag
    intent: Create a tag on a location
    question: How do I create a new tag for a location?
  - id: get-tag-by-id
    intent: Get a location tag by ID
    question: What is the name of a tag on a location?
  - id: update-tag
    intent: Rename a location tag
    question: How do I rename an existing tag on a location?
  - id: delete-tag
    intent: Delete a location tag
    question: How do I delete a tag from a location?
  phrasing_ops: 7
  slug: highlevel-tags-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Contacts API
  name: HighLevel Tasks API
  phrasing_intents:
  - id: get-all-tasks
    intent: List a contact's tasks
    question: What tasks are assigned to a contact?
  - id: create-task
    intent: Create a task for a contact
    question: How do I assign a to-do to a contact?
  - id: get-task
    intent: Get one task
    question: Has a specific task been completed?
  - id: update-task
    intent: Update a task
    question: Can I change a task's due date or assignee?
  - id: delete-task
    intent: Delete a task
    question: How do I remove a task from a contact?
  - id: update-task-completed
    intent: Mark a task complete or incomplete
    question: How do I mark a task as done?
  phrasing_ops: 6
  slug: highlevel-tasks-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Sub-Account (Formerly location) API
  name: HighLevel Tasks Search API
  phrasing_intents:
  - id: task-search
    intent: Search a location's tasks
    question: How do I find tasks assigned to a specific user at a location?
  phrasing_ops: 1
  slug: highlevel-tasks-search-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for invoice API
  name: HighLevel Template API
  phrasing_intents:
  - id: create-invoice-template
    intent: Create an invoice template
    question: How do I create a reusable invoice template with items and taxes?
  - id: list-invoice-templates
    intent: List invoice templates
    question: What invoice templates are available for a location?
  - id: get-invoice-template
    intent: Get an invoice template
    question: What items and terms are in a specific invoice template?
  - id: update-invoice-template
    intent: Update an invoice template
    question: How do I change the items or discount on an existing invoice template?
  - id: delete-invoice-template
    intent: Delete an invoice template
    question: How do I delete an invoice template?
  - id: update-invoice-template-late-fees-configuration
    intent: Update an invoice template's late fees
    question: How do I set late fees on an invoice template?
  - id: update-invoice-payment-methods-configuration
    intent: Update an invoice template's payment methods
    question: How do I change which payment methods an invoice template accepts?
  - id: GET-all-or-email-sms-templates
    intent: List email and SMS templates
    question: What email and SMS templates exist for a location?
  phrasing_ops: 9
  slug: highlevel-template-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for emails API
  name: HighLevel Templates API
  phrasing_intents:
  - id: create-template
    intent: Create an email template
    question: How do I create a new email template in the builder?
  - id: fetch-template
    intent: List email templates
    question: What email templates are saved in my location's email builder?
  - id: delete-template
    intent: Delete an email template
    question: How do I delete an email template I no longer use?
  - id: update-template
    intent: Update an email template
    question: How do I edit the HTML of an existing email template?
  - id: list-documents-contracts-templates
    intent: List document and contract templates
    question: Which proposal and estimate templates exist for a location?
  - id: send-documents-contracts-template
    intent: Send a document template to a client
    question: How do I send a proposal template to a client?
  phrasing_ops: 6
  slug: highlevel-templates-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for invoice API
  name: HighLevel Text2 Pay API
  phrasing_intents:
  - id: text2pay-invoice
    intent: Create or send a text2pay invoice
    question: How do I send a text2pay invoice to a customer?
  phrasing_ops: 1
  slug: highlevel-text2pay-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Sub-Account (Formerly location) API
  name: HighLevel Timezone API
  phrasing_intents:
  - id: get-timezones
    intent: List timezones available to a location
    question: Which timezones can I set for a location?
  phrasing_ops: 1
  slug: highlevel-timezone-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for payments API
  name: HighLevel Transactions API
  phrasing_intents:
  - id: list-transactions
    intent: List payment transactions
    question: What payments have been made to a contact or subscription?
  - id: get-transaction-by-id
    intent: Get a payment transaction
    question: How do I look up one payment transaction by its ID?
  phrasing_ops: 2
  slug: highlevel-transactions-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for links API
  name: HighLevel Trigger Links API
  phrasing_intents:
  - id: get-link-by-id
    intent: Get a short link
    question: How do I look up one short link by its ID?
  - id: update-link
    intent: Rename or redirect a short link
    question: Can I change the name or destination of an existing short link?
  - id: delete-link
    intent: Delete an automation trigger link
    question: How do I remove a trigger link from an automation?
  - id: get-links
    intent: List short links for a location
    question: Which short links exist for a location?
  - id: create-link
    intent: Create a short link
    question: How do I create a short link that redirects to a URL?
  phrasing_ops: 5
  slug: highlevel-trigger-links-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for links API
  name: HighLevel Trigger Links Search API
  phrasing_intents:
  - id: search-trigger-links
    intent: Search trigger links
    question: Can I search trigger links by keyword?
  phrasing_ops: 1
  slug: highlevel-trigger-links-search-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for users API
  name: HighLevel Users API
  phrasing_intents:
  - id: get-user
    intent: Get a user
    question: How do I look up a user's profile by ID?
  - id: update-user
    intent: Update a user's profile
    question: How do I change a user's phone number or role?
  - id: delete-user
    intent: Delete a user
    question: How do I remove a user from my account?
  - id: get-user-by-location
    intent: Find users at a location (deprecated)
    question: How do I find users assigned to a location?
  - id: create-user
    intent: Create a user
    question: How do I add a new user to my company?
  phrasing_ops: 5
  slug: highlevel-users-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Marketplace API
  name: HighLevel Wallet Charges API
  phrasing_intents:
  - id: charge
    intent: Charge a developer marketplace wallet
    question: How do I bill a developer's wallet for a metered usage event?
  - id: getCharges
    intent: List marketplace wallet charges
    question: How do I see all the charges I've made to a developer marketplace wallet?
  - id: deleteCharge
    intent: Delete a marketplace wallet charge
    question: How do I remove a charge from a developer's marketplace wallet?
  - id: getSpecificCharge
    intent: Get a marketplace wallet charge
    question: What are the details of one marketplace wallet charge?
  - id: hasFunds
    intent: Check if a wallet has funds
    question: Does the developer's marketplace wallet have enough funds to cover a charge?
  phrasing_ops: 5
  slug: highlevel-wallet-charges-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Knowledge Base API
  name: HighLevel Web Crawler API
  phrasing_intents:
  - id: getAllWebsiteUrlsDataByKnowledgeBase
    intent: List pages trained for a knowledge base
    question: Which pages has the knowledge base crawler already trained?
  - id: discoverWebsite
    intent: Start crawling a website for training
    question: How do I get the knowledge base to crawl a new website?
  - id: deleteTrainedUrlsForKnowledgeBase
    intent: Delete trained pages from a knowledge base
    question: How do I remove pages the crawler already trained?
  - id: getCrawlingStatusForLatestOperation
    intent: Check the latest crawl status
    question: Has the most recent website crawl finished?
  - id: trainDiscoveredUrls
    intent: Train discovered pages into a knowledge base
    question: How do I ingest the pages a crawl discovered into the knowledge base?
  phrasing_ops: 5
  slug: highlevel-web-crawler-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for Contacts API
  name: HighLevel Workflow API
  phrasing_intents:
  - id: add-contact-to-workflow
    intent: Add a contact to a workflow
    question: How do I enroll a contact into a workflow?
  - id: delete-contact-from-workflow
    intent: Remove a contact from a workflow
    question: How do I take a contact out of a workflow?
  phrasing_ops: 2
  slug: highlevel-workflow-api
- baseURL: https://api.gohighlevel.com
  baseurl_source: declared
  description: Documentation for workflows API
  name: HighLevel Workflows API
  phrasing_intents:
  - id: get-workflow
    intent: List workflows for a location
    question: Which workflows are available in a location?
  phrasing_ops: 1
  slug: highlevel-workflows-api
artifact_total: 248
asyncapis:
- description: ''
  name: Highlevel Webhooks
  slug: highlevel-webhooks
common:
- group: company
  title: ''
  type: Blog
  url: https://www.gohighlevel.com/blog
- group: other
  href: https://artifacts.apis.io/highlevel/capabilities/highlevel-capability-edges.yml
  title: HighLevel Business Capability Map
  type: CapabilityMap
  url: capabilities/highlevel-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/highlevel/rate-limits/highlevel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/highlevel-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/highlevel/asyncapi/highlevel-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/highlevel-webhooks.yml
- group: build
  href: https://artifacts.apis.io/highlevel/cli/highlevel-cli.yml
  title: ''
  type: CLI
  url: cli/highlevel-cli.yml
- group: operate
  href: https://artifacts.apis.io/highlevel/changelog/highlevel-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/highlevel-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/highlevel/plans/highlevel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/highlevel-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/highlevel/agentic-access/highlevel-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/highlevel-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/highlevel/rules/highlevel-rules.yml
  title: ''
  type: Spectral
  url: rules/highlevel-rules.yml
- group: design
  href: https://artifacts.apis.io/highlevel/json-ld/highlevel-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/highlevel-context.jsonld
- group: design
  href: https://artifacts.apis.io/highlevel/vocabulary/highlevel-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/highlevel-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/highlevel/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/highlevel/data-model/highlevel-data-model.yml
  title: ''
  type: DataModel
  url: data-model/highlevel-data-model.yml
- group: design
  href: https://artifacts.apis.io/highlevel/errors/highlevel-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/highlevel-problem-types.yml
- group: design
  href: https://artifacts.apis.io/highlevel/conformance/highlevel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/highlevel-conformance.yml
- group: agent
  href: https://artifacts.apis.io/highlevel/llms/highlevel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/highlevel-llms.txt
- group: agent
  href: https://artifacts.apis.io/highlevel/well-known/highlevel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/highlevel-well-known.yml
- group: build
  href: https://artifacts.apis.io/highlevel/packages/highlevel-packages.yml
  title: ''
  type: SDKs
  url: packages/highlevel-packages.yml
- group: build
  href: https://artifacts.apis.io/highlevel/packages/highlevel-packages.yml
  title: ''
  type: Packages
  url: packages/highlevel-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gohighlevel.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.gohighlevel.com/support/home
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gohighlevel.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gohighlevel.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://help.gohighlevel.com/support/solutions/155000000204
- group: docs
  title: ''
  type: Documentation
  url: https://developers.gohighlevel.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoHighLevel
- group: auth
  href: https://artifacts.apis.io/highlevel/authentication/highlevel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/highlevel-authentication.yml
- group: auth
  href: https://artifacts.apis.io/highlevel/security/highlevel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/highlevel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gohighlevel.com/
- group: commercial
  href: https://artifacts.apis.io/highlevel/terms/highlevel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/highlevel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/highlevel/privacy/highlevel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/highlevel-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/highlevel/eligibility/highlevel-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/highlevel-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/highlevel/ai-preferences/highlevel-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/highlevel-ai-preferences.yml
created: '2026-09-22'
description: HighLevel provides an all‑in‑one SaaS platform for marketing agencies, offering CRM, funnel building, email & SMS automation, reputation management, and client communication tools, enabling agencies to deliver comprehensive digital marketing services.
finops:
- has_sources: true
  method: derived
  name: HighLevel Finops
  primary_unit: sub-account
  service_category: ''
  slug: highlevel-finops
  template: false
image: https://assets.cdn.filesafe.space/knES3eSWYIsc5YSZ3YLl/media/69934cb2a9efdefa24ac4918.png
json_schemas:
- name: AccountsListResponseDTO
  property_count: 4
  slug: highlevel-accounts-list-response-dto
- name: AgentCreationRequestDTO
  property_count: 19
  slug: highlevel-agent-creation-request-dto
- name: AllGroupsSuccessfulResponseDTO
  property_count: 1
  slug: highlevel-all-groups-successful-response-dto
- name: AppointmentCreateSchema
  property_count: 17
  slug: highlevel-appointment-create-schema
- name: AppointmentEditSchema
  property_count: 15
  slug: highlevel-appointment-edit-schema
- name: BlogGetResponseWrapperDTO
  property_count: 1
  slug: highlevel-blog-get-response-wrapper-dto
- name: BlogPostCreateResponseWrapperDTO
  property_count: 1
  slug: highlevel-blog-post-create-response-wrapper-dto
- name: BlogPostGetResponseWrapperDTO
  property_count: 1
  slug: highlevel-blog-post-get-response-wrapper-dto
- name: BlogPostUpdateResponseWrapperDTO
  property_count: 1
  slug: highlevel-blog-post-update-response-wrapper-dto
- name: BulkDeleteResponseDto
  property_count: 4
  slug: highlevel-bulk-delete-response-dto
- name: CalendarCreateDTO
  property_count: 55
  slug: highlevel-calendar-create-dto
- name: CalendarResourceByIdResponseDTO
  property_count: 9
  slug: highlevel-calendar-resource-by-id-response-dto
- name: CalendarResourceResponseDTO
  property_count: 8
  slug: highlevel-calendar-resource-response-dto
- name: CalendarUpdateDTO
  property_count: 52
  slug: highlevel-calendar-update-dto
- name: CampaignDTO
  property_count: 22
  slug: highlevel-campaign-dto
- name: ConnectCustomProvidersResponseSchema
  property_count: 13
  slug: highlevel-connect-custom-providers-response-schema
- name: ContactsBusinessUpdate
  property_count: 3
  slug: highlevel-contacts-business-update
- name: CreateActionDTO
  property_count: 3
  slug: highlevel-create-action-dto
- name: CreateActionResponseDTO
  property_count: 4
  slug: highlevel-create-action-response-dto
- name: CreateAgentResponseDTO
  property_count: 20
  slug: highlevel-create-agent-response-dto
- name: createAssociationReqDto
  property_count: 6
  slug: highlevel-create-association-req-dto
- name: CreateBlogPostParams
  property_count: 14
  slug: highlevel-create-blog-post-params
- name: CreateBrandBoardParam
  property_count: 9
  slug: highlevel-create-brand-board-param
- name: CreateBusinessDto
  property_count: 11
  slug: highlevel-create-business-dto
- name: CreateCalendarNotificationDTO
  property_count: 15
  slug: highlevel-create-calendar-notification-dto
- name: CreateCalendarResourceDTO
  property_count: 7
  slug: highlevel-create-calendar-resource-dto
- name: CreateContactDto
  property_count: 23
  slug: highlevel-create-contact-dto
- name: CreateCouponResponseDto
  property_count: 18
  slug: highlevel-create-coupon-response-dto
- name: CreateCustomFieldsDTO
  property_count: 9
  slug: highlevel-create-custom-fields-dto
- name: CreateCustomProvidersResponseSchema
  property_count: 13
  slug: highlevel-create-custom-providers-response-schema
- name: CreateEmployeeDto
  property_count: 19
  slug: highlevel-create-employee-dto
- name: CreateEstimatesDto
  property_count: 25
  slug: highlevel-create-estimates-dto
- name: CreateLeadFormDTO
  property_count: 10
  slug: highlevel-create-lead-form-dto
- name: CreateLocationDto
  property_count: 16
  slug: highlevel-create-location-dto
- name: CreateLocationSuccessfulResponseDto
  property_count: 15
  slug: highlevel-create-location-successful-response-dto
- name: CreatePostDTO
  property_count: 16
  slug: highlevel-create-post-dto
- name: CreatePriceDto
  property_count: 22
  slug: highlevel-create-price-dto
- name: CreateProductDto
  property_count: 18
  slug: highlevel-create-product-dto
- name: CreateProductResponseDto
  property_count: 17
  slug: highlevel-create-product-response-dto
- name: CreateScheduleDTO
  property_count: 6
  slug: highlevel-create-schedule-dto
- name: CreateShippingCarrierDto
  property_count: 6
  slug: highlevel-create-shipping-carrier-dto
- name: CreateShippingRateDto
  property_count: 13
  slug: highlevel-create-shipping-rate-dto
- name: CreateSingleActionDTO
  property_count: 5
  slug: highlevel-create-single-action-dto
- name: CreateStoreSettingDto
  property_count: 5
  slug: highlevel-create-store-setting-dto
- name: DeleteAssociationsResponseDTO
  property_count: 3
  slug: highlevel-delete-associations-response-dto
- name: DeleteBusinessResponseDto
  property_count: 1
  slug: highlevel-delete-business-response-dto
- name: DeleteIntegrationBodyDto
  property_count: 3
  slug: highlevel-delete-integration-body-dto
- name: DeleteIntegrationResponse
  property_count: 1
  slug: highlevel-delete-integration-response
- name: DeleteNoteSuccessfulResponseDto
  property_count: 1
  slug: highlevel-delete-note-successful-response-dto
- name: EstimateResponseDto
  property_count: 34
  slug: highlevel-estimate-response-dto
- name: EstimateTemplateResponseDTO
  property_count: 20
  slug: highlevel-estimate-template-response-dto
- name: GetActionResponseDTO
  property_count: 4
  slug: highlevel-get-action-response-dto
- name: GetAffiliateResponseDto
  property_count: 33
  slug: highlevel-get-affiliate-response-dto
- name: GetAgentResponseDTO
  property_count: 21
  slug: highlevel-get-agent-response-dto
- name: GetAllSchedulesResponseDTO
  property_count: 1
  slug: highlevel-get-all-schedules-response-dto
- name: GetAvailableShippingRates
  property_count: 11
  slug: highlevel-get-available-shipping-rates
- name: GetBrandBoardSuccessDTO
  property_count: 14
  slug: highlevel-get-brand-board-success-dto
- name: GetBrandBoardsByLocationSuccessDTO
  property_count: 2
  slug: highlevel-get-brand-boards-by-location-success-dto
- name: GetBusinessByIdResponseDto
  property_count: 1
  slug: highlevel-get-business-by-id-response-dto
- name: GetBusinessByLocationResponseDto
  property_count: 1
  slug: highlevel-get-business-by-location-response-dto
- name: GetByLocationIdResponseDTO
  property_count: 4
  slug: highlevel-get-by-location-id-response-dto
- name: GetConversationByIdResponse
  property_count: 9
  slug: highlevel-get-conversation-by-id-response
- name: GetCreateUpdateNoteSuccessfulResponseDto
  property_count: 1
  slug: highlevel-get-create-update-note-successful-response-dto
- name: GetEmailMessageResponseDto
  property_count: 21
  slug: highlevel-get-email-message-response-dto
- name: GetEventsSuccessfulResponseDto
  property_count: 1
  slug: highlevel-get-events-successful-response-dto
- name: GetInstallerDetailsResponseDTO
  property_count: 1
  slug: highlevel-get-installer-details-response-dto
- name: GetInvoiceResponseDto
  property_count: 25
  slug: highlevel-get-invoice-response-dto
- name: GetMessageResponseDto
  property_count: 17
  slug: highlevel-get-message-response-dto
- name: GetNotesListSuccessfulResponseDto
  property_count: 2
  slug: highlevel-get-notes-list-successful-response-dto
- name: GetOrderResponseSchema
  property_count: 24
  slug: highlevel-get-order-response-schema
- name: GetPostSuccessfulResponseDto
  property_count: 8
  slug: highlevel-get-post-successful-response-dto
- name: GetProductResponseDto
  property_count: 17
  slug: highlevel-get-product-response-dto
- name: GetRebillingConfigResponseDTO
  property_count: 1
  slug: highlevel-get-rebilling-config-response-dto
- name: GetSubscriptionResponseSchema
  property_count: 28
  slug: highlevel-get-subscription-response-schema
- name: GetTxnResponseSchema
  property_count: 30
  slug: highlevel-get-txn-response-schema
- name: GroupCreateDTO
  property_count: 5
  slug: highlevel-group-create-dto
- name: GroupStatusUpdateParams
  property_count: 1
  slug: highlevel-group-status-update-params
- name: GroupSuccessfulResponseDTO
  property_count: 1
  slug: highlevel-group-successful-response-dto
- name: GroupUpdateDTO
  property_count: 3
  slug: highlevel-group-update-dto
- name: ListAffiliatesResponseDto
  property_count: 2
  slug: highlevel-list-affiliates-response-dto
- name: LocationAndAccountDeleteResponseDTO
  property_count: 4
  slug: highlevel-location-and-account-delete-response-dto
- name: NotesDTO
  property_count: 2
  slug: highlevel-notes-dto
- name: PatchAgentDTO
  property_count: 18
  slug: highlevel-patch-agent-dto
- name: PatchAgentResponseDTO
  property_count: 20
  slug: highlevel-patch-agent-response-dto
- name: PostCreateRequest
  property_count: 16
  slug: highlevel-post-create-request
- name: ProcessMessageBodyDto
  property_count: 17
  slug: highlevel-process-message-body-dto
- name: RecurringTaskCreateDTO
  property_count: 6
  slug: highlevel-recurring-task-create-dto
- name: RecurringTaskUpdateDTO
  property_count: 6
  slug: highlevel-recurring-task-update-dto
- name: ResourceDeleteResponseDTO
  property_count: 1
  slug: highlevel-resource-delete-response-dto
- name: ScheduleResponseDTO
  property_count: 1
  slug: highlevel-schedule-response-dto
- name: SearchPostDTO
  property_count: 8
  slug: highlevel-search-post-dto
- name: SendMessageBodyDto
  property_count: 25
  slug: highlevel-send-message-body-dto
- name: SetAccountsDTO
  property_count: 6
  slug: highlevel-set-accounts-dto
- name: Text2PayDto
  property_count: 27
  slug: highlevel-text2-pay-dto
- name: UpdateActionResponseDTO
  property_count: 4
  slug: highlevel-update-action-response-dto
- name: UpdateAssociationReqDto
  property_count: 2
  slug: highlevel-update-association-req-dto
- name: UpdateBlogPostParams
  property_count: 14
  slug: highlevel-update-blog-post-params
- name: UpdateBrandBoardBody
  property_count: 6
  slug: highlevel-update-brand-board-body
- name: UpdateBusinessDto
  property_count: 10
  slug: highlevel-update-business-dto
- name: UpdateBusinessResponseDto
  property_count: 2
  slug: highlevel-update-business-response-dto
- name: UpdateCalendarNotificationsDTO
  property_count: 16
  slug: highlevel-update-calendar-notifications-dto
- name: UpdateCalendarResourceDTO
  property_count: 8
  slug: highlevel-update-calendar-resource-dto
- name: UpdateContactDto
  property_count: 20
  slug: highlevel-update-contact-dto
- name: UpdateEstimateDto
  property_count: 26
  slug: highlevel-update-estimate-dto
- name: UpdateLocationDto
  property_count: 16
  slug: highlevel-update-location-dto
- name: UpdatePriceDto
  property_count: 22
  slug: highlevel-update-price-dto
- name: UpdateProductDto
  property_count: 19
  slug: highlevel-update-product-dto
- name: UpdateScheduleDTO
  property_count: 3
  slug: highlevel-update-schedule-dto
- name: UpdateShippingCarrierDto
  property_count: 6
  slug: highlevel-update-shipping-carrier-dto
- name: UpdateShippingRateDto
  property_count: 13
  slug: highlevel-update-shipping-rate-dto
- name: UpdateSingleActionDTO
  property_count: 5
  slug: highlevel-update-single-action-dto
- name: UpdateTagsDTO
  property_count: 4
  slug: highlevel-update-tags-dto
- name: UpdateTagsResponseDTO
  property_count: 3
  slug: highlevel-update-tags-response-dto
- name: UpsertAdDTO
  property_count: 16
  slug: highlevel-upsert-ad-dto
- name: UpsertAdsetDTO
  property_count: 13
  slug: highlevel-upsert-adset-dto
- name: UpsertContactDto
  property_count: 24
  slug: highlevel-upsert-contact-dto
- name: UpsertConversionDTO
  property_count: 9
  slug: highlevel-upsert-conversion-dto
- name: UpsertSegmentDTO
  property_count: 12
  slug: highlevel-upsert-segment-dto
- name: UserSubscriptionChangeDto
  property_count: 6
  slug: highlevel-user-subscription-change-dto
- name: ValidateGroupSlugPostBody
  property_count: 2
  slug: highlevel-validate-group-slug-post-body
jsonld:
- class_count: 107
  name: Highlevel Context
  property_count: 290
  slug: highlevel-context
layout: provider
modified: '2026-10-06'
name: HighLevel
nav: Providers
network: true
overview: 'HighLevel publishes 40 API contracts, indexed on the [APIs.io](https://apis.io/) network as 117 APIs, including Account API, Actions API, Affiliates API, and 114 more. Tagged areas include Company, Software-as-a-Service, Marketing, CRM, and Automation.


  The HighLevel catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  HighLevel''s developer surface includes engineering blog, CLI, changelog, support, pricing, getting-started guide, documentation, and 26 more developer resources.'
plans:
- name: HighLevel Plans Pricing
  plan_count: 20
  slug: highlevel-plans-pricing
- name: HighLevel Price Estimates
  plan_count: 0
  slug: highlevel-price-estimates
random_paper: 32
rate_limits:
- limit_count: 2
  name: HighLevel Rate Limits
  slug: highlevel-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: HighLevel API Rules
  rule_count: 16
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 1
  slug: highlevel-rules
score:
  band: exemplar
  composite: 67.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 60.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.87
  coverage:
    artifact_dirs: 40
    catalog_earned: 88.8
    catalog_earned_first_party: 20.0
    catalog_gap: 26.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 74.2
    developer_ergonomics: 57.6
    discoverability: 78.6
    operational_transparency: 45.2
  previous_composite: 67.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.9
      total: 117
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 72.2
screenshot: https://apis.io/screenshots/highlevel/highlevel-2026-10-11T105254.png
security:
- kind: authentication
  name: HighLevel Authentication
  slug: highlevel-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: HighLevel Domain Security
  slug: highlevel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: highlevel-enable-saas-for-location
  slug: highlevel-enable-saas-for-location
  url: https://artifacts.apis.io/highlevel/skills/highlevel-enable-saas-for-location.md
slug: highlevel
tags:
- Company
- Software-as-a-Service
- Marketing
- CRM
- Automation
- Marketing Automation
website: https://gohighlevel.com/
---
