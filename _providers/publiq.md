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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
  score: 31.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 155
  human_in_the_loop: 0
  name: publiq Agentic Access
  operation_count: 252
  slug: publiq-agentic-access
  summary_line: 252 operations · 155 acting
api_count: 10
apis:
- baseURL: https://io.uitdatabank.be
  baseurl_source: declared
  description: The Associations API from publiq — 3 operation(s) for associations.
  name: publiq Associations API
  phrasing_intents:
  - id: get-associations
    intent: List associations an organizer can see or register
    question: Which associations can my organizer see or register memberships for?
  - id: get-passholders-passholderId-association-memberships
    intent: List a passholder's association memberships
    question: Which associations is a passholder a member of?
  - id: post-passholders-passholderId-association-memberships
    intent: Create or renew a passholder's association membership
    question: How do I register a passholder for an association?
  - id: delete-passholders-passholderId-association-memberships-associationId
    intent: Delete a passholder's association membership
    question: How do I remove a passholder from an association?
  phrasing_ops: 4
  slug: publiq-associations-api
- baseURL: https://io.uitdatabank.be
  baseurl_source: declared
  description: The Card Systems API from publiq — 5 operation(s) for card systems.
  name: publiq Card Systems API
  phrasing_intents:
  - id: get-card-systems
    intent: Search card systems
    question: Which card systems exist for a given city?
  - id: get-cardsystems-cardsystemid
    intent: Get a card system
    question: What are the details of one card system?
  - id: get-cardsystems-cardsystemid-social-tariff-settings
    intent: Get social tariff settings (deprecated)
    question: What social tariffs apply to a postal code in a card system?
  - id: get-cardsystems-cardsystemid-city-settings
    intent: Get city settings for a card system
    question: What city-specific settings does a card system have?
  - id: get-card-systems-cardsystemid-membership-prices
    intent: Get membership prices for a card system
    question: How much does a membership cost for a specific card type?
  phrasing_ops: 5
  slug: publiq-card-systems-api
- baseURL: https://io.uitdatabank.be
  baseurl_source: declared
  description: The Cards API from publiq — 2 operation(s) for cards.
  name: publiq Cards API
  phrasing_intents:
  - id: get-cards
    intent: Check a card's status
    question: Is a particular UiTPAS card active?
  - id: get-cards-social-tariff-cardSystemId-active
    intent: List currently valid social tariff cards
    question: Which social tariff cards are valid right now?
  phrasing_ops: 2
  slug: publiq-cards-api
- baseURL: https://io.uitdatabank.be
  baseurl_source: declared
  description: The Current Passholder API from publiq — 4 operation(s) for current passholder.
  name: publiq Current Passholder API
  phrasing_intents:
  - id: get-uitid-passholder-registration-token
    intent: Get a token to register a passholder in UiTiD
    question: How do I register a UiTPAS passholder in UiTiD with their number and date of birth?
  - id: get-uitid-passholder-status
    intent: Check a passholder's UiTiD registration status
    question: Has the passholder already linked their UiTiD account?
  - id: register-uitid-passholder
    intent: Register a passholder's UiTiD account
    question: How does a passholder finish registering in UiTiD once they have a token?
  - id: get-passholders-me
    intent: Get the current user's passholder
    question: Which passholder is linked to the current user?
  - id: post-passholders-me
    intent: Register a passholder for the current user
    question: How do I register a passholder for myself?
  phrasing_ops: 5
  slug: publiq-current-passholder-api
- baseURL: https://io.uitdatabank.be
  baseurl_source: declared
  description: The Events API from publiq — 42 operation(s) for events.
  name: publiq Events API
  phrasing_intents:
  - id: event-post
    intent: Create an event
    question: How do I add a new event to UiTdatabank?
  - id: event-get
    intent: Get an event
    question: How do I look up one event by its ID?
  - id: event-put
    intent: Replace an event's full details
    question: How do I overwrite an existing event with a complete new JSON body?
  - id: event-delete
    intent: Soft-delete an event
    question: How do I remove an event from publication channels without deleting it?
  - id: event-import-new
    intent: Create an event via the deprecated import endpoint
    question: Is there an older /imports/events endpoint for creating events?
  - id: event-import-update
    intent: Import an event through the deprecated import URL
    question: Is there still a deprecated import URL for events?
  - id: event-copies-post
    intent: Copy an event with new calendar info
    question: How do I duplicate an event but change its calendar information?
  - id: event-attendance-mode-put
    intent: Change an event's attendance mode
    question: How do I switch an event from online to offline?
  phrasing_ops: 54
  slug: publiq-events-api
- baseURL: https://io.uitdatabank.be
  baseurl_source: declared
  description: The Events & places API from publiq — 3 operation(s) for events & places.
  name: publiq Events & places API
  phrasing_intents:
  - id: get-events
    intent: Search events
    question: How do I find events in a certain postal code?
  - id: post-events
    intent: Search events via POST body
    question: Can I send an event search as a long query string in a POST body?
  - id: get-offers
    intent: Search events and places together
    question: How do I search both events and places in one query?
  - id: post-offers
    intent: Search events and places via POST body
    question: Can I send an events-and-places search as a POST body?
  - id: get-places
    intent: Search places
    question: Which places are open in a given postal code?
  - id: post-places
    intent: Search places
    question: Can I search the database for a venue by postal code?
  phrasing_ops: 6
  slug: publiq-events-places-api
- baseURL: https://io.uitdatabank.be
  baseurl_source: declared
  description: The External cards API from publiq — 2 operation(s) for external cards.
  name: publiq External cards API
  phrasing_intents:
  - id: get-external-cards-type-identification
    intent: Check if an external cardholder may visit
    question: Is this external cardholder allowed to visit my museum?
  - id: post-external-cards-type-identification-visits
    intent: Register an external cardholder's visit
    question: How do I register that an external cardholder visited my museum?
  phrasing_ops: 2
  slug: publiq-external-cards-api
- baseURL: https://io.uitdatabank.be
  baseurl_source: declared
  description: The Financial reports API from publiq — 5 operation(s) for financial reports.
  name: publiq Financial reports API
  phrasing_intents:
  - id: get-organizers-financial-reports-periods
    intent: List suggested financial report periods
    question: Which financial report periods are suggested for my organizer?
  - id: post-organizers-financial-reports
    intent: Start a financial report export
    question: How do I export a financial report for a date range?
  - id: get-organizers-financial-reports
    intent: List previously exported financial reports
    question: Which financial reports have already been exported for my organizer?
  - id: get-organizers-financial-reports-reportId
    intent: Check a financial report export status
    question: Has my financial report export finished?
  - id: get-organizers-financial-reports-reportId-downloadLink
    intent: Get a temporary download link for a financial report
    question: Can I get a short-lived download link for a financial report?
  - id: get-organizers-financial-reports-reportId-zip
    intent: Download a financial report as a zip
    question: How do I download the actual financial report file?
  phrasing_ops: 6
  slug: publiq-financial-reports-api
- baseURL: https://io.uitdatabank.be
  baseurl_source: declared
  description: The Grouppasses API from publiq — 3 operation(s) for grouppasses.
  name: publiq Grouppasses API
  phrasing_intents:
  - id: get-grouppasses
    intent: Search group passes
    question: Which group passes are available for a given UiTPAS number?
  - id: get-grouppasses-passholderId
    intent: Get a group pass by ID
    question: How do I look up one group pass when I have its ID?
  - id: get-grouppasses-passholderId-coupons
    intent: List coupons on a group pass
    question: Which coupons are granted to a group pass?
  phrasing_ops: 3
  slug: publiq-grouppasses-api
- baseURL: https://io.uitdatabank.be
  baseurl_source: declared
  description: The Images API from publiq — 2 operation(s) for images.
  name: publiq Images API
  phrasing_intents:
  - id: image-post
    intent: Upload an image for events, places or organizers
    question: How do I upload a photo so I can attach it to an event or place?
  - id: image-get
    intent: Get an uploaded image
    question: How do I look up an image I already uploaded?
  phrasing_ops: 2
  slug: publiq-images-api
- baseURL: https://io.uitdatabank.be
  baseurl_source: declared
  description: The Kiosk devices API from publiq — 5 operation(s) for kiosk devices.
  name: publiq Kiosk devices API
  phrasing_intents:
  - id: put-kiosks-setup
    intent: Set up a new kiosk device
    question: How do I configure a new kiosk device by its name and device ID?
  - id: get-kiosk-devices
    intent: Get the current kiosk configuration
    question: Which kiosk device am I currently configured as?
  - id: get-kiosks-event
    intent: Get the configured event on the kiosk
    question: What event is the kiosk currently configured to check in for?
  - id: put-kiosks-events
    intent: Configure the kiosk's event
    question: How do I set the kiosk to check in for a specific event?
  - id: delete-kiosks-events
    intent: Clear the kiosk's configured event
    question: How do I remove the event configured on the kiosk?
  - id: post-kiosks-checkin
    intent: Check in a passholder at the kiosk
    question: How do I check a passholder into an event using their NFC chip number?
  - id: get-kiosks-checkins
    intent: Get the event the kiosk is currently checking in for
    question: Which event is the kiosk currently allowing check-ins for?
  - id: get-kiosks-chip-numbers-chipNumber
    intent: Get a passholder's points by chip number
    question: How many points does a passholder have on their card?
  phrasing_ops: 8
  slug: publiq-kiosk-devices-api
- baseURL: https://io.uitdatabank.be
  baseurl_source: declared
  description: The Kiosks API from publiq — 2 operation(s) for kiosks.
  name: publiq Kiosks API
  phrasing_intents:
  - id: get-kiosks
    intent: List active kiosk devices
    question: Which kiosk devices are active at my organizer?
  - id: get-kiosks-kioskId-fixed-event
    intent: Get a kiosk's configured event
    question: Which event is a kiosk configured to show?
  - id: put-kiosks-kioskId-fixed-event
    intent: Fix a kiosk to one event
    question: How do I make a kiosk always show a specific event?
  - id: delete-kiosks-kioskId-fixed-event
    intent: Remove a kiosk's fixed event
    question: How do I let a kiosk auto-detect its event again?
  phrasing_ops: 4
  slug: publiq-kiosks-api
- baseURL: https://io.uitdatabank.be
  baseurl_source: declared
  description: The Mailing API from publiq — 1 operation(s) for mailing.
  name: publiq Mailing API
  phrasing_intents:
  - id: put-mailing-list
    intent: Subscribe an email to a mailing list
    question: How do I subscribe a person to a mailing list?
  phrasing_ops: 1
  slug: publiq-mailing-api
- baseURL: https://io.uitdatabank.be
  baseurl_source: declared
  conformant_ops: 0
  description: The News articles API from publiq — 2 operation(s) for news articles.
  name: publiq News articles API
  phrasing_intents:
  - id: news-articles-post
    intent: Create a news article
    question: How do I publish a news article about an event?
  - id: news-articles-get
    intent: Search news articles
    question: Which news articles has a given publisher published?
  - id: news-article-get
    intent: Get a news article
    question: What headline and text does a news article have?
  - id: news-article-put
    intent: Update a news article
    question: How do I correct the headline of an existing news article?
  - id: news-article-delete
    intent: Delete a news article
    question: How do I remove a news article?
  phrasing_ops: 5
  slug: publiq-news-articles-api
- baseURL: https://io.uitdatabank.be
  baseurl_source: declared
  description: The Orders API from publiq — 2 operation(s) for orders.
  name: publiq Orders API
  phrasing_intents:
  - id: post-orders
    intent: Create an online order for passholders
    question: How do I create an online order for a passholder?
  - id: get-orders-orderid
    intent: Retrieve an order
    question: How do I look up an order by ID?
  phrasing_ops: 2
  slug: publiq-orders-api
- baseURL: https://io.uitdatabank.be
  baseurl_source: declared
  description: The Organizers API from publiq — 20 operation(s) for organizers.
  name: publiq Organizers API
  phrasing_intents:
  - id: organizer-post
    intent: Create an organizer
    question: How do I create a new organizer with a website?
  - id: get-organizers
    intent: Search organizers
    question: How do I find organizers that match a name or website?
  - id: organizer-get
    intent: Get an organizer
    question: How do I look up one organizer by ID?
  - id: organizer-put
    intent: Update an organizer
    question: How do I replace an organizer's details entirely by overwriting the organizer record?
  - id: delete-organizer
    intent: Delete an organizer
    question: How do I delete an organizer I no longer need?
  - id: organizer-address-put
    intent: Set an organizer's address in one language
    question: How do I set the address of an organizer in a specific language?
  - id: organizer-address-nl-put
    intent: Set an organizer's address via the deprecated Dutch endpoint
    question: Is there a deprecated endpoint that sets an organizer's address only in Dutch, the default language?
  - id: organizer-address-delete
    intent: Remove an organizer's address
    question: How do I remove the address from an organizer?
  phrasing_ops: 31
  slug: publiq-organizers-api
- baseURL: https://io.uitdatabank.be
  baseurl_source: declared
  description: The Ownerships API from publiq — 4 operation(s) for ownerships.
  name: publiq Ownerships API
  phrasing_intents:
  - id: ownership-request
    intent: Request ownership of an item
    question: How do I claim ownership of an event or place?
  - id: get-ownerships
    intent: List ownership requests
    question: Who owns a given item in UiTdatabank?
  - id: delete-ownerships-ownershipId
    intent: Delete an ownership request
    question: How do I withdraw an ownership request I submitted?
  - id: post-ownership-approve
    intent: Approve an ownership request
    question: How do I approve someone's ownership request?
  - id: post-ownership-reject
    intent: Reject an ownership request
    question: How do I turn down an ownership request?
  phrasing_ops: 5
  slug: publiq-ownerships-api
- baseURL: https://io.uitdatabank.be
  baseurl_source: declared
  description: The Passholder Family API from publiq — 3 operation(s) for passholder family.
  name: publiq Passholder Family API
  phrasing_intents:
  - id: get-passholders-passholderId-family-members
    intent: List a passholder's family members
    question: Who are the family members linked to my passholder account?
  - id: post-passholders-passholderId-family-members
    intent: Add a family member to a passholder
    question: How do I add another passholder as a family member?
  - id: put-passholders-passholderId-family-members-familyMemberId
    intent: Update a family member
    question: How do I change the icon of an existing family member?
  - id: delete-passholders-passholderId-family-members-familyMemberId
    intent: Remove a family member
    question: How do I remove someone from my family list?
  - id: get-passholders-passholderId-families
    intent: List families a passholder belongs to
    question: Which other families is my passholder a member of?
  phrasing_ops: 5
  slug: publiq-passholder-family-api
- baseURL: https://io.uitdatabank.be
  baseurl_source: declared
  description: The Passholders API from publiq — 16 operation(s) for passholders.
  name: publiq Passholders API
  phrasing_intents:
  - id: get-passes
    intent: Look up a museum pass by card number
    question: How do I check whether a museum passholder is allowed to visit my museum?
  - id: get-passholders
    intent: Search museum passholders
    question: How do I find a museum passholder by name or email?
  - id: post-passholders
    intent: Register a new museum passholder
    question: How do I register a new museum passholder?
  - id: get-passholders-passholderId
    intent: Get a museum passholder by ID
    question: How do I retrieve a single museum passholder's details?
  - id: delete-passholders-passholderId
    intent: Remove a museum passholder
    question: How do I remove a museum passholder?
  - id: put-passholders-passholderId
    intent: Update a museum passholder
    question: How do I update a museum passholder's address or phone number?
  - id: get-passholders-passholderId-private
    intent: Read a passholder's private note
    question: How do I read the private note on a museum passholder?
  - id: put-passholders-passholderId-private
    intent: Update a passholder's private note
    question: How do I add or change a private note on a passholder?
  phrasing_ops: 23
  slug: publiq-passholders-api
- baseURL: https://io.uitdatabank.be
  baseurl_source: declared
  description: The Permissions API from publiq — 2 operation(s) for permissions.
  name: publiq Permissions API
  phrasing_intents:
  - id: get-permissions
    intent: List the organizers I can access
    question: Which organizers does my token give me access to?
  - id: get-permissions-clientId
    intent: List a client's organizer permissions
    question: What permissions does a given client ID have across organizers?
  - id: put-permissions-clientId
    intent: Update a client's organizer permissions
    question: How do I change the organizer permissions of a client?
  phrasing_ops: 3
  slug: publiq-permissions-api
- baseURL: https://io.uitdatabank.be
  baseurl_source: declared
  description: The Places API from publiq — 30 operation(s) for places.
  name: publiq Places API
  phrasing_intents:
  - id: place-post
    intent: Create a place
    question: How do I add a new venue to UiTdatabank?
  - id: place-get
    intent: Get a place
    question: What are the details of a specific venue?
  - id: place-put
    intent: Update a place record
    question: How do I update a place by overwriting its full record?
  - id: place-delete
    intent: Soft-delete a place
    question: How do I remove a venue from publication channels without deleting it?
  - id: place-import-create
    intent: Create a place via the deprecated import endpoint
    question: Can I still create a place through the older /imports/places endpoint?
  - id: place-import-update
    intent: Overwrite a place via the deprecated imports URL
    question: Can I still overwrite an existing place through the older imports endpoint?
  - id: place-address-put
    intent: Update a place's address in one language
    question: How do I correct a venue's address in a single language?
  - id: place-availableFrom-put
    intent: Set when a place becomes visible
    question: How do I make a venue visible on publication channels starting from a certain date?
  phrasing_ops: 39
  slug: publiq-places-api
- baseURL: https://io.uitdatabank.be
  baseurl_source: declared
  description: The Productions API from publiq — 4 operation(s) for productions.
  name: publiq Productions API
  phrasing_intents:
  - id: productions-merge
    intent: Merge two productions into one
    question: How do I merge two productions into a single production?
  - id: productions-add-event
    intent: Add an event to an existing production
    question: How do I add an event to a production that already exists?
  - id: productions-skip
    intent: Skip a suggested pair of events
    question: How do I tell the system to stop suggesting a pair of events?
  - id: productions-create
    intent: Create a production from events
    question: How do I create a production from a set of events?
  - id: productions-get
    intent: Search existing productions
    question: Which productions exist in the system?
  phrasing_ops: 5
  slug: publiq-productions-api
- baseURL: https://io.uitdatabank.be
  baseurl_source: declared
  description: The Rewards API from publiq — 5 operation(s) for rewards.
  name: publiq Rewards API
  phrasing_intents:
  - id: get-rewards
    intent: Search rewards
    question: Which rewards can a passholder redeem in a given postal code?
  - id: post-rewards
    intent: Create a reward
    question: How do I add a new reward for passholders?
  - id: get-rewards-id
    intent: Get a reward
    question: What are the details of a specific reward?
  - id: put-rewards-id
    intent: Update a reward
    question: How do I change the title or description of an existing reward?
  - id: get-rewards-id-redeem-status
    intent: Check a reward's redeem status for a passholder
    question: Has a particular passholder already redeemed a reward?
  - id: post-rewards-redeemed
    intent: Redeem a reward
    question: How does a passholder redeem a reward?
  - id: get-rewards-redeemed
    intent: List a passholder's redeemed rewards
    question: Which rewards has a passholder redeemed?
  - id: delete-rewards-redeemed-redeemedRewardId
    intent: Cancel a redeemed reward
    question: Can I cancel a reward redemption that was made by mistake?
  phrasing_ops: 8
  slug: publiq-rewards-api
- baseURL: https://io.uitdatabank.be
  baseurl_source: declared
  description: The Schools API from publiq — 1 operation(s) for schools.
  name: publiq Schools API
  phrasing_intents:
  - id: get-passholders-school
    intent: Get a passholder's school
    question: Which school is a passholder registered with?
  - id: put-passholders-school
    intent: Set a passholder's school
    question: How do I register a student with a school?
  - id: delete-passholders-school
    intent: Remove a passholder's school
    question: How do I unlink a student from their school?
  phrasing_ops: 3
  slug: publiq-schools-api
- baseURL: https://io.uitdatabank.be
  baseurl_source: declared
  description: The SocialTariffValidation API from publiq — 3 operation(s) for socialtariffvalidation.
  name: publiq Social Tariff Validation API
  phrasing_intents:
  - id: get-social-tariff-validation-start
    intent: Start social tariff validation authentication
    question: How do I authenticate a user for social tariff validation?
  - id: post-social-tariff-validation-token
    intent: Exchange the validation code for a token
    question: How do I get a social tariff validation token from the code I received?
  - id: get-social-tariff-validation
    intent: Get social tariff validation status
    question: Is the user's social tariff status valid?
  phrasing_ops: 3
  slug: publiq-socialtariffvalidation-api
- baseURL: https://io.uitdatabank.be
  baseurl_source: declared
  conformant_ops: 2
  description: The Taxonomy API from publiq — 2 operation(s) for taxonomy.
  name: publiq Taxonomy API
  phrasing_intents:
  - id: get-regions
    intent: List Flemish and Brussels regions
    question: Which regions and municipalities are available in Flanders and Brussels?
  - id: get-education-levels
    intent: List education levels for Cultuurkuur
    question: What education levels are used on Cultuurkuur?
  phrasing_ops: 2
  slug: publiq-taxonomy-api
- baseURL: https://io.uitdatabank.be
  baseurl_source: declared
  conformant_ops: 1
  description: The Terms API from publiq — 1 operation(s) for terms.
  name: publiq Terms API
  phrasing_intents:
  - id: get-terms
    intent: List taxonomy terms
    question: What event types and themes are available for tagging events?
  phrasing_ops: 1
  slug: publiq-terms-api
- baseURL: https://io.uitdatabank.be
  baseurl_source: declared
  description: The Ticket sales API from publiq — 4 operation(s) for ticket sales.
  name: publiq Ticket sales API
  phrasing_intents:
  - id: get-tariffs
    intent: Get UiTPAS tariffs for a passholder
    question: What discount does a specific passholder get for an event ticket?
  - id: get-tariffs-static
    intent: Get static UiTPAS tariffs for an event
    question: What UiTPAS discount is available for an event before the passholder is known?
  - id: post-ticket-sales
    intent: Register a discounted ticket sale
    question: How do I register a discounted ticket sale for a passholder?
  - id: get-ticket-sales
    intent: List ticket sales for an event
    question: Which UiTPAS tickets have been sold for an event?
  - id: delete-ticket-sales
    intent: Cancel a UiTPAS ticket sale
    question: How do I cancel a ticket sale registration?
  phrasing_ops: 5
  slug: publiq-ticket-sales-api
- baseURL: https://io.uitdatabank.be
  baseurl_source: declared
  description: The UiTiD API from publiq — 1 operation(s) for uitid.
  name: publiq UI Ti D API
  phrasing_intents:
  - id: get-uitid-email
    intent: Check an email address for UiTiD registration
    question: Is this email address already linked to a UiTPAS pass?
  phrasing_ops: 1
  slug: publiq-uitid-api
- baseURL: https://io.uitdatabank.be
  baseurl_source: declared
  description: The Users API from publiq — 3 operation(s) for users.
  name: publiq Users API
  phrasing_intents:
  - id: user-get
    intent: Get the current user
    question: Who am I logged in as?
  - id: users-userId-get
    intent: Get a user by ID
    question: How do I look up a user when I know their user ID?
  - id: users-email-get
    intent: Get a user by email
    question: Can I find a user by their email address?
  phrasing_ops: 3
  slug: publiq-users-api
- baseURL: https://io.uitdatabank.be
  baseurl_source: declared
  description: The Visits API from publiq — 1 operation(s) for visits.
  name: publiq Visits API
  phrasing_intents:
  - id: post-visits
    intent: Register a visit for a passholder
    question: How do I register a visit for a passholder at my museum?
  phrasing_ops: 1
  slug: publiq-visits-api
- baseURL: https://io.uitdatabank.be
  baseurl_source: declared
  description: The Vouchers API from publiq — 1 operation(s) for vouchers.
  name: publiq Vouchers API
  phrasing_intents:
  - id: post-voucher-lists
    intent: Generate a list of vouchers
    question: How do I generate a batch of vouchers for my partner account?
  phrasing_ops: 1
  slug: publiq-vouchers-api
- baseURL: https://io.uitdatabank.be
  baseurl_source: declared
  description: The Check Ins API from publiq — 3 operation(s) for check ins.
  name: publiq Check Ins API
  phrasing_intents:
  - id: post-checkins
    intent: Check in a passholder
    question: How do I check a passholder into an event?
  - id: get-checkins
    intent: Search check-ins
    question: Has a particular passholder checked in to an event?
  - id: delete-checkins-checkinId
    intent: Delete a check-in
    question: Can I undo a check-in?
  - id: get-checkin-status
    intent: Check a passholder's check-in status
    question: Has a passholder already checked in to an event?
  phrasing_ops: 4
  slug: publiq-check-ins-api
artifact_total: 84
common:
- group: other
  href: https://artifacts.apis.io/publiq/capabilities/publiq-capability-edges.yml
  title: publiq Business Capability Map
  type: CapabilityMap
  url: capabilities/publiq-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/publiq/agentic-access/publiq-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/publiq-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/publiq/plans/publiq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/publiq-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/publiq/rules/publiq-rules.yml
  title: ''
  type: Spectral
  url: rules/publiq-rules.yml
- group: design
  href: https://artifacts.apis.io/publiq/rules/publiq-apidocs-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/publiq-apidocs-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/publiq/json-ld/publiq-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/publiq-context.jsonld
- group: design
  href: https://artifacts.apis.io/publiq/vocabulary/publiq-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/publiq-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/publiq/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/publiq/data-model/publiq-data-model.yml
  title: ''
  type: DataModel
  url: data-model/publiq-data-model.yml
- group: design
  href: https://artifacts.apis.io/publiq/components/publiq-components.yml
  title: ''
  type: Components
  url: components/publiq-components.yml
- group: operate
  href: https://artifacts.apis.io/publiq/changelog/publiq-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/publiq-changelog.yml
- group: design
  href: https://artifacts.apis.io/publiq/conventions/publiq-conventions.yml
  title: ''
  type: Conventions
  url: conventions/publiq-conventions.yml
- group: start
  href: https://artifacts.apis.io/publiq/sandbox/publiq-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/publiq-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/publiq/lifecycle/publiq-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/publiq-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/publiq/lifecycle/publiq-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/publiq-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/publiq/errors/publiq-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/publiq-problem-types.yml
- group: design
  href: https://artifacts.apis.io/publiq/conformance/publiq-conformance.yml
  title: ''
  type: Conformance
  url: conformance/publiq-conformance.yml
- group: other
  href: https://artifacts.apis.io/publiq/overlays/publiq-museumpassmusees-partner-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/publiq-museumpassmusees-partner-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/publiq/well-known/publiq-search-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/publiq-search-security.txt
- group: auth
  href: https://artifacts.apis.io/publiq/well-known/publiq-platform-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/publiq-platform-security.txt
- group: auth
  href: https://artifacts.apis.io/publiq/well-known/publiq-partner-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/publiq-partner-api-security.txt
- group: auth
  href: https://artifacts.apis.io/publiq/well-known/publiq-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/publiq-io-security.txt
- group: auth
  href: https://artifacts.apis.io/publiq/well-known/publiq-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/publiq-api-security.txt
- group: agent
  href: https://artifacts.apis.io/publiq/well-known/publiq-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/publiq-well-known.yml
- group: other
  href: https://artifacts.apis.io/publiq/hosts/publiq-hosts.yml
  title: ''
  type: Hosts
  url: hosts/publiq-hosts.yml
- group: other
  href: https://artifacts.apis.io/publiq/vendors/publiq-vendors.yml
  title: ''
  type: Vendors
  url: vendors/publiq-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.publiq.be/#getting-started
- group: auth
  href: https://artifacts.apis.io/publiq/scopes/publiq-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/publiq-scopes.yml
- group: auth
  href: https://artifacts.apis.io/publiq/authentication/publiq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/publiq-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.publiq.be/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://platform.publiq.be/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.publiq.be/
- group: auth
  title: ''
  type: Authentication
  url: https://docs.publiq.be/docs/authentication/methods/overview
- group: operate
  title: ''
  type: Support
  url: https://helpdesk.publiq.be/hc/nl
- group: operate
  title: ''
  type: StatusPage
  url: https://status.publiq.be/
- group: company
  title: ''
  type: Blog
  url: https://www.publiq.be/nl/nieuws
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cultuurnet
- group: commercial
  title: ''
  type: Pricing
  url: https://www.publiq.be/nl/projecten/publiq-platform/prijzen
- group: start
  title: ''
  type: SignUp
  url: https://platform.publiq.be/
- group: start
  title: ''
  type: Login
  url: https://platform.publiq.be/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.publiq.be/projecten/publiq-platform/gebruiksvoorwaarden
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.publiq.be/nl/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.publiq.be/projecten/publiq-platform/responsible-disclosure-policy
- group: operate
  title: ''
  type: Contact
  url: https://www.publiq.be/nl/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/publiq-vzw/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCKeWkGEBy9Kc6pQ2GOfF_Ug
- group: auth
  href: https://artifacts.apis.io/publiq/security/publiq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/publiq-domain-security.yml
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/cultuurnet/apidocs/blob/253bb51def286cc4c19066c0724525ab997aee60/.spectral.json
- group: commercial
  href: https://artifacts.apis.io/publiq/terms/publiq-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/publiq-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/publiq/privacy/publiq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/publiq-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/publiq/eligibility/publiq-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/publiq-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/publiq/data-license/publiq-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/publiq-data-license.yml
created: '2026-10-09'
description: publiq vzw is a Belgian (Flemish) non-profit organisation that stimulates active participation in culture, sport and leisure by making event and activity information accessible. It runs products such as UiTdatabank (the Flemish database of cultural and leisure events), UiTPAS (a leisure discount and savings pass) and museumPASSmusées, and offers the publiq platform through which developers register integrations and receive client credentials for its APIs, including the UiTdatabank Entry API and Search API, the UiTPAS API and the museumPASSmusées API, plus plug-and-play widgets. Documentation, OpenAPI files and Postman collections are published on docs.publiq.be.
finops:
- has_sources: true
  method: derived
  name: publiq Finops
  primary_unit: subscription
  service_category: ''
  slug: publiq-finops
  template: false
image: https://www.publiq.be/img/svg/logo-white.svg
json_schemas:
- name: AssociationMembership
  property_count: 5
  slug: publiq-association-membership
- name: AssociationsPaginatedResponse
  property_count: 2
  slug: publiq-associations-paginated-response
- name: Card
  property_count: 5
  slug: publiq-card
- name: CardSystemCitySettings
  property_count: 3
  slug: publiq-card-system-city-settings
- name: CardSystemMembership
  property_count: 5
  slug: publiq-card-system-membership
- name: CardSystem
  property_count: 9
  slug: publiq-card-system
- name: CardSystemSocialTariffSettings
  property_count: 2
  slug: publiq-card-system-social-tariff-settings
- name: CardSystemsPaginatedCollection
  property_count: 2
  slug: publiq-card-systems-paginated-collection
- name: facet
  property_count: 3
  slug: publiq-common-facet
- name: DownloadLinkResponse
  property_count: 1
  slug: publiq-download-link-response
- name: EventCardSystem
  property_count: 4
  slug: publiq-event-card-system
- name: EventSettings
  property_count: 4
  slug: publiq-event-settings
- name: Grouppass
  property_count: 10
  slug: publiq-grouppass
- name: KioskDeviceCheckinRequest
  property_count: 1
  slug: publiq-kiosk-device-checkin-request
- name: KioskDeviceCheckinResponse
  property_count: 2
  slug: publiq-kiosk-device-checkin-response
- name: KioskDeviceEventRequest
  property_count: 1
  slug: publiq-kiosk-device-event-request
- name: KioskDeviceEvent
  property_count: 3
  slug: publiq-kiosk-device-event
- name: KioskDevice
  property_count: 7
  slug: publiq-kiosk-device
- name: KioskDeviceSetup
  property_count: 2
  slug: publiq-kiosk-device-setup
- name: KioskPass
  property_count: 1
  slug: publiq-kiosk-pass
- name: KiosksPaginatedCollection
  property_count: 2
  slug: publiq-kiosks-paginated-collection
- name: MembershipPrice
  property_count: 3
  slug: publiq-membership-price
- name: Order
  property_count: 11
  slug: publiq-order
- name: OrganizerPermissions
  property_count: 4
  slug: publiq-organizer-permissions
- name: Organizer
  property_count: 5
  slug: publiq-organizer
- name: Pass
  property_count: 9
  slug: publiq-pass
- name: Passholder
  property_count: 29
  slug: publiq-passholder
- name: ReportPeriod
  property_count: 2
  slug: publiq-report-period
- name: Report
  property_count: 5
  slug: publiq-report
- name: Reward
  property_count: 25
  slug: publiq-reward
- name: SocialTariffValidation
  property_count: 2
  slug: publiq-social-tariff-validation
- name: SocialTariffValidationTokenRequest
  property_count: 2
  slug: publiq-social-tariff-validation-token-request
- name: SocialTariffValidationTokenResponse
  property_count: 1
  slug: publiq-social-tariff-validation-token-response
- name: VoucherList
  property_count: 2
  slug: publiq-voucher-list
jsonld:
- class_count: 69
  name: Publiq Context
  property_count: 158
  slug: publiq-context
layout: provider
modified: '2026-10-09'
name: publiq
nav: Providers
network: true
overview: 'publiq publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Associations API, Card Systems API, Cards API, and 30 more. Tagged areas include Company, Culture, Event, Leisure, and Belgium.


  The publiq catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  publiq''s developer surface includes changelog, sandbox, getting-started guide, authentication, documentation, support, engineering blog, and 45 more developer resources.'
plans:
- name: publiq Plans Pricing
  plan_count: 2
  slug: publiq-plans-pricing
- name: publiq Price Estimates
  plan_count: 0
  slug: publiq-price-estimates
random_paper: 13
rate_limits:
- limit_count: 0
  name: publiq Rate Limits
  slug: publiq-rate-limits
rules:
- authorship: provider
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: publiq — apidocs rules
  rule_count: 25
  severity_counts:
    error: 14
    hint: 0
    info: 0
    warn: 11
  slug: publiq-apidocs-spectral-rules
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: publiq API Rules
  rule_count: 16
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 5
  slug: publiq-rules
scopes:
- name: publiq Scopes
  scope_count: 4
  slug: publiq-scopes
  summary_line: 4 scopes
score:
  band: exemplar
  composite: 74.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.36
      facet: regulatory
      mean: 13.3
      score: 35.7
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 68.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.2
  coverage:
    artifact_dirs: 42
    catalog_earned: 90.3
    catalog_earned_first_party: 26.0
    catalog_gap: 24.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 76.5
    contract_quality: 75.6
    developer_ergonomics: 51.7
    discoverability: 82.1
    operational_transparency: 54.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - belgium
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 74.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 33
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/publiq/publiq-2026-10-11T112927.png
security:
- kind: authentication
  name: publiq Authentication
  slug: publiq-authentication
  summary_line: apiKey/oauth2/openIdConnect · 4 schemes
- kind: domain-security
  name: publiq Domain Security
  slug: publiq-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 6
skills:
- name: check-in-a-uitpas-passholder
  slug: publiq-check-in-a-uitpas-passholder
  url: https://artifacts.apis.io/publiq/skills/publiq-check-in-a-uitpas-passholder.md
- name: create-and-publish-an-event
  slug: publiq-create-and-publish-an-event
  url: https://artifacts.apis.io/publiq/skills/publiq-create-and-publish-an-event.md
- name: redeem-a-uitpas-reward
  slug: publiq-redeem-a-uitpas-reward
  url: https://artifacts.apis.io/publiq/skills/publiq-redeem-a-uitpas-reward.md
- name: register-a-museum-visit
  slug: publiq-register-a-museum-visit
  url: https://artifacts.apis.io/publiq/skills/publiq-register-a-museum-visit.md
- name: register-a-uitpas-ticket-sale
  slug: publiq-register-a-uitpas-ticket-sale
  url: https://artifacts.apis.io/publiq/skills/publiq-register-a-uitpas-ticket-sale.md
- name: search-uitdatabank-events
  slug: publiq-search-uitdatabank-events
  url: https://artifacts.apis.io/publiq/skills/publiq-search-uitdatabank-events.md
slug: publiq
tags:
- Company
- Culture
- Event
- Leisure
- Belgium
- Non-Profit
- Open Data
- Loyalty Programs
website: https://www.publiq.be/
---
