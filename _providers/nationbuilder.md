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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 108
  human_in_the_loop: 0
  name: NationBuilder Agentic Access
  operation_count: 190
  slug: nationbuilder-agentic-access
  summary_line: 190 operations · 108 acting
api_count: 1
apis:
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: This endpoint is used to get information about deferred or asynchronous processes returned by other endpoints such as adding and removing signups from a list or tagging and untagging signups from a li
  name: NationBuilder Async Processes API
  phrasing_intents:
  - id: showAsyncProcess
    intent: Check an asynchronous process
    question: Has my long-running async process finished?
  phrasing_ops: 1
  slug: nationbuilder-async-processes-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: AutomationEnrollments link signups to automations. Every AutomationEnrollment belongs to a single Signup and a single Automation. Further information on how signups are enrolled in automations is avai
  name: NationBuilder Automation Enrollments API
  phrasing_intents:
  - id: createAutomationEnrollments
    intent: Enroll a person in an automation
    question: How do I add a supporter to an automation?
  - id: listAutomationEnrollments
    intent: List automation enrollments
    question: Which people are enrolled in my automations?
  - id: showAutomationEnrollments
    intent: Get an automation enrollment
    question: What does a specific automation enrollment contain?
  - id: deleteAutomationEnrollments
    intent: Delete an automation enrollment
    question: How do I remove a supporter from an automation?
  phrasing_ops: 4
  slug: nationbuilder-automation-enrollments-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Automations represent workflows where chains of actions and reactions can be created within a nation. Signups can be enrolled in an automation and are represented via the AutomationEnrollments resourc
  name: NationBuilder Automations API
  phrasing_intents:
  - id: listAutomations
    intent: List all automations
    question: Which automations are set up in my nation?
  - id: createAutomation
    intent: Create an automation
    question: How do I set up a new automation?
  - id: showAutomations
    intent: Get one automation
    question: What are the settings of a specific automation?
  - id: updateAutomation
    intent: Update an existing automation
    question: How do I change an automation's settings?
  - id: archiveAutomation
    intent: Archive an automation
    question: How do I archive an automation I no longer use?
  phrasing_ops: 5
  slug: nationbuilder-automations-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Ballots are a record of an election and how a person voted for said election. Each ballot is associated with a voter and an election and contains information such as when the ballot was cast, the part
  name: NationBuilder Ballots API
  phrasing_intents:
  - id: createBallot
    intent: Create a ballot
    question: How do I create a new ballot for a campaign?
  - id: listBallots
    intent: List ballots in a nation
    question: What ballots have been created in my nation?
  - id: showBallot
    intent: Get a ballot
    question: How do I view one ballot's details?
  - id: updateBallot
    intent: Update a ballot
    question: How do I change an existing ballot?
  - id: deleteBallot
    intent: Delete a ballot
    question: How do I permanently remove a ballot?
  phrasing_ops: 5
  slug: nationbuilder-ballots-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Broadcasters are the voices who speak publicly on behalf of your nation. All external communications are organized around broadcasters.
  name: NationBuilder Broadcasters API
  phrasing_intents:
  - id: listBroadcasters
    intent: List broadcasters
    question: Which broadcasters are set up in my nation?
  - id: showBroadcaster
    intent: Get a broadcaster
    question: What are the details of one broadcaster?
  phrasing_ops: 2
  slug: nationbuilder-broadcasters-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Contacts are logged interactions between people in your nation. More information about contacts and the fields found in the UI and API interfaces can be found [here](https://support.nationbuilder.com/
  name: NationBuilder Contacts API
  phrasing_intents:
  - id: createContacts
    intent: Create a contact
    question: How do I add a new person to my nation's contact list?
  - id: listContacts
    intent: List contacts in a nation
    question: How do I get the full list of contacts in my nation?
  - id: showContacts
    intent: Get a contact
    question: What are the details of one contact in my nation?
  - id: updateContacts
    intent: Update a contact
    question: How do I change an existing contact's details?
  - id: deleteContacts
    intent: Delete a contact
    question: How do I permanently remove a contact from my nation?
  phrasing_ops: 5
  slug: nationbuilder-contacts-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Custom fields are available for Signups and Donations. See [here](https://support.nationbuilder.com/en/articles/2340612-introduction-to-custom-fields) for more information.
  name: NationBuilder Custom Fields API
  phrasing_intents:
  - id: listCustomFields
    intent: List custom fields
    question: What custom fields have been set up in my nation?
  - id: showCustomField
    intent: Get a custom field
    question: How do I look up one custom field by its ID?
  phrasing_ops: 2
  slug: nationbuilder-custom-fields-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Tracking codes are used to identify where a financial transaction came from. Users give the tracking code a custom name/slug and use the code to track where a donation was made. Read more about them [
  name: NationBuilder Donation Tracking Codes API
  phrasing_intents:
  - id: createDonationTrackingCode
    intent: Create a donation tracking code
    question: How do I add a tracking code for a fundraising campaign?
  - id: listDonationTrackingCodes
    intent: List donation tracking codes
    question: What tracking codes are set up for campaign donations?
  - id: showDonationTrackingCode
    intent: Get a donation tracking code
    question: What are the details of one donation tracking code?
  - id: updateDonationTrackingCode
    intent: Update a donation tracking code
    question: Can I change the name or settings of an existing tracking code?
  - id: deleteDonationTrackingCode
    intent: Delete a donation tracking code
    question: How do I remove a tracking code I no longer use?
  phrasing_ops: 5
  slug: nationbuilder-donation-tracking-codes-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Currently we allow you to record existing donation transactions via API V2. These transactions will not be backed by any kind of financial transaction. See the [docs](https://support.nationbuilder.com
  name: NationBuilder Donations API
  phrasing_intents:
  - id: createDonation
    intent: Record a donation
    question: How do I record a donation from a supporter?
  - id: listDonations
    intent: List donations
    question: What donations have been made to our campaign?
  - id: showDonation
    intent: Get a donation
    question: What amount was a particular donation?
  - id: updateDonation
    intent: Update a donation
    question: Can I change the amount of an existing donation?
  - id: deleteDonation
    intent: Delete a donation
    question: Can I permanently remove a donation?
  phrasing_ops: 5
  slug: nationbuilder-donations-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Elections are available on nations with voter features enabled. See more information about election functionality [here](https://support.nationbuilder.com/en/articles/2362732-set-up-your-election)
  name: NationBuilder Elections API
  phrasing_intents:
  - id: createElection
    intent: Create an election
    question: How do I add a new election to my nation?
  - id: listElections
    intent: List elections
    question: Which elections are set up in my nation?
  - id: showElection
    intent: Get an election
    question: What are the details of a specific election?
  - id: updateElection
    intent: Update an election
    question: Can I change an election's details after it's created?
  - id: deleteElection
    intent: Delete an election
    question: How do I permanently remove an election?
  phrasing_ops: 5
  slug: nationbuilder-elections-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: This resource is for creating, reading, updating, and deleting Event RSVPs. When creating event RSVPs, the rsvp must be given signup data, either by passing a first name, last name, and email or phone
  name: NationBuilder Event Rsvps API
  phrasing_intents:
  - id: createEventRsvp
    intent: RSVP a person to an event
    question: How do I add a new attendee to an event?
  - id: listEventRsvps
    intent: List event RSVPs
    question: Who has RSVP'd to an event in my nation?
  - id: showEventRsvp
    intent: Get an event RSVP
    question: What are the details of one event RSVP?
  - id: updateEventRsvp
    intent: Update an event RSVP
    question: Can I change an existing event RSVP?
  - id: deleteEventRsvp
    intent: Remove an event RSVP
    question: How do I remove someone from an event RSVP?
  phrasing_ops: 5
  slug: nationbuilder-event-rsvps-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: This resource is for creating, reading, updating, and deleting ticket levels for events. manage the ticket levels available for the events. Ticket levels and their prices are displayed on public event
  name: NationBuilder Event Ticket Levels API
  phrasing_intents:
  - id: createEventTicketLevel
    intent: Create an event ticket level
    question: How do I add a new ticket level to an event?
  - id: listEventTicketLevels
    intent: List event ticket levels in the nation
    question: What ticket levels are available across all my events?
  - id: showEventTicketLevel
    intent: Get an event ticket level
    question: How do I look up one ticket level by ID?
  - id: updateEventTicketLevel
    intent: Update an event ticket level
    question: How do I change the price or limit of an existing ticket level?
  - id: deleteEventTicketLevel
    intent: Delete an event ticket level
    question: How do I permanently remove a ticket level?
  phrasing_ops: 5
  slug: nationbuilder-event-ticket-levels-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Resource used for managing event data associated with event pages. More details on events within NationBuilder can be found [here](https://support.nationbuilder.com/en/articles/2319673-setting-up-an-e
  name: NationBuilder Events API
  phrasing_intents:
  - id: createEvent
    intent: Create an event
    question: How do I create a new event with a start time?
  - id: listEvents
    intent: List events in a nation
    question: What events have been scheduled in our nation?
  - id: showEvent
    intent: Get an event
    question: What are the details of a specific event?
  - id: updateEvent
    intent: Update an event
    question: How do I change an existing event's details?
  - id: deleteEvent
    intent: Delete an event
    question: How do I permanently remove an event?
  phrasing_ops: 5
  slug: nationbuilder-events-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: All kinds of data can be imported into a nation, when this happens we create an import resource as a record of the imported data. Each import has a type attribute defining the kind of data being impor
  name: NationBuilder Imports API
  phrasing_intents:
  - id: listImports
    intent: List data imports into a nation
    question: Which data imports have run in my nation?
  - id: showImport
    intent: Get one data import
    question: What happened with a specific import?
  phrasing_ops: 2
  slug: nationbuilder-imports-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Lists are collections of signups. Often created from filters they are useful for grouping signups together by common attributes. They can be used to perform batch updates on signups or as a list of re
  name: NationBuilder Lists API
  phrasing_intents:
  - id: createList
    intent: Create a sign-up list
    question: How do I create a new sign-up list?
  - id: listLists
    intent: List all sign-up lists
    question: What sign-up lists exist in my nation?
  - id: showList
    intent: Get a sign-up list
    question: How do I see the details of one sign-up list?
  - id: updateList
    intent: Update a sign-up list
    question: Can I rename or re-describe an existing list?
  - id: deleteList
    intent: Delete a sign-up list
    question: How do I permanently remove a sign-up list?
  - id: addSignups
    intent: Add signups to a list
    question: How do I add sign-up IDs to a list?
  - id: removeSignups
    intent: Remove signups from a list
    question: How do I take sign-up IDs off a list?
  - id: listSignupListings
    intent: List signups on a list
    question: Who is on a particular sign-up list?
  phrasing_ops: 10
  slug: nationbuilder-lists-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: 'Referred to as email blasts, mailings send bulk emails to a group of signups at once. Mailings belong to and are sent via a broadcaster. The recipients of a mailing can be selected by lists, filters, '
  name: NationBuilder Mailings API
  phrasing_intents:
  - id: listMailings
    intent: List all email mailings
    question: What email mailings have I sent out in NationBuilder?
  - id: showMailing
    intent: Get one email mailing
    question: How do I see the details of a single mailing?
  phrasing_ops: 2
  slug: nationbuilder-mailings-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Membership types are used to identify memberships assigned to signups. A membership type has many memberships which are assigned a single signup. The only required attribute for the membership type is
  name: NationBuilder Membership Types API
  phrasing_intents:
  - id: createMembershipType
    intent: Create a membership type
    question: How do I add a new membership type for donors?
  - id: listMembershipTypes
    intent: List membership types
    question: What membership types are set up in my nation?
  - id: showMembershipType
    intent: Get a membership type
    question: What are the details of one membership type?
  - id: updateMembershipType
    intent: Update a membership type
    question: Can I change an existing membership type?
  - id: deleteMembershipType
    intent: Delete a membership type
    question: How do I remove a membership type?
  phrasing_ops: 5
  slug: nationbuilder-membership-types-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: 'A membership is a way to organize supporters and provide additional benefits based on actions they''ve taken or money donated. More information about memberships and the fields found in the UI and API '
  name: NationBuilder Memberships API
  phrasing_intents:
  - id: createMembership
    intent: Create a membership
    question: How do I add a new membership for a supporter?
  - id: listMemberships
    intent: List memberships
    question: Which memberships exist in my nation?
  - id: showMembership
    intent: Get a membership
    question: What does one membership record contain?
  - id: updateMembership
    intent: Update a membership
    question: Can I change the membership type or price of an existing membership?
  - id: deleteMembership
    intent: Delete a membership
    question: How do I permanently remove a membership?
  phrasing_ops: 5
  slug: nationbuilder-memberships-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Pages are published on your site. Each page type offers different features, you can view them [here](https://support.nationbuilder.com/en/articles/2319593-types-of-nationbuilder-pages).
  name: NationBuilder Pages API
  phrasing_intents:
  - id: createPage
    intent: Create a page
    question: How do I add a new page to my nation's site?
  - id: listPages
    intent: List all pages in a nation
    question: What pages exist on my nation's site?
  - id: showPage
    intent: Get a page by ID
    question: How do I view one page's details?
  - id: updatePage
    intent: Update an existing page
    question: How do I edit an existing page?
  - id: deletePage
    intent: Delete a page
    question: How do I permanently remove a page?
  phrasing_ops: 5
  slug: nationbuilder-pages-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Documents a signup's step along a path journey.
  name: NationBuilder Path Histories API
  phrasing_intents:
  - id: listPathHistories
    intent: List path histories
    question: How do I see every path history in a nation?
  - id: showPathHistory
    intent: Get one path history
    question: How do I look up a single path history by ID?
  phrasing_ops: 2
  slug: nationbuilder-path-histories-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Documents the status change of a path journey.
  name: NationBuilder Path Journey Status Changes API
  phrasing_intents:
  - id: createPathJourneyStatusChange
    intent: Record a path journey status change
    question: How do I log that a supporter moved to the next step of a path?
  - id: listPathJourneyStatusChanges
    intent: List path journey status changes
    question: Which people moved through a path in my nation?
  - id: showPathJourneyStatusChange
    intent: Get a path journey status change
    question: What happened in a specific path journey status change?
  - id: updatePathJourneyStatusChange
    intent: Update a path journey status change
    question: Can I correct a path journey status change after creating it?
  - id: deletePathJourneyStatusChange
    intent: Delete a path journey status change
    question: Can I remove a path journey status change I added by mistake?
  phrasing_ops: 5
  slug: nationbuilder-path-journey-status-changes-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Path journeys are the relationship between signups and paths. Further information available [here](https://support.nationbuilder.com/en/articles/3055899-create-paths#create-a-path).
  name: NationBuilder Path Journeys API
  phrasing_intents:
  - id: createPathJourney
    intent: Create a path journey
    question: How do I create a new path journey?
  - id: listPathJourneys
    intent: List path journeys
    question: What path journeys exist in my nation?
  - id: showPathJourney
    intent: Get a path journey
    question: What are the details of one path journey?
  - id: updatePathJourney
    intent: Update a path journey
    question: Can I change an existing path journey?
  - id: abandonPathJourney
    intent: Abandon a path journey
    question: How do I abandon a path journey?
  - id: completePathJourney
    intent: Complete a path journey
    question: How do I mark a path journey as completed?
  - id: reactivatePathJourney
    intent: Reactivate a path journey
    question: Can I bring an abandoned or completed journey back to active?
  - id: voidPathJourney
    intent: Void a path journey
    question: How do I void a path journey so it's excluded from reporting?
  phrasing_ops: 8
  slug: nationbuilder-path-journeys-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Path steps name the positions within a path a signup can be assigned to. Further information available [here](https://support.nationbuilder.com/en/articles/3055899-create-paths#add-steps-to-the-path)
  name: NationBuilder Path Steps API
  phrasing_intents:
  - id: createPathStep
    intent: Create a path step
    question: How do I add a new step to a voter's path?
  - id: listPathSteps
    intent: List all path steps
    question: What steps are on a voter's path?
  - id: showPathStep
    intent: Get a path step
    question: What does one path step contain?
  - id: updatePathStep
    intent: Update a path step
    question: How do I change an existing step on a path?
  - id: deletePathStep
    intent: Delete a path step
    question: How do I permanently remove a step from a path?
  phrasing_ops: 5
  slug: nationbuilder-path-steps-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Paths store information about path journeys and steps. They are related to signups via path journeys. A path can be assigned many path journeys and path steps. Further information available [here](htt
  name: NationBuilder Paths API
  phrasing_intents:
  - id: createPath
    intent: Create a path
    question: How do I create a new path?
  - id: listPaths
    intent: List all paths
    question: What paths exist in my nation?
  - id: showPath
    intent: Get a path
    question: What does a specific path contain?
  - id: updatePath
    intent: Update a path
    question: How do I change an existing path?
  - id: deletePath
    intent: Delete a path
    question: How do I permanently remove a path?
  phrasing_ops: 5
  slug: nationbuilder-paths-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Petition signatures are the relationship between petitions and signups.
  name: NationBuilder Petition Signatures API
  phrasing_intents:
  - id: createPetitionSignature
    intent: Add a petition signature
    question: How do I record a new person's signature on a petition?
  - id: listPetitionSignatures
    intent: List petition signatures
    question: Who has signed a petition in my nation?
  - id: showPetitionSignature
    intent: Get a petition signature
    question: What are the details of one petition signature?
  - id: updatePetitionSignature
    intent: Update a petition signature
    question: Can I correct a typo in an existing petition signature?
  - id: deletePetitionSignature
    intent: Delete a petition signature
    question: How do I remove a fake signature from a petition?
  phrasing_ops: 5
  slug: nationbuilder-petition-signatures-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Petitions are pages on your site that can be signed and shared by your supporters. Learn more about them [here](https://support.nationbuilder.com/en/articles/2327303-create-a-petition).
  name: NationBuilder Petitions API
  phrasing_intents:
  - id: createPetition
    intent: Create a petition
    question: How do I create a new petition?
  - id: listPetitions
    intent: List all petitions
    question: What petitions exist in my nation?
  - id: showPetition
    intent: Get a petition
    question: How do I view one petition?
  - id: updatePetition
    intent: Update a petition
    question: How do I edit an existing petition?
  - id: deletePetition
    intent: Delete a petition
    question: How do I permanently remove a petition?
  phrasing_ops: 5
  slug: nationbuilder-petitions-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Pledges are a promise from a signup to donate to your cause. These are not donations. Further information available [here](https://support.nationbuilder.com/en/articles/2344197-fundraising-with-nation
  name: NationBuilder Pledges API
  phrasing_intents:
  - id: createPledge
    intent: Create a pledge
    question: How do I record a new pledge from a supporter?
  - id: listPledges
    intent: List all pledges
    question: Which people have made a pledge to my campaign?
  - id: showPledge
    intent: Get a pledge
    question: What are the details of one pledge?
  - id: updatePledge
    intent: Update a pledge
    question: Can I change the amount or date of an existing pledge?
  - id: deletePledge
    intent: Delete a pledge
    question: How do I permanently remove a pledge?
  phrasing_ops: 5
  slug: nationbuilder-pledges-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Precincts are districts used by political campaigns. Read more about them [here](https://support.nationbuilder.com/en/articles/2471652-creating-and-viewing-political-precincts).
  name: NationBuilder Precincts API
  phrasing_intents:
  - id: createPrecinct
    intent: Create a precinct
    question: How do I add a new precinct?
  - id: listPrecincts
    intent: List precincts
    question: Which precincts exist in my nation?
  - id: showPrecinct
    intent: Get a precinct
    question: What are the details of one precinct?
  - id: updatePrecinct
    intent: Update a precinct
    question: How do I change an existing precinct?
  - id: deletePrecinct
    intent: Delete a precinct
    question: How do I permanently remove a precinct?
  phrasing_ops: 5
  slug: nationbuilder-precincts-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Valid relationship types are ["affiliate-affiliate", "alum-school", "assistant-assisted", "board_member-organization", "candidate-committee", "chapter-parent", "child-parent", "consultant-organization
  name: NationBuilder Relationships API
  phrasing_intents:
  - id: createRelationship
    intent: Create a relationship between two people
    question: How do I record that two people are related?
  - id: listRelationships
    intent: List relationships between people
    question: Which relationships exist between people in my nation?
  - id: showRelationship
    intent: Get a relationship by ID
    question: How do I look up one relationship by its ID?
  - id: updateRelationship
    intent: Update an existing relationship
    question: How do I change an existing relationship?
  - id: deleteRelationship
    intent: Delete a relationship
    question: How do I permanently remove a relationship?
  phrasing_ops: 5
  slug: nationbuilder-relationships-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Profile information for a signup that can be displayed on a public site page. Read more on public profiles [here](https://support.nationbuilder.com/en/articles/2327657-how-public-profile-pages-work).
  name: NationBuilder Signup Profiles API
  phrasing_intents:
  - id: createSignupProfile
    intent: Create a signup profile
    question: How do I create a signup profile for a supporter?
  - id: listSignupProfiles
    intent: List signup profiles
    question: Which signup profiles exist in my nation?
  - id: showSignupProfile
    intent: Get a signup profile
    question: What are the details of one signup profile?
  - id: updateSignupProfile
    intent: Update a signup profile
    question: How do I change an existing signup profile?
  - id: deleteSignupProfile
    intent: Delete a signup profile
    question: How do I delete a signup profile?
  phrasing_ops: 5
  slug: nationbuilder-signup-profiles-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Signup taggings are the relation between a signup and a tag.
  name: NationBuilder Signup Taggings API
  phrasing_intents:
  - id: createSignupTagging
    intent: Add a tag to a signup
    question: How do I tag a signup with a custom tag?
  - id: listSignupTaggings
    intent: List signup taggings
    question: Which tags have been added to signups across my nation?
  - id: showSignupTagging
    intent: Get one signup tagging
    question: What tag and signup does a specific signup tagging record link?
  - id: deleteSignupTagging
    intent: Remove a tag from a signup
    question: How do I remove a tag from a signup?
  phrasing_ops: 4
  slug: nationbuilder-signup-taggings-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Tags are used to quickly identify signups by certain characteristics. They are related to signups through SignupTaggings. Read more about them [here](https://support.nationbuilder.com/en/articles/2305
  name: NationBuilder Signup Tags API
  phrasing_intents:
  - id: createSignupTag
    intent: Create a signup tag
    question: How do I create a new tag for signups?
  - id: listSignupTags
    intent: List signup tags
    question: What tags have been applied to signups in my nation?
  - id: showSignupTag
    intent: Get a signup tag
    question: What does a particular signup tag contain?
  - id: updateSignupTag
    intent: Update a signup tag
    question: Can I change an existing signup tag?
  - id: deleteSignupTag
    intent: Delete a signup tag
    question: How do I remove a signup tag?
  phrasing_ops: 5
  slug: nationbuilder-signup-tags-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Signups store information about people in your nation. Further information available [here](https://support.nationbuilder.com/en/articles/8810042-how-records-are-added-to-the-people-database).
  name: NationBuilder Signups API
  phrasing_intents:
  - id: createSignup
    intent: Create a signup
    question: How do I add a new signup to my nation?
  - id: listSignups
    intent: List all signups
    question: Who has signed up across my nation?
  - id: meSignup
    intent: Get my own signup
    question: Which signup is my access token linked to?
  - id: pushSignup
    intent: Match and push signup data
    question: Can I match a person by email and update them, or create them if missing?
  - id: showSignup
    intent: Get a signup
    question: How do I look up one signup by ID?
  - id: updateSignup
    intent: Update a signup
    question: How do I change an existing signup?
  - id: deleteSignup
    intent: Delete a signup
    question: How do I permanently remove a signup?
  phrasing_ops: 7
  slug: nationbuilder-signups-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: A site is how supporters interact with your nation. Each site has a theme and many pages that can be drafted and published later to be viewed publicly. Read more about sites [here](https://support.nat
  name: NationBuilder Sites API
  phrasing_intents:
  - id: listSites
    intent: List all sites in a nation
    question: Which sites exist in our nation?
  phrasing_ops: 1
  slug: nationbuilder-sites-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Suggestion boxes are containers for collecting suggestions from your community. They live on website pages, and define the settings, auto-responses, categorization tags, and moderation rules for sugge
  name: NationBuilder Suggestion Boxes API
  phrasing_intents:
  - id: createSuggestionBox
    intent: Create a suggestion box
    question: How do I add a suggestion box to a site?
  - id: listSuggestionBoxes
    intent: List suggestion boxes across all sites
    question: How many suggestion boxes exist across every site?
  - id: showSuggestionBox
    intent: Get a suggestion box
    question: What are the settings of one suggestion box?
  - id: updateSuggestionBox
    intent: Update a suggestion box
    question: How do I make a suggestion box visible or private?
  - id: deleteSuggestionBox
    intent: Delete a suggestion box
    question: How do I permanently delete a suggestion box?
  phrasing_ops: 5
  slug: nationbuilder-suggestion-boxes-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Suggestions are individual ideas or proposals submitted to suggestion boxes on your site. They can be responded to, categorized, and managed by administrators. **Responding to Suggestions:** Responses
  name: NationBuilder Suggestions API
  phrasing_intents:
  - id: createSuggestion
    intent: Submit a suggestion
    question: How do I submit a suggestion from a supporter?
  - id: listSuggestions
    intent: List all suggestions
    question: What suggestions have been submitted across all suggestion boxes?
  - id: showSuggestion
    intent: Get a suggestion
    question: What does a specific suggestion say?
  - id: updateSuggestion
    intent: Update a suggestion
    question: Can I edit the headline of an existing suggestion?
  - id: deleteSuggestion
    intent: Delete a suggestion
    question: How do I permanently remove a suggestion?
  phrasing_ops: 5
  slug: nationbuilder-suggestions-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: The potential answers to a survey question.
  name: NationBuilder Survey Question Possible Responses API
  phrasing_intents:
  - id: createSurveyQuestionPossibleResponse
    intent: Add a possible response to a survey question
    question: How do I add a new answer choice to a survey question?
  - id: listSurveyQuestionPossibleResponses
    intent: List possible responses on survey questions
    question: What answer choices exist for each question on my surveys?
  - id: showSurveyQuestionPossibleResponse
    intent: Get one survey question possible response
    question: What text and settings does a specific survey question possible response have?
  - id: updateSurveyQuestionPossibleResponse
    intent: Update a survey question possible response
    question: Can I change the text of an existing survey answer choice?
  - id: deleteSurveyQuestionPossibleResponse
    intent: Delete a survey question possible response
    question: How do I remove an answer choice from a survey question?
  phrasing_ops: 5
  slug: nationbuilder-survey-question-possible-responses-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: User responses to Survey Questions.
  name: NationBuilder Survey Question Responses API
  phrasing_intents:
  - id: createSurveyQuestionResponse
    intent: Record a survey response
    question: How do I save a survey response from a supporter?
  - id: listSurveyQuestionResponses
    intent: List survey responses
    question: How do I see every survey response people gave in my nation?
  - id: showSurveyQuestionResponse
    intent: Get one survey response
    question: Can I fetch a single survey response by its ID?
  - id: updateSurveyQuestionResponse
    intent: Update a survey response
    question: Can I change an existing survey response?
  - id: deleteSurveyQuestionResponse
    intent: Delete a survey response
    question: How do I permanently remove a survey response?
  phrasing_ops: 5
  slug: nationbuilder-survey-question-responses-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Questions asked within a survey.
  name: NationBuilder Survey Questions API
  phrasing_intents:
  - id: createSurveyQuestion
    intent: Create a survey question
    question: How do I add a new question to a survey?
  - id: listSurveyQuestions
    intent: List survey questions
    question: What survey questions have been asked in my nation?
  - id: showSurveyQuestion
    intent: Get a survey question
    question: What are the details of one survey question?
  - id: updateSurveyQuestion
    intent: Update a survey question
    question: How do I change an existing survey question?
  - id: deleteSurveyQuestion
    intent: Delete a survey question
    question: How do I permanently remove a survey question?
  phrasing_ops: 5
  slug: nationbuilder-survey-questions-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Surveys have questions with possible responses. These questions also have responses from the users.
  name: NationBuilder Surveys API
  phrasing_intents:
  - id: createSurvey
    intent: Create a survey
    question: How do I create a new survey?
  - id: listSurveys
    intent: List surveys
    question: What surveys have been created in my nation?
  - id: showSurvey
    intent: Get a survey
    question: What are the details of one survey?
  - id: updateSurvey
    intent: Update a survey
    question: Can I change the questions or settings of an existing survey?
  - id: deleteSurvey
    intent: Delete a survey
    question: How do I permanently remove a survey?
  phrasing_ops: 5
  slug: nationbuilder-surveys-api
- baseURL: https://{nation-slug}.nationbuilder.com/api/v2
  baseurl_source: declared
  description: Voter records store the ballot history of a single signup.
  name: NationBuilder Voters API
  phrasing_intents:
  - id: createVoter
    intent: Create a voter
    question: How do I add a new voter to my nation?
  - id: listVoters
    intent: List voters in a nation
    question: How do I get the full list of voters in my nation?
  - id: showVoter
    intent: Get a voter
    question: How do I look up one voter by ID?
  - id: updateVoter
    intent: Update a voter
    question: How do I change a voter's address or phone number?
  - id: deleteVoter
    intent: Delete a voter
    question: How do I permanently remove a voter?
  phrasing_ops: 5
  slug: nationbuilder-voters-api
artifact_total: 94
collections:
- collection_type: open
  name: NationBuilder V2 Async Processes API
  slug: open-nationbuilder-async-processes-api
- collection_type: open
  name: NationBuilder V2 Async Processes Automation Enrollments API
  slug: open-nationbuilder-automation-enrollments-api
- collection_type: open
  name: NationBuilder V2 Async Processes Automations API
  slug: open-nationbuilder-automations-api
- collection_type: open
  name: NationBuilder V2 Async Processes Ballots API
  slug: open-nationbuilder-ballots-api
- collection_type: open
  name: NationBuilder V2 Async Processes Broadcasters API
  slug: open-nationbuilder-broadcasters-api
- collection_type: open
  name: NationBuilder V2 Async Processes Contacts API
  slug: open-nationbuilder-contacts-api
- collection_type: open
  name: NationBuilder V2 Async Processes Custom Fields API
  slug: open-nationbuilder-custom-fields-api
- collection_type: open
  name: NationBuilder V2 Async Processes Donation Tracking Codes API
  slug: open-nationbuilder-donation-tracking-codes-api
- collection_type: open
  name: NationBuilder V2 Async Processes Donations API
  slug: open-nationbuilder-donations-api
- collection_type: open
  name: NationBuilder V2 Async Processes Elections API
  slug: open-nationbuilder-elections-api
- collection_type: open
  name: NationBuilder V2 Async Processes Event Rsvps API
  slug: open-nationbuilder-event-rsvps-api
- collection_type: open
  name: NationBuilder V2 Async Processes Event Ticket Levels API
  slug: open-nationbuilder-event-ticket-levels-api
- collection_type: open
  name: NationBuilder V2 Async Processes Events API
  slug: open-nationbuilder-events-api
- collection_type: open
  name: NationBuilder V2 Async Processes Imports API
  slug: open-nationbuilder-imports-api
- collection_type: open
  name: NationBuilder V2 Async Processes Lists API
  slug: open-nationbuilder-lists-api
- collection_type: open
  name: NationBuilder V2 Async Processes Mailings API
  slug: open-nationbuilder-mailings-api
- collection_type: open
  name: NationBuilder V2 Async Processes Membership Types API
  slug: open-nationbuilder-membership-types-api
- collection_type: open
  name: NationBuilder V2 Async Processes Memberships API
  slug: open-nationbuilder-memberships-api
- collection_type: open
  name: NationBuilder V2 Async Processes Pages API
  slug: open-nationbuilder-pages-api
- collection_type: open
  name: NationBuilder V2 Async Processes Path Histories API
  slug: open-nationbuilder-path-histories-api
- collection_type: open
  name: NationBuilder V2 Async Processes Path Journey Status Changes API
  slug: open-nationbuilder-path-journey-status-changes-api
- collection_type: open
  name: NationBuilder V2 Async Processes Path Journeys API
  slug: open-nationbuilder-path-journeys-api
- collection_type: open
  name: NationBuilder V2 Async Processes Path Steps API
  slug: open-nationbuilder-path-steps-api
- collection_type: open
  name: NationBuilder V2 Async Processes Paths API
  slug: open-nationbuilder-paths-api
- collection_type: open
  name: NationBuilder V2 Async Processes Petition Signatures API
  slug: open-nationbuilder-petition-signatures-api
- collection_type: open
  name: NationBuilder V2 Async Processes Petitions API
  slug: open-nationbuilder-petitions-api
- collection_type: open
  name: NationBuilder V2 Async Processes Pledges API
  slug: open-nationbuilder-pledges-api
- collection_type: open
  name: NationBuilder V2 Async Processes Precincts API
  slug: open-nationbuilder-precincts-api
- collection_type: open
  name: NationBuilder V2 Async Processes Relationships API
  slug: open-nationbuilder-relationships-api
- collection_type: open
  name: NationBuilder V2 Async Processes Signup Profiles API
  slug: open-nationbuilder-signup-profiles-api
- collection_type: open
  name: NationBuilder V2 Async Processes Signup Taggings API
  slug: open-nationbuilder-signup-taggings-api
- collection_type: open
  name: NationBuilder V2 Async Processes Signup Tags API
  slug: open-nationbuilder-signup-tags-api
- collection_type: open
  name: NationBuilder V2 Async Processes Signups API
  slug: open-nationbuilder-signups-api
- collection_type: open
  name: NationBuilder V2 Async Processes Sites API
  slug: open-nationbuilder-sites-api
- collection_type: open
  name: NationBuilder V2 Async Processes Suggestion Boxes API
  slug: open-nationbuilder-suggestion-boxes-api
- collection_type: open
  name: NationBuilder V2 Async Processes Suggestions API
  slug: open-nationbuilder-suggestions-api
- collection_type: open
  name: NationBuilder V2 Async Processes Survey Question Possible Responses API
  slug: open-nationbuilder-survey-question-possible-responses-api
- collection_type: open
  name: NationBuilder V2 Async Processes Survey Question Responses API
  slug: open-nationbuilder-survey-question-responses-api
- collection_type: open
  name: NationBuilder V2 Async Processes Survey Questions API
  slug: open-nationbuilder-survey-questions-api
- collection_type: open
  name: NationBuilder V2 Async Processes Surveys API
  slug: open-nationbuilder-surveys-api
- collection_type: open
  name: NationBuilder V2 Async Processes Voters API
  slug: open-nationbuilder-voters-api
common:
- group: commercial
  href: https://artifacts.apis.io/nationbuilder/plans/nationbuilder-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nationbuilder-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/nationbuilder/capabilities/nationbuilder-capability-edges.yml
  title: NationBuilder Business Capability Map
  type: CapabilityMap
  url: capabilities/nationbuilder-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nationbuilder/agentic-access/nationbuilder-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nationbuilder-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://nationbuilder.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://support.nationbuilder.com/en/collections/10408291-api
- group: docs
  title: ''
  type: Documentation
  url: https://support.nationbuilder.com/en/collections/10408291-api
- group: start
  title: ''
  type: GettingStarted
  url: https://support.nationbuilder.com/en/articles/9869274-nationbuilder-api-quickstart-guide
- group: operate
  title: ''
  type: Support
  url: https://support.nationbuilder.com/
- group: company
  title: ''
  type: Blog
  url: https://nationbuilder.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://nationbuilder.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://nationbuilder.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nationbuilder.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nationbuilder.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nationbuilder
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nationbuilder.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.nationbuilder.com/en/articles/2869824-where-can-i-find-out-what-s-new-or-been-updated-fixed-in-nationbuilder
- group: operate
  href: https://artifacts.apis.io/nationbuilder/changelog/nationbuilder-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nationbuilder-changelog.yml
- group: agent
  href: https://artifacts.apis.io/nationbuilder/mcp/nationbuilder-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/nationbuilder-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nationbuilder/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/nationbuilder/overlays/nationbuilder-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nationbuilder-v2-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/nationbuilder/authentication/nationbuilder-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nationbuilder-authentication.yml
- group: design
  href: https://artifacts.apis.io/nationbuilder/conventions/nationbuilder-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nationbuilder-conventions.yml
- group: design
  href: https://artifacts.apis.io/nationbuilder/lifecycle/nationbuilder-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nationbuilder-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/nationbuilder/lifecycle/nationbuilder-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/nationbuilder-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nationbuilder/errors/nationbuilder-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nationbuilder-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nationbuilder/conformance/nationbuilder-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nationbuilder-conformance.yml
- group: build
  href: https://artifacts.apis.io/nationbuilder/packages/nationbuilder-packages.yml
  title: ''
  type: Packages
  url: packages/nationbuilder-packages.yml
- group: design
  href: https://artifacts.apis.io/nationbuilder/data-model/nationbuilder-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nationbuilder-data-model.yml
- group: operate
  href: https://artifacts.apis.io/nationbuilder/rate-limits/nationbuilder-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nationbuilder-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/nationbuilder/llms/nationbuilder-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nationbuilder-llms.txt
- group: auth
  href: https://artifacts.apis.io/nationbuilder/security/nationbuilder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nationbuilder-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/nationbuilder/terms/nationbuilder-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nationbuilder-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nationbuilder/privacy/nationbuilder-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nationbuilder-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nationbuilder/eligibility/nationbuilder-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nationbuilder-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/nationbuilder/data-license/nationbuilder-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nationbuilder-data-license.yml
created: '2026-07-17'
description: 'NationBuilder is a community-engagement and organizing platform for political campaigns, advocacy groups, nonprofits, and membership organizations, pairing a supporter CRM with a website/page builder, email and text messaging, event and petition tools, and integrated fundraising. Its developer surface is a REST API offered in two flavors: the current v2 API, which follows the JSON:API specification and authenticates with OAuth 2.0 (authorization-code with optional PKCE and refresh tokens), and a legacy v1 API that uses per-nation API tokens. The API exposes people/signups, donations, events, petitions, memberships, lists, tags, and related resources so integrators can sync supporter data and automate outreach. NationBuilder is multi-tenant: each nation is reached at its own {nation-slug}.nationbuilder.com host.'
finops:
- has_sources: true
  method: derived
  name: NationBuilder Finops
  primary_unit: add-on
  service_category: ''
  slug: nationbuilder-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nationbuilder.png
layout: provider
modified: '2026-07-20'
name: NationBuilder
nav: Providers
network: true
overview: 'NationBuilder publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 41 APIs, including Async Processes API, Automation Enrollments API, Automations API, and 38 more. Tagged areas include Community Organizing, CRM, Political, Non-Profit, and Fundraising.


  The NationBuilder catalog on APIs.io includes 1 Spectral governance ruleset.


  NationBuilder''s developer surface includes documentation, getting-started guide, support, engineering blog, pricing, signup flow, changelog, and 28 more developer resources.'
plans:
- name: NationBuilder Plans Pricing
  plan_count: 10
  slug: nationbuilder-plans-pricing
- name: NationBuilder Price Estimates
  plan_count: 0
  slug: nationbuilder-price-estimates
random_paper: 32
rate_limits:
- limit_count: 1
  name: NationBuilder Rate Limits
  slug: nationbuilder-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: NationBuilder API Rules
  rule_count: 56
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 7
  slug: nationbuilder-rules
score:
  band: strong
  composite: 62.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.66
  coverage:
    artifact_dirs: 37
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 63.7
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 59.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 62.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 41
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
    score: 0.0
screenshot: https://apis.io/screenshots/nationbuilder/nationbuilder-2026-08-17T124218.png
security:
- kind: authentication
  name: NationBuilder Authentication
  slug: nationbuilder-authentication
  summary_line: oauth2/apiKey · 2 schemes
- kind: domain-security
  name: NationBuilder Domain Security
  slug: nationbuilder-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Create an event and manage RSVPs
  slug: nationbuilder-manage-event
  url: https://artifacts.apis.io/nationbuilder/skills/nationbuilder-manage-event.md
- name: Record a donation for a supporter
  slug: nationbuilder-record-donation
  url: https://artifacts.apis.io/nationbuilder/skills/nationbuilder-record-donation.md
- name: Run a petition and collect signatures
  slug: nationbuilder-run-petition
  url: https://artifacts.apis.io/nationbuilder/skills/nationbuilder-run-petition.md
- name: Sync a supporter into a NationBuilder nation
  slug: nationbuilder-sync-supporter
  url: https://artifacts.apis.io/nationbuilder/skills/nationbuilder-sync-supporter.md
slug: nationbuilder
tags:
- Community Organizing
- CRM
- Political
- Non-Profit
- Fundraising
- Advocacy
- Website Builder
- Event
- Email
- JSON:API
website: https://nationbuilder.com
---
