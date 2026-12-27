---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - finops
  - authentication
  - scopes
  - rate-limits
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 196
  human_in_the_loop: 0
  name: Cvent Hospitality Cloud Agentic Access
  operation_count: 469
  slug: cvent-hospitality-cloud-agentic-access
  summary_line: 469 operations · 196 acting
api_count: 17
apis:
- description: Cvent's legacy SOAP 1.1 / WSDL 1.1 / WS-I Basic Profile 1.1 Web Services API, still served and still documented. 51 operations and 390 complex types under targetNamespace http://api.cvent.com/2006-11,
  name: Cvent SOAP Web Services API (V200611)
  slug: soap-v200611
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: 'An appointment is a meeting scheduled between two or more parties. These APIs allow you to get information about your Cvent Appointments: appointment attendees, their interests, and availabilities. * '
  name: Cvent Hospitality Cloud Appointments API
  phrasing_intents:
  - id: listAppointmentAttendees
    intent: List attendees of appointment events
    question: Who has signed up for my appointment events?
  - id: getAppointmentAttendeeById
    intent: Get one appointment attendee
    question: How do I look up a single appointment attendee by ID?
  - id: listAvailability
    intent: List appointment availability times
    question: When are people available for appointments?
  - id: getAvailabilityById
    intent: Get one appointment availability time
    question: How do I look up a single appointment availability time by ID?
  - id: listAppointmentEvents
    intent: List appointment events
    question: What appointment events are set up?
  - id: getAppointmentEventById
    intent: Get one appointment event
    question: How do I look up a single appointment event by ID?
  - id: listAvailableTimes
    intent: List times and locations available for appointments
    question: Which times and locations are still open for appointments in an event?
  - id: listAppointmentTypes
    intent: List appointment types for an event
    question: What appointment types are available in an appointment event?
  phrasing_ops: 16
  slug: cvent-hospitality-cloud-appointments-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: The Attendee Activities API gives valuable insight into your customer's experience at your Cvent event. Now, you can get a fuller picture of your customer's journey, including onsite activities, offsi
  name: Cvent Hospitality Cloud Attendee Activities API
  phrasing_intents:
  - id: listAttendeeActivities
    intent: List attendee activities
    question: What activities have attendees logged at my event?
  - id: createAttendeeActivity
    intent: Add an external attendee activity
    question: How do I record an activity a guest did outside the event app?
  - id: listExternalAttendeeActivitiesMetadata
    intent: List external activity metadata
    question: What external activity types have been defined for attendees?
  - id: createExternalAttendeeActivityMetadata
    intent: Add external activity metadata
    question: How do I define a new type of external attendee activity?
  - id: deleteExternalAttendeeActivityMetadata
    intent: Delete external activity metadata
    question: How do I remove an external activity type?
  - id: updateExternalAttendeeActivityMetadata
    intent: Update external activity metadata
    question: Can I rename an existing external activity type?
  phrasing_ops: 6
  slug: cvent-hospitality-cloud-attendee-activities-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: 'The Attendee Insights feature provides valuable information about your event attendees. It assists planners, marketers, and exhibitors in targeting customers effectively, thereby enhancing engagement '
  name: Cvent Hospitality Cloud Attendee Insights API
  phrasing_intents:
  - id: listAttendeeInsights
    intent: List engagement scores across events
    question: What engagement scores have been recorded across my events?
  - id: getAttendeeInsightsById
    intent: Get an engagement score
    question: What are the details of one engagement score?
  - id: getScores
    intent: List attendees' scores for an engagement score
    question: Which attendees scored highest on an engagement score?
  - id: getStats
    intent: Summarize scores for an engagement score
    question: What is the average and distribution of scores for an engagement score?
  phrasing_ops: 4
  slug: cvent-hospitality-cloud-attendee-insights-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: These APIs retrieve and manage attendee messages—communications exchanged between attendees within channels. Channels are virtual spaces created for one-on-one or group conversations, allowing attende
  name: Cvent Hospitality Cloud Attendee Messages API
  phrasing_intents:
  - id: getAttendeeMessagesMembers
    intent: List members of attendee chat channels
    question: Who is in a chat channel between attendees at an event?
  phrasing_ops: 1
  slug: cvent-hospitality-cloud-attendee-messages-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: The Attendee entity primarily refers to the person throughout the lifecycle of an event including registration, enrollment into sessions, and participation. Once contacts are added to events, an Atten
  name: Cvent Hospitality Cloud Attendees API
  phrasing_intents:
  - id: listDurations
    intent: List session attendance durations
    question: How long did attendees stay in a session, appointment or video?
  - id: createAttendee
    intent: Add contacts as attendees
    question: How do I invite contacts to an event as attendees?
  - id: listAttendees
    intent: List event attendees
    question: Who is registered for my event?
  - id: listAttendeesPostFilter
    intent: List attendees with a body filter
    question: Can I send a long attendee filter in the request body?
  - id: getAttendeeById
    intent: Get an attendee
    question: What are the details of one attendee?
  - id: updateAttendee
    intent: Update an attendee's status
    question: How do I mark an attendee as accepted or declined?
  - id: updateAttendeeSubscriptionStatus
    intent: Unsubscribe an attendee from emails
    question: How do I stop an attendee from getting event emails?
  - id: updateInternalInfoAnswers
    intent: Update an attendee's internal questions
    question: How do I record an attendee's answers to internal questions?
  phrasing_ops: 12
  slug: cvent-hospitality-cloud-attendees-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: Audience Segments allow planners to segment their attendees into groups and better manage the attendee experience based on their defined segments. Audience Segments APIs will enable you to get, create
  name: Cvent Hospitality Cloud Audience Segments API
  phrasing_intents:
  - id: listAttendeeAudienceSegments
    intent: List an attendee's audience segments
    question: Which audience segments is a particular attendee currently in?
  - id: disassociateAttendeeFromAudienceSegments
    intent: Remove an attendee from all segments
    question: How do I take an attendee out of every audience segment at once?
  - id: listAssociatedAudienceSegments
    intent: List an attendee's segments with a body filter
    question: Can I send a long audience segment filter for one attendee in the request body?
  - id: createAudienceSegment
    intent: Create an audience segment
    question: How do I create a new audience segment for an event?
  - id: listAudienceSegments
    intent: List audience segments
    question: What audience segments exist in my account?
  - id: listAudienceSegmentsPostFilter
    intent: List audience segments with a body filter
    question: Can I send a long audience segment filter in the request body?
  - id: getAudienceSegmentById
    intent: Get an audience segment
    question: What are the details of one audience segment?
  - id: updateAudienceSegment
    intent: Update an audience segment
    question: How do I rename an existing audience segment?
  phrasing_ops: 12
  slug: cvent-hospitality-cloud-audience-segments-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: Endpoints for obtaining, refreshing, and validating OAuth2 access tokens.
  name: Cvent Hospitality Cloud Authentication API
  phrasing_intents:
  - id: oauth2Authorize
    intent: Start the OAuth2 authorization code flow
    question: How do I get an authorization code for OAuth2 login?
  - id: oauth2Token
    intent: Exchange an authorization code for tokens
    question: How do I turn an authorization code into an access token?
  - id: validateToken
    intent: Check that an access token is valid
    question: Is my current access token still valid?
  phrasing_ops: 3
  slug: cvent-hospitality-cloud-authentication-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: Badge print jobs can be scheduled to a printer pool, so a printer in the printer pool can consume the job and print the badge.
  name: Cvent Hospitality Cloud Badge Print Job API
  phrasing_intents:
  - id: createBadgePrintJob
    intent: Create a badge print job
    question: How do I send attendees' badges to the printer?
  - id: getEventBadgePrintJobs
    intent: List badge print jobs for an event
    question: Which badge print jobs have been created for my event?
  - id: getBadgePrintJob
    intent: Get a badge print job
    question: Has a particular badge print job been processed?
  phrasing_ops: 3
  slug: cvent-hospitality-cloud-badge-print-job-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: Badge printer pools are set up from Cvent UI. You can use this API to retrieve badge printer pools.
  name: Cvent Hospitality Cloud Badge Printer Pools API
  phrasing_intents:
  - id: getBadgePrinterPools
    intent: List badge printer pools
    question: Which badge printer pools are set up for my event?
  - id: getBadgePrinterPool
    intent: Get a badge printer pool
    question: How do I look up one badge printer pool by ID?
  phrasing_ops: 2
  slug: cvent-hospitality-cloud-badge-printer-pools-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: Budget is an event feature used to organize spending and track [allocations](https://support.cvent.com/s/communityarticle/Setting-Up-Budget-Allocations). Use this API to view budget items, cards and c
  name: Cvent Hospitality Cloud Budget API
  phrasing_intents:
  - id: getAccountBudgetItems
    intent: List budget items across all events
    question: How do I see every budget item across all events in my account?
  - id: getAccountVendors
    intent: List account-level budget vendors
    question: Which vendors are configured at the account level for budgeting?
  - id: getCards
    intent: List payment cards on the account
    question: What payment cards are on file for my account?
  - id: getCardTransactions
    intent: List card transactions on the account
    question: How do I see every card transaction my account has made?
  - id: createCardTransaction
    intent: Record a card transaction
    question: How do I record a card charge on my account?
  - id: deleteCardTransaction
    intent: Delete a card transaction
    question: How do I remove a card transaction from my account?
  - id: updateCardTransaction
    intent: Update a card transaction
    question: How do I correct a card transaction I already recorded?
  - id: getCurrencyConversionRate
    intent: List currency conversion rates
    question: What conversion rates are set for a given currency?
  phrasing_ops: 24
  slug: cvent-hospitality-cloud-budget-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: 'The Bulk API provides a simple interface to upload large amounts of data into Cvent. The API processes the uploaded data asynchronously making API calls on behalf of the caller. Consumers of the bulk '
  name: Cvent Hospitality Cloud Bulk API
  phrasing_intents:
  - id: createBulkJob
    intent: Create a bulk job to call a public API
    question: How do I bulk import data into a public API from Cvent?
  - id: getBulkJobById
    intent: Get a bulk job's status
    question: Has my bulk job finished processing?
  - id: cancelBulkJob
    intent: Cancel a bulk job
    question: How do I stop a bulk job that is still running?
  - id: uploadBulkJobData
    intent: Upload data to a bulk job
    question: How do I add records to a bulk job before running it?
  - id: listBulkJobResult
    intent: List the results of a bulk job
    question: Which records failed in my bulk job?
  - id: runBulkJob
    intent: Run a bulk job
    question: How do I start processing the data I uploaded to a bulk job?
  phrasing_ops: 6
  slug: cvent-hospitality-cloud-bulk-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: Planners use eMarketing campaigns to contact an audience, such as newsletters, press releases, or product updates. Campaign emails are used as newsletters, promotions, advertisements, or marketing mes
  name: Cvent Hospitality Cloud Campaigns API
  phrasing_intents:
  - id: getCampaigns
    intent: List eMarketing campaigns
    question: What eMarketing campaigns have I set up?
  - id: getEmailTemplates
    intent: List email templates in a campaign
    question: Which email templates are used in a campaign?
  - id: sendEMarketingEmails
    intent: Send an email to campaign recipients
    question: How do I email a list of people from an eMarketing campaign?
  - id: getEmarketingEmailStatus
    intent: Check the status of sent eMarketing emails
    question: Did the eMarketing emails I sent go out?
  phrasing_ops: 4
  slug: cvent-hospitality-cloud-campaigns-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: '**Card Tokenization**: Tokenization is the process Cvent uses to collect sensitive card details and personally identifiable information (PII), directly from your customers in a secure manner. This gua'
  name: Cvent Hospitality Cloud Card Tokens API
  phrasing_intents:
  - id: createCardTokens
    intent: Create a short-lived credit card token
    question: How do I tokenize a credit card so I can use it in API calls?
  phrasing_ops: 1
  slug: cvent-hospitality-cloud-card-tokens-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: These API's provide compliance support for regulated industries. **Communication Compliance** lets you view communication activities across your account for archival or analysis. Various written forms
  name: Cvent Hospitality Cloud Compliance API
  phrasing_intents:
  - id: getConfiguration
    intent: Get the communication compliance config
    question: Which message types are enabled for communication compliance logging?
  - id: updateConfiguration
    intent: Update the communication compliance config
    question: How do I turn on communication compliance logging for certain message types?
  - id: getCommunicationLogMessages
    intent: List communication log messages
    question: What messages have been recorded in my communication log?
  - id: filterCommunicationLogMessages
    intent: Filter communication log messages
    question: Can I filter compliance log messages with a request body filter?
  phrasing_ops: 4
  slug: cvent-hospitality-cloud-compliance-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: 'A contact is a record in your account’s address book that represents an individual. The data stored within these records includes personal information, group memberships, and historical data on event '
  name: Cvent Hospitality Cloud Contacts API
  phrasing_intents:
  - id: createContactGroup
    intent: Create a contact group
    question: How do I create a contact group for a blacklist or distribution list?
  - id: listContactGroups
    intent: List contact groups
    question: What contact groups exist in my hospitality account?
  - id: getContactGroupById
    intent: Get a contact group
    question: What type and note does a contact group have?
  - id: updateContactGroup
    intent: Update a contact group
    question: How do I rename an existing contact group?
  - id: deleteContactGroup
    intent: Delete a contact group
    question: How do I delete a contact group?
  - id: getContactIdsByContactGroup
    intent: List contacts in a contact group
    question: Which contacts are in a given contact group?
  - id: addContactToContactGroup
    intent: Add a contact to a contact group
    question: How do I add a contact to a contact group?
  - id: removeContactFromContactGroup
    intent: Remove a contact from a contact group
    question: How do I take a contact out of a contact group?
  phrasing_ops: 28
  slug: cvent-hospitality-cloud-contacts-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: Custom Fields are created by event planners to track important information about specific objects like events, contacts, or sessions. Use these APIs to view, create, and update custom fields in your a
  name: Cvent Hospitality Cloud Custom Fields API
  phrasing_intents:
  - id: listCustomFields
    intent: List custom fields
    question: Which custom fields exist in my account?
  - id: createCustomField
    intent: Create a custom field
    question: How do I add a new custom field to my account?
  - id: updateCustomField
    intent: Update a custom field
    question: How do I rename or change the type of an existing custom field?
  - id: getCustomField
    intent: Get a custom field
    question: What type and choices does a custom field have?
  - id: updateCustomFieldAdvancedLogic
    intent: Set advanced logic on a custom field
    question: How do I make a custom field's choices depend on another field?
  - id: createCustomFieldTranslation
    intent: Add a translation to a custom field
    question: How do I add a new language to an existing custom field?
  - id: updateCustomFieldTranslation
    intent: Update a custom field's translation
    question: How do I translate a custom field name into another language?
  phrasing_ops: 7
  slug: cvent-hospitality-cloud-custom-fields-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: Discounts provide a way to reduce the cost of event registration items. Use these APIs to manage event discounts, including creating, updating, and linking discounts to agenda items.
  name: Cvent Hospitality Cloud Discounts API
  phrasing_intents:
  - id: listEventDiscounts
    intent: List discounts used in an event
    question: Which event-specific and account-level discount codes were used in an event?
  - id: createEventDiscount
    intent: Create a discount for an event
    question: How do I create a new discount code for an event?
  - id: listDiscountedAgendaItems
    intent: List agenda items with discounts
    question: Which sessions or admission items in an event are discounted?
  - id: updateEventDiscount
    intent: Update an event discount
    question: How do I change the details of an existing event discount?
  - id: linkAgendaItemToDiscount
    intent: Link an agenda item to a discount
    question: How do I apply an existing event discount to a session?
  - id: unlinkAgendaItemFromDiscount
    intent: Remove a discount from an agenda item
    question: How do I stop a session from being discounted?
  phrasing_ops: 6
  slug: cvent-hospitality-cloud-discounts-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: Event planners use emails to invite registrants, market their events and request feedback from attendees. Use these APIs to get historical data about your emails and see relevant details like the type
  name: Cvent Hospitality Cloud Emails API
  phrasing_intents:
  - id: getBounceDetails
    intent: List email bounces
    question: Which of my emails bounced in the last month?
  - id: getEmailsHistory
    intent: List sent email history
    question: What emails have I sent in the last six months?
  - id: getEmailStatus
    intent: Check the status of an email request
    question: Did the email I sent with a given request ID actually go out?
  phrasing_ops: 3
  slug: cvent-hospitality-cloud-emails-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: Event Credits reward attendees for participating in your events. Planners can award credits for the entire event, specific sessions, or both. You can also award credits after attendees complete survey
  name: Cvent Hospitality Cloud Event Credits API
  phrasing_intents:
  - id: getAttendeeCredits
    intent: List attendee event credits
    question: Which attendees have earned event credits across my account?
  phrasing_ops: 1
  slug: cvent-hospitality-cloud-event-credits-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: EventFeatures related APIs
  name: Cvent Hospitality Cloud Event Features API
  phrasing_intents:
  - id: getEventFeatures
    intent: List an event's available features
    question: Which features are available on an event?
  - id: updateEventFeatures
    intent: Enable or disable an event feature
    question: How do I turn on a feature for an event?
  - id: launchEventFeatures
    intent: Launch an event feature to attendees
    question: How do I make an event feature live for attendees?
  - id: listEventWeblinks
    intent: List an event's weblinks
    question: What weblinks exist for an event?
  phrasing_ops: 4
  slug: cvent-hospitality-cloud-event-features-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: Event roles are event specific permission sets for your organization's users. Use these APIs to retrieve, create, update, and delete event role assignments to your organization's users.
  name: Cvent Hospitality Cloud Event Role API
  phrasing_intents:
  - id: listEventRoleAssignment
    intent: List event role assignments
    question: Who has been assigned to which roles on an event?
  phrasing_ops: 1
  slug: cvent-hospitality-cloud-event-role-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: Event travel lets planners capture air & hotel requests from attendees and track air actuals, hotel reservations and alternate travel answers at your event. Use these endpoints to retrieve your air, h
  name: Cvent Hospitality Cloud Event Travel API
  phrasing_intents:
  - id: getAirActualDetail
    intent: Get actual air travel details for attendees
    question: What flights did attendees actually book for an event?
  - id: getAirRequests
    intent: Get attendee air travel requests
    question: Which attendees requested flights for an event?
  - id: getAlternateTravelAnswers
    intent: Get alternate travel answers from attendees
    question: What alternate travel plans did attendees submit instead of air or hotel?
  - id: getHotelRequests
    intent: Get attendee hotel requests
    question: Which attendees requested hotel rooms for an event?
  - id: getHousingReservationRequests
    intent: Get attendee housing reservation requests
    question: What housing reservations have attendees requested for an event?
  phrasing_ops: 5
  slug: cvent-hospitality-cloud-event-travel-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: 'Events are used to collect registrations and allow attendees to select their schedule. Use these APIs to get information about your events and use the event ID to get further details about the event, '
  name: Cvent Hospitality Cloud Events API
  phrasing_intents:
  - id: listAdmissionItems
    intent: List admission items
    question: What admission items are set up for an event?
  - id: listAdmissionItemsPostFilters
    intent: List admission items with a body filter
    question: Can I send a long filter for admission items in the request body?
  - id: getEventQuestions
    intent: List an event's questions
    question: What questions are set up for my event?
  - id: getChoicesForQuestion
    intent: List choices for an event question
    question: What answer choices are available for an event question?
  - id: getEvents
    intent: List events
    question: Which events are scheduled in Cvent Hospitality Cloud?
  - id: createEventAsync
    intent: Create an event asynchronously
    question: How do I create an event that takes a while to set up?
  - id: getEventAsyncStatus
    intent: Check an async event creation
    question: Has my async event creation finished?
  - id: getEventCopyStatus
    intent: Check an async event copy
    question: Is my async event copy done?
  phrasing_ops: 52
  slug: cvent-hospitality-cloud-events-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: An Events+ Hub persists basic information needed to assign an owner and optionally customize the public presentation.
  name: Cvent Hospitality Cloud Events+ Hub API
  phrasing_intents:
  - id: listHubs
    intent: List Events+ hubs
    question: Which Events+ hubs are set up on my account?
  - id: getHubMembers
    intent: List members of an Events+ hub
    question: Who are the members of a particular Events+ hub?
  phrasing_ops: 2
  slug: cvent-hospitality-cloud-events-hub-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: '* **Exhibitor -** An exhibitor is an organization that is sponsoring or exhibiting at your event. This API allows you to get information about your exhibitors. * **Registration Pack -** Registration P'
  name: Cvent Hospitality Cloud Exhibitor API
  phrasing_intents:
  - id: getExhibitorCategories
    intent: List exhibitor categories for an event
    question: What exhibitor categories are set up for my event?
  - id: createExhibitorCategory
    intent: Create an exhibitor category
    question: How do I add a new exhibitor category to an event?
  - id: updateExhibitorCategory
    intent: Update an exhibitor category
    question: Can I change the name or order of an existing exhibitor category?
  - id: deleteExhibitorCategory
    intent: Delete an exhibitor category
    question: Can I remove an exhibitor category from an event?
  - id: updateExhibitorCategoryBanner
    intent: Assign a banner image to an exhibitor category
    question: How do I upload a banner image to an exhibitor category?
  - id: deleteExhibitorCategoryImage
    intent: Remove a banner image from an exhibitor category
    question: Can I remove the banner image from an exhibitor category?
  - id: listExhibitors
    intent: List exhibitors in an exhibitor category
    question: Which exhibitors are assigned to a particular exhibitor category?
  - id: addExhibitorToExhibitorCategory
    intent: Assign an exhibitor to an exhibitor category
    question: How do I put an exhibitor into a category?
  phrasing_ops: 30
  slug: cvent-hospitality-cloud-exhibitor-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: Exhibitor Content operations for an exhibitor. This API allows you to upload & get exhibitor content data such as files, weblinks.
  name: Cvent Hospitality Cloud Exhibitor Content API
  phrasing_intents:
  - id: listExhibitorFiles
    intent: List an exhibitor's files
    question: What files has an exhibitor uploaded to my event?
  - id: getExhibitorFile
    intent: Get one exhibitor file
    question: How do I download a single file an exhibitor uploaded?
  - id: updateExhibitorFile
    intent: Associate a file with an exhibitor
    question: How do I attach a file I uploaded to an exhibitor?
  - id: disassociateExhibitorFile
    intent: Remove a file from an exhibitor
    question: How do I take a file off an exhibitor's page?
  - id: listExhibitorWeblinks
    intent: List an exhibitor's weblinks
    question: What web links has an exhibitor added to my event?
  - id: createExhibitorWeblink
    intent: Add a weblink to an exhibitor
    question: How do I add a company website link to an exhibitor's page?
  - id: getExhibitorWeblink
    intent: Get one exhibitor weblink
    question: How do I open a single weblink an exhibitor added?
  - id: updateExhibitorWeblink
    intent: Update an exhibitor weblink
    question: How do I change the URL of an exhibitor weblink?
  phrasing_ops: 9
  slug: cvent-hospitality-cloud-exhibitor-content-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: '* **Exhibitor Admin -** Exhibitor Admins are administrators that have access to the exhibitor portal. In the portal, they are able to complete pre-event tasks, manage their team, purchase LeadCapture '
  name: Cvent Hospitality Cloud Exhibitor Team API
  phrasing_intents:
  - id: listExhibitorAdmins
    intent: List an exhibitor's admin users
    question: Who are the admin users set up for my event exhibitor?
  - id: postExhibitorAdmin
    intent: Add an admin user to an exhibitor
    question: How do I add a new admin contact for my event exhibitor?
  - id: getExhibitorAdmin
    intent: Get one exhibitor admin
    question: What name and email does a particular exhibitor admin have?
  - id: updateExhibitorAdmin
    intent: Update an exhibitor admin
    question: Can I change an admin user's name or email on an exhibitor?
  - id: listBoothStaff
    intent: List an exhibitor's booth staff
    question: Which attendees are assigned as booth staff for my exhibitor?
  - id: associateBoothStaff
    intent: Add an attendee as booth staff
    question: How do I assign a registered attendee to work the booth for my exhibitor?
  - id: getBoothStaff
    intent: Get one booth staff member
    question: Which attendee is a particular booth staff member assigned to?
  - id: deleteBoothStaff
    intent: Remove a booth staff member
    question: How do I take an attendee off the booth staff for my exhibitor?
  phrasing_ops: 8
  slug: cvent-hospitality-cloud-exhibitor-team-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: 'Allows you to upload files and get file location using the file ID. File ID can be used with other APIs to associate the file to an entity. For example: * <a href="#operation/addSessionDoc">Add Docume'
  name: Cvent Hospitality Cloud File API
  phrasing_intents:
  - id: uploadFile
    intent: Upload a file to the platform
    question: How do I upload a logo or document so I can attach it to an event?
  - id: getFile
    intent: Get a file's upload location
    question: Where do I upload a file once I have its file ID?
  phrasing_ops: 2
  slug: cvent-hospitality-cloud-file-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: These APIs allow you to create hooks. When triggered, a hook sends a request to your service to get updated data related to the related Cvent object. For more information on using hooks, see the [gett
  name: Cvent Hospitality Cloud Hooks API
  phrasing_intents:
  - id: ListContactHooks
    intent: List contact hooks
    question: Which contact hooks are configured in my account?
  - id: createContactHook
    intent: Create a contact hook
    question: How do I get Cvent to send contact data to my system?
  - id: updateContactHook
    intent: Update a contact hook
    question: Can I change the callback URL of an existing contact hook?
  - id: deleteContactHook
    intent: Delete a contact hook
    question: How do I stop Cvent from sending contact data to my callback?
  phrasing_ops: 4
  slug: cvent-hospitality-cloud-hooks-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: 'RegLink APIs allow you to exchange data with Cvent Passkey events and hotel reservation-booking engines. Generally, there are four primary categories of functionality that RegLink APIs support: * **Sy'
  name: Cvent Hospitality Cloud Housing API
  phrasing_intents:
  - id: createConnection
    intent: Connect to a housing event with an access code
    question: How do I authorize my integration to call housing events for a Passkey event?
  - id: getHousingEventsSummaries
    intent: List housing events I have access to
    question: Which housing events does my integration have access to?
  - id: getHousingEventInfo
    intent: Get details of a housing event
    question: What dates and attendee types does a housing event have?
  - id: getHousingEventHotels
    intent: List hotels in a housing event
    question: Which hotels are in a housing event's room block?
  - id: getHousingEventHotel
    intent: Get one hotel's details in a housing event
    question: What address and details does a single hotel in a housing event have?
  - id: getHousingEventHotelAvailability
    intent: Check available nights at a housing event hotel
    question: Which nights are still available at a hotel in a housing event?
  - id: getHousingEventRoomTypes
    intent: List room types at a housing event hotel
    question: What room types are available at a hotel in a housing event?
  - id: getRoomTypeDetails
    intent: Get details of a room type at a housing event hotel
    question: What description and images does a room type at a housing event hotel have?
  phrasing_ops: 21
  slug: cvent-hospitality-cloud-housing-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: APIs for managing hotel-related operations.
  name: Cvent Hospitality Cloud Housing Hotels API
  phrasing_intents:
  - id: updateHotelRoomRates
    intent: Update a hotel room's nightly rate
    question: How do I change the nightly rate for a room at a housing hotel?
  phrasing_ops: 1
  slug: cvent-hospitality-cloud-housing-hotels-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: '* **Leads -** Leads include leads gathered by LeadCapture, Appointments, and Inbound Leads. Use this API to get information for the lead and how it was captured. * **Lead Qualification Question -** Cu'
  name: Cvent Hospitality Cloud Leads API
  phrasing_intents:
  - id: getEliteratureRequests
    intent: List e-literature requests
    question: Which e-literature requests have exhibitors asked for?
  - id: getLeadQualificationAnswers
    intent: Get answers to a lead's qualification questions
    question: What did a specific lead answer to the qualification questions?
  - id: getLeads
    intent: List leads
    question: Who are the leads that exhibitors collected?
  - id: getLeadsPostFiltersData
    intent: List leads with a POST filter
    question: Can I send a complex lead filter in a POST body?
  phrasing_ops: 4
  slug: cvent-hospitality-cloud-leads-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: When planning an event, meeting request forms are customizable online questionnaires to capture information about the event and facilitate the approval of events. When a meeting request form is submit
  name: Cvent Hospitality Cloud Meeting Request API
  phrasing_intents:
  - id: getMeetingRequestByEventId
    intent: Get the meeting request for an event
    question: Which meeting request is attached to a given event?
  - id: listMRF
    intent: List meeting request forms
    question: What meeting request forms are available?
  - id: getMRFById
    intent: Get a meeting request form
    question: How do I fetch one meeting request form by ID?
  - id: createMeetingRequest
    intent: Create meeting requests for a form
    question: How do I submit meeting requests to a form?
  - id: updateMeetingRequest
    intent: Update meeting requests for a form
    question: How do I add information to existing meeting requests?
  - id: listMeetingRequest
    intent: List meeting requests for a form
    question: Which meeting requests have been submitted for a form?
  - id: getMeetingRequestById
    intent: Get a meeting request
    question: Can I look up one meeting request by its ID?
  - id: listMeetingRequestDocuments
    intent: List documents attached to a meeting request
    question: Which documents were attached to a meeting request?
  phrasing_ops: 8
  slug: cvent-hospitality-cloud-meeting-request-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: Orders represent a collection of order items purchased by an attendee. Use these APIs to get information about orders and order items.
  name: Cvent Hospitality Cloud Orders API
  phrasing_intents:
  - id: getAccountOrders
    intent: List orders in the account
    question: What orders have been placed in my account?
  - id: getAccountOrderById
    intent: Get an order
    question: How do I look up one order by its ID?
  - id: getAccountOrderItemsByOrderId
    intent: List items in an order
    question: Which items are in a particular order?
  - id: getAccountOrderItem
    intent: Get an order item
    question: How do I fetch one item from an order?
  phrasing_ops: 4
  slug: cvent-hospitality-cloud-orders-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: 'Process forms automate data collection and notifications related to planning and executing events. Process form submissions are responses to a specific process form, providing data the form requests. '
  name: Cvent Hospitality Cloud Process Form API
  phrasing_intents:
  - id: listProcessFormSubmission
    intent: List process form submissions
    question: Which submissions have been made to process forms?
  phrasing_ops: 1
  slug: cvent-hospitality-cloud-process-form-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: Beta - All APIs are in Beta. Proposal Drafts are editable copies of proposals. This API allows you to edit proposal data privately before publishing.
  name: Cvent Hospitality Cloud Proposal Draft API
  phrasing_intents:
  - id: createProposalDraft
    intent: Create a proposal draft
    question: How do I start a new proposal draft for an RFP?
  phrasing_ops: 1
  slug: cvent-hospitality-cloud-proposal-draft-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: RFP additional details APIs for managing past event references and other miscellaneous RFP operations.
  name: Cvent Hospitality Cloud RFP Additional Details API
  phrasing_intents:
  - id: listRfpPastEvents
    intent: List past events saved on an RFP
    question: What past events did the planner list on an RFP?
  phrasing_ops: 1
  slug: cvent-hospitality-cloud-rfp-additional-details-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: RFP (Request for Proposal) management APIs for core RFP operations including CRUD operations for base RFPs.
  name: Cvent Hospitality Cloud RFP Management API
  phrasing_intents:
  - id: getRfpLeadSource
    intent: Get an RFP lead source
    question: Where did a particular RFP originate from?
  - id: getRfpLeadSourceSection
    intent: Get an RFP lead source section
    question: Which specific section of a lead source did an RFP come from?
  - id: getRFP
    intent: Get an RFP
    question: What are the basic details of an RFP?
  phrasing_ops: 3
  slug: cvent-hospitality-cloud-rfp-management-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: RFP requirements APIs for managing RFP-specific requirements including guest rooms, meeting rooms, custom questions, custom fields, and attachments (CRUD operations).
  name: Cvent Hospitality Cloud RFP Requirements API
  phrasing_intents:
  - id: listRfpAgendaItems
    intent: List agenda items on an RFP
    question: What agenda items are on an RFP?
  - id: listRfpAgendaItemSchedules
    intent: List schedules for RFP agenda items
    question: When did the hosts add each agenda item to an RFP?
  - id: listRfpAttachments
    intent: List attachments on an RFP
    question: Which attachments were added to an RFP?
  - id: listRfpCustomFields
    intent: List custom field answers on an RFP
    question: What did guests answer on custom fields for an RFP?
  - id: getRfpGuestRooms
    intent: Get guest room requirements for an RFP
    question: How many guest rooms does an RFP require?
  - id: listRfpInternalDocuments
    intent: List internal documents on an RFP
    question: Which internal documents were added to an RFP?
  - id: listRfpQuestions
    intent: List the questions on an RFP
    question: What standard and custom questions are on an RFP?
  phrasing_ops: 7
  slug: cvent-hospitality-cloud-rfp-requirements-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: Suppliers are the venues and service providers that receive and respond to RFPs. Use these APIs to manage supplier associations, view recipient history, and create award details.
  name: Cvent Hospitality Cloud RFP Suppliers API
  phrasing_intents:
  - id: listRfpRecipientsHistory
    intent: List recipients copied on an RFP
    question: Who was copied on an RFP over time?
  - id: getRfpSuppliers
    intent: List suppliers on an RFP
    question: Which suppliers are associated with an RFP?
  phrasing_ops: 2
  slug: cvent-hospitality-cloud-rfp-suppliers-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: Seating lets you plan seating at your events by configuring tables and assigning seats to your attendees. The seating APIs allow you to create, update, and delete seating, tables, seats, and seating a
  name: Cvent Hospitality Cloud Seating API
  phrasing_intents:
  - id: listSeating
    intent: List seating plans for an event
    question: What seating plans exist for an event?
  - id: getEventTableAssignments
    intent: List table assignments across all seating plans
    question: Which tables are assigned across every seating plan in an event?
  - id: getSeating
    intent: Get one seating plan for an event
    question: What are the details of a specific seating plan?
  - id: getTableAssignment
    intent: List table assignments for one seating plan
    question: Which tables are assigned in a particular seating plan?
  - id: listTables
    intent: List tables in a seating plan
    question: What tables are in a seating plan?
  - id: getTable
    intent: Get one table in a seating plan
    question: What are the details of a specific table in a seating plan?
  - id: listSeats
    intent: List seats at a table
    question: Which seats are at a table?
  - id: getSeat
    intent: Get one seat at a table
    question: What are the details of a specific seat?
  phrasing_ops: 8
  slug: cvent-hospitality-cloud-seating-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: A session is a presentation, discussion, or activity. Use these APIs to get information about your sessions and use the session ID to get further data within the event.
  name: Cvent Hospitality Cloud Sessions API
  phrasing_intents:
  - id: getSessionLocation
    intent: List session locations for an event
    question: Which rooms are session locations at my event?
  - id: addSessionLocation
    intent: Add a session location to an event
    question: How do I add a new room or venue to an event's session locations?
  - id: createProgramItem
    intent: Add a session program item
    question: How do I add a talk or workshop to a session's schedule?
  - id: listProgramItems
    intent: List session program items
    question: What talks, workshops and panels are on my event's session schedule?
  - id: filterProgramItemDocuments
    intent: Filter session program item documents
    question: How do I list documents attached to session program items?
  - id: listProgramItemsPostFilters
    intent: List session program items with a filter
    question: How do I list the session program items in an event?
  - id: updateProgramItem
    intent: Update a session program item
    question: How do I change the name of a session program item?
  - id: deleteProgramItem
    intent: Delete a session program item
    question: How do I remove a session program item?
  phrasing_ops: 29
  slug: cvent-hospitality-cloud-sessions-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: Retrieves Check-In & Check-Out Signatures Of Attendees
  name: Cvent Hospitality Cloud Signatures API
  phrasing_intents:
  - id: getSignatures
    intent: List check-in and check-out signatures
    question: Which guests signed in or out at check-in?
  phrasing_ops: 1
  slug: cvent-hospitality-cloud-signatures-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: Speakers are individuals presenting at your event's session(s). Use Speaker APIs to read existing speaker data, create new speakers or update existing speakers in your events.
  name: Cvent Hospitality Cloud Speakers API
  phrasing_intents:
  - id: getSessionProgramSpeakers
    intent: List session speakers
    question: Which speakers are assigned to session program items?
  - id: listSessionProgramSpeakersPostFilters
    intent: List session speakers with a POST filter
    question: Can I send a long session program speaker filter in the request body?
  - id: createSessionProgramSpeaker
    intent: Add a speaker to a session program item
    question: How do I assign a speaker to a session program item?
  - id: getSessionProgramSpeaker
    intent: Get a session program speaker
    question: How do I see one speaker's session program association?
  - id: deleteSessionProgramSpeaker
    intent: Remove a speaker from a session program item
    question: How do I take a speaker off a session program item?
  - id: listSpeakersCategories
    intent: List speaker categories
    question: What speaker categories exist?
  - id: addSpeakerCategory
    intent: Create a speaker category
    question: How do I create a new category for speakers?
  - id: listSpeakers
    intent: List speakers
    question: Who are the speakers at my event?
  phrasing_ops: 19
  slug: cvent-hospitality-cloud-speakers-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: Surveys are lists of questions deployed to your contacts. Surveys can be standalone or can be associated to a Cvent event. Use these APIs to search for surveys and retrieve the associated questions an
  name: Cvent Hospitality Cloud Surveys API
  phrasing_intents:
  - id: getAllEventSurveyResponses
    intent: List survey responses across all events
    question: How do I pull survey responses from every event in one call?
  - id: getEventSurveys
    intent: List surveys on an event
    question: What surveys are attached to a specific event?
  - id: getEventSurveyQuestions
    intent: List questions in an event survey
    question: What questions are in a survey on an event?
  - id: getEventSurveyRespondents
    intent: List respondents who filled in an event survey
    question: Who has already responded to a survey at my event?
  - id: createEventSurveyRespondent
    intent: Add a respondent to an event survey
    question: How do I add a new attendee as a respondent to an event survey?
  - id: updateEventSurveyRespondent
    intent: Update an event survey respondent
    question: Can I change the score or response duration of an attendee who already responded to an event survey?
  - id: createEventSurveyResponses
    intent: Submit answers for an event survey respondent
    question: How do I record a respondent's answers to an event survey?
  - id: getEventSurveyResponses
    intent: List individual answers from an event survey
    question: Where do I see the actual answers people gave on an event survey?
  phrasing_ops: 23
  slug: cvent-hospitality-cloud-surveys-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: 'Transactions represent the financial exchanges that occur within your account. Use these APIs to retrieve and manage transaction data, including charges, refunds, and adjustments associated with your '
  name: Cvent Hospitality Cloud Transactions API
  phrasing_intents:
  - id: getAccountTransactions
    intent: List transactions in the account
    question: What transactions have happened in my account?
  - id: getTransaction
    intent: Get a transaction
    question: How do I look up one transaction by its ID?
  - id: getAccountTransactionItems
    intent: List items of a transaction
    question: What line items make up a transaction?
  - id: getAccountTransactionItem
    intent: Get one transaction item
    question: How do I fetch a single item inside a transaction?
  phrasing_ops: 4
  slug: cvent-hospitality-cloud-transactions-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: The travel account, or corporation that represents the demand-side of travel RFPs.
  name: Cvent Hospitality Cloud Travel Accounts API
  phrasing_intents:
  - id: ListTravelAccounts
    intent: List travel accounts
    question: Which travel accounts exist for my organization?
  - id: ListSupplierAccounts
    intent: List supplier travel accounts
    question: What supplier travel accounts are set up?
  - id: getTravelAccount
    intent: Get a travel account
    question: What are the details of one travel account?
  - id: getSupplierAccount
    intent: Get a supplier travel account
    question: What supplier account is linked to a travel account?
  phrasing_ops: 4
  slug: cvent-hospitality-cloud-travel-accounts-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: The Travel RFP APIs provide access to travel programs and proposals. A travel program represents a request for proposal (RFP) that defines the specific travel needs and requirements of a travel accoun
  name: Cvent Hospitality Cloud Travel RFPs API
  phrasing_intents:
  - id: ListTravelPrograms
    intent: List travel programs
    question: Which travel programs are available for travel managers to choose from?
  - id: ListTravelProgramsQuestions
    intent: List questions asked in travel programs
    question: What questions are travel managers asked before booking a trip?
  - id: getTravelProgram
    intent: Get a travel program
    question: What details are included in one travel program?
  - id: ListTravelProgramQuestions
    intent: List questions in a travel program
    question: What questions does a specific travel program ask?
  - id: getTravelProgramQuestion
    intent: Get one question in a travel program
    question: What is the wording of a single question in a travel program?
  - id: ListTravelProposals
    intent: List travel proposals
    question: Which travel proposals have been submitted?
  - id: ListTravelProposalBids
    intent: List bids on travel proposals
    question: What bids have been made on travel proposals?
  - id: GetTravelProposalBid
    intent: Get a travel proposal bid
    question: What details are in one travel proposal bid?
  phrasing_ops: 9
  slug: cvent-hospitality-cloud-travel-rfps-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: The Travel Supplier APIs provide access to Cvent data related to hotels, apartments, and other travel providers. This includes information related to properties, and sleeping rooms.
  name: Cvent Hospitality Cloud Travel Suppliers API
  phrasing_intents:
  - id: PropertyApiListBrands
    intent: List travel supplier brands
    question: Which hotel brands are available as travel suppliers?
  - id: PropertyApiGetBrand
    intent: Get a supplier brand
    question: What details are stored for one hotel brand?
  - id: PropertyApiListChains
    intent: List travel supplier chains
    question: Which hotel chains are listed as travel suppliers?
  - id: PropertyApiGetChain
    intent: Get a supplier chain
    question: What details are stored for one hotel chain?
  - id: PropertyApiListProperties
    intent: List travel supplier properties
    question: Which hotels are listed as travel suppliers?
  - id: PropertyApiGetProperty
    intent: Get a supplier property
    question: What details are stored for one hotel property?
  - id: BtApiGetPropertyRooms
    intent: List supplier property rooms
    question: Which room types are available at a supplier property?
  - id: PropertyApiGetPropertyRoom
    intent: Get a supplier property room
    question: Can I read the details of a hotel room offered by a travel supplier?
  phrasing_ops: 8
  slug: cvent-hospitality-cloud-travel-suppliers-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: Use these APIs view your REST API usage and limits metrics. For more details on limits - [Rate Limits](#section/Getting-Started/Rate-Limits)
  name: Cvent Hospitality Cloud Usage API
  phrasing_intents:
  - id: getUsage
    intent: Get API call usage for the last seven days
    question: How many API calls has my account made in the last seven days?
  - id: getUsageTier
    intent: Get my account's current API usage tier
    question: Which API usage tier is my account on?
  phrasing_ops: 2
  slug: cvent-hospitality-cloud-usage-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: The [SCIM](https://www.simplecloud.info/) standard allows for easier cross-domain identity management. This API allows you to manage your account users and SCIM groups (representing Cvent user roles).
  name: Cvent Hospitality Cloud User SCIM API
  phrasing_intents:
  - id: getUserGroups
    intent: List SCIM user roles
    question: Which SCIM groups exist in my account?
  - id: getResourceTypes
    intent: List SCIM resource types
    question: Which resource types does SCIM know about?
  - id: getResourceType
    intent: Get a SCIM resource type
    question: What does a given SCIM resource type define?
  - id: getSchemas
    intent: List SCIM schemas
    question: What SCIM schemas are available for users and groups?
  - id: getSchema
    intent: Get a user or group schema
    question: What fields does a specific user schema have?
  - id: getServiceProviderConfig
    intent: Get SCIM service provider config
    question: What SCIM configurations does Cvent use?
  - id: createUser
    intent: Provision a user over SCIM
    question: How do I provision a new user over SCIM?
  - id: listUsers
    intent: List users provisioned over SCIM
    question: Which users have been provisioned to Cvent over SCIM?
  phrasing_ops: 11
  slug: cvent-hospitality-cloud-user-scim-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: Operations for managing account users and user groups, including creation, retrieval, update, and deletion. Use these endpoints to administer user access and roles within your account.
  name: Cvent Hospitality Cloud Users API
  phrasing_intents:
  - id: getAccountUserGroups
    intent: List account user groups
    question: Which user groups exist in my account?
  - id: createAccountUserGroup
    intent: Create an account user group
    question: How do I create a new user group for my account?
  - id: getAccountUserGroup
    intent: Get an account user group
    question: What are the details of one account user group?
  - id: updateAccountUserGroup
    intent: Update an account user group
    question: Can I rename an existing user group?
  - id: deleteAccountUserGroup
    intent: Delete an account user group
    question: How do I delete a user group I no longer need?
  - id: addUserToAccountUserGroup
    intent: Add a user to an account user group
    question: How do I put a user into an account user group?
  - id: deleteUserFromAccountUserGroup
    intent: Remove a user from an account user group
    question: How do I take a user out of an account user group?
  phrasing_ops: 7
  slug: cvent-hospitality-cloud-users-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: Manage meeting rooms for a venue, including creating and updating room details, configuring capacities and amenities, and associating images.
  name: Cvent Hospitality Cloud Venue Meeting Rooms API
  phrasing_intents:
  - id: createMeetingRoom
    intent: Add a meeting room to a venue
    question: How do I add a new meeting room to a venue with its dimensions?
  - id: listMeetingRoomsOverviews
    intent: List meeting rooms at a venue
    question: What meeting rooms does a venue have?
  - id: updateMeetingRoom
    intent: Replace a meeting room's details
    question: How do I overwrite a meeting room's dimensions and name?
  - id: patchMeetingRoom
    intent: Partially update a meeting room
    question: Can I change just a meeting room's description without resending everything?
  - id: associateMeetingRoomImage
    intent: Attach an image to a meeting room
    question: How do I upload a photo for a meeting room?
  - id: listMeetingRoomImages
    intent: List images of a meeting room
    question: Does a meeting room have an image?
  - id: disassociateMeetingRoomImage
    intent: Remove a meeting room's image
    question: How do I remove the photo from a meeting room?
  - id: getMeetingRoomOverview
    intent: Get one meeting room's overview
    question: What are the dimensions and capacity of a specific meeting room?
  phrasing_ops: 8
  slug: cvent-hospitality-cloud-venue-meeting-rooms-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: Manage venue profile details including type, contact information, address, and other venue properties.
  name: Cvent Hospitality Cloud Venue Profiles API
  phrasing_intents:
  - id: updateVenueDetails
    intent: Replace a venue's details
    question: How do I fully update a venue's name, address and phone numbers?
  - id: patchVenueDetails
    intent: Partially update a venue's details
    question: Can I change just a venue's website address without resending everything?
  - id: getVenueDetailsOverview
    intent: Get an overview of a venue's details
    question: What name, type and address does a venue have?
  - id: updateVenueFacility
    intent: Replace a venue's facility information
    question: How do I fully update a venue's meeting rooms and sleeping inventory?
  - id: patchVenueFacility
    intent: Partially update a venue's facility information
    question: Can I change just a venue's tax rate without resending the rest of facility info?
  phrasing_ops: 5
  slug: cvent-hospitality-cloud-venue-profiles-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: Videos can be added to Cvent events with renditions at various resolutions, audio files, reactions tracks, and text tracks. Attendee viewership is tracked to get insight into durations, devices used a
  name: Cvent Hospitality Cloud Video API
  phrasing_intents:
  - id: listVideos
    intent: List videos in my account
    question: Which videos are available in my account?
  - id: getVideoViews
    intent: List video views
    question: How many views has each of my videos gotten?
  - id: listAudioTracks
    intent: List audio tracks of a video
    question: What audio tracks are available for a video?
  - id: listVideoRenditions
    intent: List renditions of a video
    question: Which video renditions exist for a video?
  - id: createTextTrack
    intent: Create a text track for a video
    question: How do I add subtitles to a video?
  - id: listVideoTextTracks
    intent: List text tracks of a video
    question: What subtitles are available for a video?
  - id: updateTextTrack
    intent: Update a text track of a video
    question: How do I change the language or label of an existing text track?
  phrasing_ops: 7
  slug: cvent-hospitality-cloud-video-api
- baseURL: https://api-platform.cvent.com/ea
  baseurl_source: declared
  description: Webcasts are virtual or livestreaming components of your Cvent events. Use these APIs to integrate your virtual events from outside sources into your Cvent workflows, create and delete webcasts from w
  name: Cvent Hospitality Cloud Webcasts API
  phrasing_intents:
  - id: createWebcast
    intent: Create a webcast for an event
    question: How do I create a webcast for a session or appointment?
  - id: listWebcasts
    intent: List webcasts for an event
    question: Which webcasts are set up for my event?
  - id: listAttendeeLinks
    intent: List attendee links across webcasts
    question: What attendee links exist across all webcasts?
  - id: listPlayers
    intent: List webcast player details
    question: Which player types are configured for webcasts?
  - id: getWebcastById
    intent: Get a webcast's details
    question: How do I look up one webcast by ID?
  - id: deleteWebcast
    intent: Delete a webcast
    question: How do I delete a webcast I no longer need?
  - id: updateWebcast
    intent: Update an existing webcast
    question: Can I change the title or status of a webcast I already created?
  - id: createAttendeeLinks
    intent: Create attendee links for a webcast
    question: How do I generate new attendee links for a webcast?
  phrasing_ops: 11
  slug: cvent-hospitality-cloud-webcasts-api
artifact_total: 73
asyncapis:
- description: ''
  name: Cvent Hospitality Cloud Webhooks
  slug: cvent-hospitality-cloud-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/cvent-hospitality-cloud/finops/cvent-hospitality-cloud-finops.yml
  title: ''
  type: FinOps
  url: finops/cvent-hospitality-cloud-finops.yml
- group: other
  href: https://artifacts.apis.io/cvent-hospitality-cloud/capabilities/cvent-hospitality-cloud-capability-edges.yml
  title: Cvent Hospitality Cloud Business Capability Map
  type: CapabilityMap
  url: capabilities/cvent-hospitality-cloud-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/cvent-hospitality-cloud/overlays/cvent-hospitality-cloud-housing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cvent-hospitality-cloud-housing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cvent-hospitality-cloud/skills/cvent-hospitality-cloud-reglink-room-block-booking.md
  title: ''
  type: AgentSkill
  url: skills/cvent-hospitality-cloud-reglink-room-block-booking.md
- group: agent
  href: https://artifacts.apis.io/cvent-hospitality-cloud/skills/cvent-hospitality-cloud-housing-reservation-management.md
  title: ''
  type: AgentSkill
  url: skills/cvent-hospitality-cloud-housing-reservation-management.md
- group: other
  href: https://artifacts.apis.io/cvent-hospitality-cloud/overlays/cvent-hospitality-cloud-authentication-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cvent-hospitality-cloud-authentication-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cvent-hospitality-cloud/skills/cvent-hospitality-cloud-authentication-and-quota.md
  title: ''
  type: AgentSkill
  url: skills/cvent-hospitality-cloud-authentication-and-quota.md
- group: other
  href: https://artifacts.apis.io/cvent-hospitality-cloud/overlays/cvent-hospitality-cloud-rfp-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cvent-hospitality-cloud-rfp-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cvent-hospitality-cloud/overlays/cvent-hospitality-cloud-rfp-requirements-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cvent-hospitality-cloud-rfp-requirements-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cvent-hospitality-cloud/overlays/cvent-hospitality-cloud-rfp-suppliers-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cvent-hospitality-cloud-rfp-suppliers-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cvent-hospitality-cloud/overlays/cvent-hospitality-cloud-rfp-additional-details-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cvent-hospitality-cloud-rfp-additional-details-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cvent-hospitality-cloud/overlays/cvent-hospitality-cloud-proposal-drafts-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cvent-hospitality-cloud-proposal-drafts-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cvent-hospitality-cloud/overlays/cvent-hospitality-cloud-venue-profiles-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cvent-hospitality-cloud-venue-profiles-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cvent-hospitality-cloud/overlays/cvent-hospitality-cloud-venue-meeting-rooms-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cvent-hospitality-cloud-venue-meeting-rooms-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cvent-hospitality-cloud/overlays/cvent-hospitality-cloud-meeting-requests-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cvent-hospitality-cloud-meeting-requests-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cvent-hospitality-cloud/overlays/cvent-hospitality-cloud-travel-rfps-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cvent-hospitality-cloud-travel-rfps-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cvent-hospitality-cloud/overlays/cvent-hospitality-cloud-travel-suppliers-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cvent-hospitality-cloud-travel-suppliers-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cvent-hospitality-cloud/overlays/cvent-hospitality-cloud-travel-accounts-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cvent-hospitality-cloud-travel-accounts-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cvent-hospitality-cloud/overlays/cvent-hospitality-cloud-event-travel-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cvent-hospitality-cloud-event-travel-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cvent-hospitality-cloud/overlays/cvent-hospitality-cloud-signatures-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cvent-hospitality-cloud-signatures-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cvent-hospitality-cloud/agentic-access/cvent-hospitality-cloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cvent-hospitality-cloud-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cvent-hospitality-cloud/security/cvent-hospitality-cloud-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cvent-hospitality-cloud-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cvent-hospitality-cloud/security/cvent-hospitality-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cvent-hospitality-cloud-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cvent-hospitality-cloud/authentication/cvent-hospitality-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cvent-hospitality-cloud-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cvent-hospitality-cloud/scopes/cvent-hospitality-cloud-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cvent-hospitality-cloud-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cvent
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.cvent.com/
- group: operate
  title: ''
  type: Support
  url: https://support.cvent.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cvent.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cvent.com/en/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.cvent.com/en/blog/feed.xml
- group: company
  title: ''
  type: Website
  url: https://www.cvent.com/en/supplier-venue
- group: other
  title: ''
  type: SupplierNetwork
  url: https://www.cvent.com/venues
- group: other
  title: ''
  type: Passkey
  url: https://www.cvent.com/en/supplier-venue/passkey
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cvent.com/en/product-terms-of-use
- group: docs
  title: ''
  type: Documentation
  url: https://developers.cvent.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developers.cvent.com/documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.cvent.com/docs/rest-api/tutorials/developer-quickstart
- group: start
  title: ''
  type: SignUp
  url: https://developers.cvent.com/signup
- group: start
  title: ''
  type: Login
  url: https://developers.cvent.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.cvent.com/en/blog/latest
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.cvent.com/
- group: auth
  href: https://artifacts.apis.io/cvent-hospitality-cloud/conformance/cvent-hospitality-cloud-conformance.yml
  title: ''
  type: Compliance
  url: conformance/cvent-hospitality-cloud-conformance.yml
- group: design
  href: https://artifacts.apis.io/cvent-hospitality-cloud/conformance/cvent-hospitality-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cvent-hospitality-cloud-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cvent-hospitality-cloud/mcp/cvent-hospitality-cloud-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cvent-hospitality-cloud-mcp.yml
- group: build
  href: https://artifacts.apis.io/cvent-hospitality-cloud/mcp/cvent-hospitality-cloud-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cvent-hospitality-cloud-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/cvent-hospitality-cloud/packages/cvent-hospitality-cloud-packages.yml
  title: ''
  type: Packages
  url: packages/cvent-hospitality-cloud-packages.yml
- group: build
  href: https://artifacts.apis.io/cvent-hospitality-cloud/packages/cvent-hospitality-cloud-packages.yml
  title: ''
  type: SDKs
  url: packages/cvent-hospitality-cloud-packages.yml
- group: agent
  href: https://artifacts.apis.io/cvent-hospitality-cloud/well-known/cvent-hospitality-cloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cvent-hospitality-cloud-well-known.yml
- group: agent
  href: https://artifacts.apis.io/cvent-hospitality-cloud/llms/cvent-hospitality-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cvent-hospitality-cloud-llms.txt
- group: agent
  title: ''
  type: LlmsText
  url: https://www.cvent.com/llms.txt
- group: other
  href: https://artifacts.apis.io/cvent-hospitality-cloud/wsdl/cvent-hospitality-cloud-soap-v200611.wsdl
  title: ''
  type: WSDL
  url: wsdl/cvent-hospitality-cloud-soap-v200611.wsdl
- group: design
  href: https://artifacts.apis.io/cvent-hospitality-cloud/errors/cvent-hospitality-cloud-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cvent-hospitality-cloud-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cvent-hospitality-cloud/lifecycle/cvent-hospitality-cloud-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cvent-hospitality-cloud-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/cvent-hospitality-cloud/changelog/cvent-hospitality-cloud-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cvent-hospitality-cloud-changelog.yml
- group: design
  href: https://artifacts.apis.io/cvent-hospitality-cloud/conventions/cvent-hospitality-cloud-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cvent-hospitality-cloud-conventions.yml
- group: design
  href: https://artifacts.apis.io/cvent-hospitality-cloud/data-model/cvent-hospitality-cloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cvent-hospitality-cloud-data-model.yml
- group: start
  href: https://artifacts.apis.io/cvent-hospitality-cloud/sandbox/cvent-hospitality-cloud-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cvent-hospitality-cloud-sandbox.yml
- group: design
  href: https://artifacts.apis.io/cvent-hospitality-cloud/asyncapi/cvent-hospitality-cloud-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cvent-hospitality-cloud-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/cvent-hospitality-cloud/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/cvent-hospitality-cloud/rate-limits/cvent-hospitality-cloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cvent-hospitality-cloud-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cvent-hospitality-cloud/plans/cvent-hospitality-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cvent-hospitality-cloud-plans-pricing.yml
- group: operate
  title: ''
  type: Support
  url: https://www.cvent.com/en/contact/support
- group: other
  href: https://artifacts.apis.io/cvent-hospitality-cloud/compliance/cvent-hospitality-cloud-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cvent-hospitality-cloud-compliance.yml
created: '2024-01-01'
description: Cvent Hospitality Cloud is the hotel and venue product line of the Cvent Platform. It includes the Cvent Supplier Network (the marketplace connecting event planners with hotels and venues for RFPs and bookings), Passkey (hotel room block and housing management), Venue Sourcing (venue search and discovery), and Sales & Catering (booking management, catering, and contracts). Programmatic access is delivered primarily through the Passkey RegLink REST APIs (with legacy SOAP and URL-based options) and the unified Cvent Platform REST API. Authentication uses OAuth 2.0 client credentials with the token endpoint at api-platform.cvent.com/ea/oauth2/token.
finops:
- has_sources: false
  method: generated
  name: Cvent Hospitality Cloud Finops
  primary_unit: request
  service_category: API
  slug: cvent-hospitality-cloud-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cvent-hospitality-cloud.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.cvent.com over streamable HTTP requiring OAuth.
  name: Cvent MCP Server
  slug: cvent-mcp-server
modified: '2026-09-07'
name: Cvent Hospitality Cloud
nav: Providers
network: true
overview: 'Cvent Hospitality Cloud publishes 17 API contracts, indexed on the [APIs.io](https://apis.io/) network as 57 APIs, including Appointments API, Attendee Activities API, Attendee Insights API, and 54 more. Tagged areas include Catering, Group Bookings, Hospitality, Hospitality Cloud, and Hotels.


  The Cvent Hospitality Cloud catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Cvent Hospitality Cloud''s developer surface includes authentication, support, engineering blog, documentation, API reference, getting-started guide, signup flow, and 57 more developer resources.'
plans:
- name: Cvent Hospitality Cloud Plans Pricing
  plan_count: 0
  slug: cvent-hospitality-cloud-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 3
  name: Cvent Hospitality Cloud Rate Limits
  slug: cvent-hospitality-cloud-rate-limits
rules:
- authorship: generated
  effective_rule_count: 118
  extends:
  - spectral:oas
  name: Cvent Hospitality Cloud API Rules
  rule_count: 77
  severity_counts:
    error: 47
    hint: 0
    info: 5
    warn: 25
  slug: cvent-hospitality-cloud-rules
scopes:
- name: Cvent Hospitality Cloud Scopes
  scope_count: 238
  slug: cvent-hospitality-cloud-scopes
  summary_line: 238 scopes · clientCredentials/authorizationCode
score:
  band: strong
  composite: 61.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 59.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.55
  coverage:
    artifact_dirs: 36
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 31.8
    contract_quality: 65.2
    developer_ergonomics: 71.5
    discoverability: 80.0
    operational_transparency: 69.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 61.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 56
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/cvent-hospitality-cloud/cvent-hospitality-cloud-2026-06-20T175403.png
security:
- kind: authentication
  name: Cvent Hospitality Cloud Authentication
  slug: cvent-hospitality-cloud-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Cvent Hospitality Cloud Domain Security
  slug: cvent-hospitality-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Cvent Hospitality Cloud Trust Center
  slug: cvent-hospitality-cloud-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, HIPAA, FedRAMP, GDPR
skill_count: 5
skills:
- name: cvent-authentication-and-quota
  slug: cvent-hospitality-cloud-authentication-and-quota
  url: https://artifacts.apis.io/cvent-hospitality-cloud/skills/cvent-hospitality-cloud-authentication-and-quota.md
- name: cvent-housing-reservation-management
  slug: cvent-hospitality-cloud-housing-reservation-management
  url: https://artifacts.apis.io/cvent-hospitality-cloud/skills/cvent-hospitality-cloud-housing-reservation-management.md
- name: cvent-reglink-room-block-booking
  slug: cvent-hospitality-cloud-reglink-room-block-booking
  url: https://artifacts.apis.io/cvent-hospitality-cloud/skills/cvent-hospitality-cloud-reglink-room-block-booking.md
- name: cvent-rfp-intake
  slug: cvent-hospitality-cloud-rfp-intake
  url: https://artifacts.apis.io/cvent-hospitality-cloud/skills/cvent-hospitality-cloud-rfp-intake.md
- name: cvent-venue-profile-maintenance
  slug: cvent-hospitality-cloud-venue-profile-maintenance
  url: https://artifacts.apis.io/cvent-hospitality-cloud/skills/cvent-hospitality-cloud-venue-profile-maintenance.md
slug: cvent-hospitality-cloud
tags:
- Catering
- Group Bookings
- Hospitality
- Hospitality Cloud
- Hotels
- Housing
- OAuth
- Passkeys
- Reservations
- RFP
- Room Blocks
- Sales
- Sourcing
- Supplier Network
- Venues
- Venue Sourcing
- Authentication
website: https://www.cvent.com/en/supplier-venue
---
