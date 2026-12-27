---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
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
  score: 18.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 69
  human_in_the_loop: 0
  name: Granicus Agentic Access
  operation_count: 124
  slug: granicus-agentic-access
  summary_line: 124 operations · 69 acting
api_count: 2
apis:
- description: REST API for sending transactional email, SMS and voice messages, managing message templates, keywords, inbound messages and webhooks, published by Granicus as a RAML 0.8 contract (baseUri https://tms
  name: GovDelivery Transactional Messaging Service (TMS) API
  slug: govdelivery-tms-api
- description: API for the govDelivery Communications Cloud, documented by Granicus on its GovDelivery API documentation site ("Resources and Guides for Communications Cloud, TMS, Interactive Text and Reports PRO AP
  name: GovDelivery Communications Cloud API
  slug: govdelivery-communications-cloud-api
- description: 'SOAP web services for the Granicus MediaManager meeting-media platform (User SDK with 98 operations, MediaVault SDK, and the MeetingServer encoder service), published as WSDLs in Granicus'' own GitHub '
  name: Granicus Platform SOAP API
  slug: platform-soap-api
- baseURL: https://webapi.legistar.com
  baseurl_source: declared
  description: The Actions API from Granicus — 3 operation(s) for actions.
  name: Granicus Actions API
  phrasing_intents:
  - id: Actions_GetAll
    intent: List actions in a client database
    question: What actions are defined in a Legistar client database?
  - id: Actions_Post
    intent: Create an action
    question: How do I add a new action to a client database?
  - id: Actions_Get
    intent: Get one action
    question: How do I look up a single action by its ID?
  - id: Actions_Put
    intent: Update an action
    question: How do I rename an existing action?
  - id: Actions_Delete
    intent: Delete an action
    question: How do I remove an action from a client database?
  phrasing_ops: 5
  slug: granicus-actions-api
- baseURL: https://webapi.legistar.com
  baseurl_source: declared
  description: The Bodies API from Granicus — 2 operation(s) for bodies.
  name: Granicus Bodies API
  phrasing_intents:
  - id: Bodies_GetAll
    intent: List all legislative bodies
    question: Which legislative bodies are set up in a client database?
  - id: Bodies_Post
    intent: Add a legislative body
    question: How do I add a new city council or committee to a client database?
  - id: Bodies_Get
    intent: Get one legislative body
    question: What type and contact details does a specific body have?
  - id: Bodies_Put
    intent: Update a legislative body
    question: How do I change the contact email of an existing body?
  - id: Bodies_Delete
    intent: Delete a legislative body
    question: How do I remove a committee that was renamed?
  phrasing_ops: 5
  slug: granicus-bodies-api
- baseURL: https://webapi.legistar.com
  baseurl_source: declared
  description: The BodyTypes API from Granicus — 3 operation(s) for bodytypes.
  name: Granicus Body Types API
  phrasing_intents:
  - id: BodyTypes_GetAll
    intent: List body types for a client
    question: What body types are configured for a city council?
  - id: BodyTypes_Post
    intent: Add a body type
    question: How do I add a new body type like committee or board?
  - id: BodyTypes_Get
    intent: Get one body type
    question: What name and GUID does a specific body type have?
  - id: BodyTypes_Put
    intent: Update a body type
    question: How do I rename an existing body type?
  - id: BodyTypes_Delete
    intent: Delete a body type
    question: How do I remove a body type I no longer use?
  phrasing_ops: 5
  slug: granicus-bodytypes-api
- baseURL: https://webapi.legistar.com
  baseurl_source: declared
  description: The CodeSections API from Granicus — 2 operation(s) for codesections.
  name: Granicus Code Sections API
  phrasing_intents:
  - id: CodeSections_GetAll
    intent: List code sections in a client
    question: What code sections exist in a city's code database?
  - id: CodeSections_Post
    intent: Add a code section
    question: How do I add a new code section to a client database?
  - id: CodeSections_Get
    intent: Get one code section
    question: What is the number and name of a single code section?
  - id: CodeSections_Put
    intent: Update a code section
    question: How do I rename an existing code section?
  - id: CodeSections_Delete
    intent: Delete a code section
    question: How do I remove a code section from a client database?
  phrasing_ops: 5
  slug: granicus-codesections-api
- baseURL: https://webapi.legistar.com
  baseurl_source: declared
  description: The EventItems API from Granicus — 2 operation(s) for eventitems.
  name: Granicus Event Items API
  phrasing_intents:
  - id: EventItems_GetAll
    intent: List an event's agenda items
    question: What agenda items are on a city council meeting?
  - id: EventItems_Post
    intent: Add an agenda item to an event
    question: How do I add a new item to a meeting's agenda?
  - id: EventItems_Get
    intent: Get one agenda item
    question: What does a specific agenda item say?
  - id: EventItems_Put
    intent: Update an agenda item
    question: How do I change the title or action text of an agenda item?
  - id: EventItems_Delete
    intent: Delete an agenda item
    question: How do I remove an item from a meeting's agenda?
  phrasing_ops: 5
  slug: granicus-eventitems-api
- baseURL: https://webapi.legistar.com
  baseurl_source: declared
  description: The Events API from Granicus — 3 operation(s) for events.
  name: Granicus Events API
  phrasing_intents:
  - id: Events_GetAll
    intent: List events for a client
    question: What events are scheduled in a client's database?
  - id: Events_Post
    intent: Add an event
    question: How do I add a new event to a client's database?
  - id: Events_GetEventDatesByBodyId
    intent: List event dates for a body
    question: When are the meetings scheduled for a particular body?
  - id: Events_Get
    intent: Get one event
    question: What are the details of a specific event?
  - id: Events_Put
    intent: Update an event
    question: How do I change the date or location of an existing event?
  - id: Events_Delete
    intent: Delete an event
    question: How do I remove an event from a client's database?
  phrasing_ops: 6
  slug: granicus-events-api
- baseURL: https://webapi.legistar.com
  baseurl_source: declared
  description: The Indexes API from Granicus — 2 operation(s) for indexes.
  name: Granicus Indexes API
  phrasing_intents:
  - id: Indexes_GetAll
    intent: List indexes in a client database
    question: What indexes are defined in a client database?
  - id: Indexes_Post
    intent: Create an index
    question: How do I add a new index to a client database?
  - id: Indexes_Get
    intent: Get one index
    question: What are the details of a single index?
  - id: Indexes_Put
    intent: Update an index
    question: How do I rename an existing index?
  - id: Indexes_Delete
    intent: Delete an index
    question: How do I remove an index from a client database?
  phrasing_ops: 5
  slug: granicus-indexes-api
- baseURL: https://webapi.legistar.com
  baseurl_source: declared
  description: The MatterAttachments API from Granicus — 3 operation(s) for matterattachments.
  name: Granicus Matter Attachments API
  phrasing_intents:
  - id: MatterAttachments_GetAll
    intent: List a matter's attachments
    question: Which documents are posted for a city council matter?
  - id: MatterAttachments_Post
    intent: Add an attachment to a matter
    question: How do I upload a document to a city council matter?
  - id: MatterAttachments_Get
    intent: Get one matter attachment
    question: What are the details of a single attachment on a matter?
  - id: MatterAttachments_Put
    intent: Update a matter attachment
    question: How do I change the description of an attachment on a matter?
  - id: MatterAttachments_Delete
    intent: Delete a matter attachment
    question: How do I remove a document from a city council matter?
  - id: MatterAttachments_GetFile
    intent: Download a matter attachment's file
    question: How do I download the actual file behind a matter attachment?
  phrasing_ops: 6
  slug: granicus-matterattachments-api
- baseURL: https://webapi.legistar.com
  baseurl_source: declared
  description: The MatterCodeSections API from Granicus — 2 operation(s) for mattercodesections.
  name: Granicus Matter Code Sections API
  phrasing_intents:
  - id: MatterCodeSections_GetAll
    intent: List a matter's code sections
    question: Which code sections are attached to a matter?
  - id: MatterCodeSections_Post
    intent: Add a code section to a matter
    question: Can I attach a code section to a matter?
  - id: MatterCodeSections_Get
    intent: Get one matter code section
    question: What code section is attached to a matter?
  - id: MatterCodeSections_Put
    intent: Update a matter code section
    question: Can I rename or renumber a code section on a matter?
  - id: MatterCodeSections_Delete
    intent: Delete a matter code section
    question: How do I remove a code section from a matter?
  phrasing_ops: 5
  slug: granicus-mattercodesections-api
- baseURL: https://webapi.legistar.com
  baseurl_source: declared
  description: The MatterHistories API from Granicus — 2 operation(s) for matterhistories.
  name: Granicus Matter Histories API
  phrasing_intents:
  - id: MatterHistories_GetAll
    intent: List a matter's history records
    question: What happened at each meeting or vote on a matter?
  - id: MatterHistories_Post
    intent: Add a history record to a matter
    question: How do I record a vote or action on a matter?
  - id: MatterHistories_Get
    intent: Get one matter history record
    question: What did a specific history record on a matter say?
  - id: MatterHistories_Put
    intent: Update a matter history record
    question: How do I correct a vote or action recorded on a matter?
  - id: MatterHistories_Delete
    intent: Delete a matter history record
    question: How do I remove a mistaken history record from a matter?
  phrasing_ops: 5
  slug: granicus-matterhistories-api
- baseURL: https://webapi.legistar.com
  baseurl_source: declared
  description: The MatterIndexes API from Granicus — 7 operation(s) for matterindexes.
  name: Granicus Matter Indexes API
  phrasing_intents:
  - id: MatterIndexes_GetAll
    intent: List all matter indexes
    question: Which matter indexes exist in a client database?
  - id: MatterIndexes_Post
    intent: Add a matter index
    question: How do I add a matter index to a matter?
  - id: MatterIndexes_Get
    intent: Get one matter index
    question: How do I look up a single matter index by its ID?
  - id: MatterIndexes_GetAllForIndexID
    intent: List matter indexes for an index
    question: Which matters are attached to a given index?
  - id: MatterIndexes_GetAllForMatter
    intent: List matter indexes for a matter (legacy path)
    question: Can I list all matter indexes for a matter using the older MatterIndexes path?
  - id: getV1ByClientMattersByMatterIdIndexes
    intent: List all indexes on a matter
    question: Which indexes are tagged on a particular legislative matter?
  - id: postV1ByClientMattersByMatterIdIndexes
    intent: Add a matter index to a matter
    question: How do I add a new index to a matter record?
  - id: MatterIndexes_GetByMatterAndId
    intent: Get a matter index on a matter
    question: How do I fetch one matter index attached to a specific matter?
  phrasing_ops: 12
  slug: granicus-matterindexes-api
- baseURL: https://webapi.legistar.com
  baseurl_source: declared
  description: The MatterRelations API from Granicus — 2 operation(s) for matterrelations.
  name: Granicus Matter Relations API
  phrasing_intents:
  - id: MatterRelations_GetAll
    intent: List relations for a matter
    question: Which matters are related to a given matter?
  - id: MatterRelations_Post
    intent: Add a relation to a matter
    question: How do I link another matter to a matter?
  - id: MatterRelations_Get
    intent: Get one matter relation
    question: What does a specific relation on a matter record say?
  - id: MatterRelations_Put
    intent: Update a matter relation
    question: How do I change the flag on an existing relation?
  - id: MatterRelations_Delete
    intent: Delete a matter relation
    question: How do I unlink a relation from a matter?
  phrasing_ops: 5
  slug: granicus-matterrelations-api
- baseURL: https://webapi.legistar.com
  baseurl_source: declared
  description: The MatterRequesters API from Granicus — 1 operation(s) for matterrequesters.
  name: Granicus Matter Requesters API
  phrasing_intents:
  - id: MatterRequesters_GetRequesters
    intent: List matter requesters
    question: Which people can request matters in a client?
  phrasing_ops: 1
  slug: granicus-matterrequesters-api
- baseURL: https://webapi.legistar.com
  baseurl_source: declared
  description: The Matters API from Granicus — 2 operation(s) for matters.
  name: Granicus Matters API
  phrasing_intents:
  - id: Matters_GetAll
    intent: List matters in a client database
    question: What matters are tracked in a city's council database?
  - id: Matters_Post
    intent: Add a matter to a client database
    question: How do I add a new matter to a city council database?
  - id: Matters_Get
    intent: Get one matter
    question: How do I look up a single matter by its ID?
  - id: Matters_Put
    intent: Update a matter
    question: How do I change the status or title of an existing matter?
  - id: Matters_Delete
    intent: Delete a matter
    question: How do I delete a matter from a client database?
  phrasing_ops: 5
  slug: granicus-matters-api
- baseURL: https://webapi.legistar.com
  baseurl_source: declared
  description: The MatterSponsors API from Granicus — 2 operation(s) for mattersponsors.
  name: Granicus Matter Sponsors API
  phrasing_intents:
  - id: MatterSponsors_GetAll
    intent: List sponsors of a matter
    question: Who sponsors a particular city council matter?
  - id: MatterSponsors_Post
    intent: Add a sponsor to a matter
    question: How do I add a sponsor to a city council matter?
  - id: MatterSponsors_Get
    intent: Get one sponsor of a matter
    question: Which body or person sponsors a specific matter?
  - id: MatterSponsors_Put
    intent: Update a matter sponsor
    question: Can I change the name or sequence of a matter sponsor?
  - id: MatterSponsors_Delete
    intent: Remove a sponsor from a matter
    question: How do I drop a sponsor from a city council matter?
  phrasing_ops: 5
  slug: granicus-mattersponsors-api
- baseURL: https://webapi.legistar.com
  baseurl_source: declared
  description: The MatterStatuses API from Granicus — 2 operation(s) for matterstatuses.
  name: Granicus Matter Statuses API
  phrasing_intents:
  - id: MatterStatuses_GetAll
    intent: List matter statuses
    question: What matter statuses are defined for a client?
  - id: MatterStatuses_Post
    intent: Add a matter status
    question: How do I add a new status like Withdrawn to a client's matters?
  - id: MatterStatuses_Get
    intent: Get one matter status
    question: What name and description does a specific matter status have?
  - id: MatterStatuses_Put
    intent: Update a matter status
    question: How do I rename an existing matter status?
  - id: MatterStatuses_Delete
    intent: Delete a matter status
    question: How do I remove a matter status we no longer use?
  phrasing_ops: 5
  slug: granicus-matterstatuses-api
- baseURL: https://webapi.legistar.com
  baseurl_source: declared
  description: The MatterTexts API from Granicus — 3 operation(s) for mattertexts.
  name: Granicus Matter Texts API
  phrasing_intents:
  - id: MatterTexts_Get
    intent: Get one text attached to a matter
    question: How do I read the plain-text version of a document attached to a matter?
  - id: MatterTexts_Put
    intent: Update a matter text
    question: How do I edit the plain text of a document attached to a matter?
  - id: MatterTexts_Delete
    intent: Delete a matter text
    question: How do I remove a document attached to a matter?
  - id: MatterTexts_GetVersions
    intent: List versions of a matter's texts
    question: Which versions of the text on a matter have been saved?
  - id: MatterTexts_Post
    intent: Add a text to a matter
    question: How do I attach a plain-text document to a matter?
  phrasing_ops: 5
  slug: granicus-mattertexts-api
- baseURL: https://webapi.legistar.com
  baseurl_source: declared
  description: The MatterTypes API from Granicus — 2 operation(s) for mattertypes.
  name: Granicus Matter Types API
  phrasing_intents:
  - id: MatterTypes_GetAll
    intent: List matter types for a client
    question: What matter types are defined for a city or county's agenda system?
  - id: MatterTypes_Post
    intent: Add a matter type
    question: How do I add a new matter type to an agenda system?
  - id: MatterTypes_Get
    intent: Get one matter type
    question: What name and description does a single matter type have?
  - id: MatterTypes_Put
    intent: Update a matter type
    question: How do I rename an existing matter type?
  - id: MatterTypes_Delete
    intent: Delete a matter type
    question: How do I remove a matter type from an agenda system?
  phrasing_ops: 5
  slug: granicus-mattertypes-api
- baseURL: https://webapi.legistar.com
  baseurl_source: declared
  description: The OfficeRecords API from Granicus — 4 operation(s) for officerecords.
  name: Granicus Office Records API
  phrasing_intents:
  - id: OfficeRecords_GetAll
    intent: List office records for a client
    question: Which council members hold office records for a client?
  - id: OfficeRecords_Post
    intent: Add an office record
    question: How do I add a new council member's term to the office records?
  - id: OfficeRecords_GetByNameId
    intent: List office records for a person
    question: What offices has a particular person held?
  - id: OfficeRecords_GetByBodyId
    intent: List office records for a body
    question: Which people hold offices on a particular council or board?
  - id: OfficeRecords_Get
    intent: Get one office record
    question: What title and start date does a specific office record have?
  - id: OfficeRecords_Put
    intent: Update an office record
    question: How do I extend an elected official's term?
  - id: OfficeRecords_Delete
    intent: Delete an office record
    question: How do I remove an old office record?
  phrasing_ops: 7
  slug: granicus-officerecords-api
- baseURL: https://webapi.legistar.com
  baseurl_source: declared
  description: The Persons API from Granicus — 2 operation(s) for persons.
  name: Granicus Persons API
  phrasing_intents:
  - id: Persons_GetAll
    intent: List all persons in a client
    question: How do I list every person in a Legistar client?
  - id: Persons_Post
    intent: Add a person
    question: How do I add a new person to a client?
  - id: Persons_Get
    intent: Get one person
    question: How do I look up a single person by ID?
  - id: Persons_Put
    intent: Update a person
    question: How do I change an existing person's email or phone?
  - id: Persons_Delete
    intent: Delete a person
    question: How do I remove a person from a client?
  phrasing_ops: 5
  slug: granicus-persons-api
- baseURL: https://webapi.legistar.com
  baseurl_source: declared
  description: The RollCalls API from Granicus — 3 operation(s) for rollcalls.
  name: Granicus Roll Calls API
  phrasing_intents:
  - id: RollCalls_GetAll
    intent: List roll call votes for an event item
    question: How do I see every vote cast on a particular agenda item?
  - id: RollCalls_Post
    intent: Cast a vote on an event item
    question: How do I record a yes or no vote on an agenda item?
  - id: RollCalls_Get
    intent: Get one roll call item
    question: How do I pull the votes cast on one roll call item?
  - id: RollCalls_Put
    intent: Update a roll call vote
    question: How do I change a vote that was recorded on an event item?
  - id: RollCalls_Delete
    intent: Delete a roll call vote
    question: How do I remove a vote from an event item?
  - id: RollCalls_GetByNameId
    intent: List roll call votes for a person
    question: Which votes has a particular person cast across all events?
  phrasing_ops: 6
  slug: granicus-rollcalls-api
- baseURL: https://webapi.legistar.com
  baseurl_source: declared
  description: The Votes API from Granicus — 3 operation(s) for votes.
  name: Granicus Votes API
  phrasing_intents:
  - id: Votes_GetAll
    intent: List votes on an event item
    question: What votes were cast on a particular agenda item?
  - id: Votes_Post
    intent: Cast a vote on an event item
    question: How do I record a person's vote on an agenda item?
  - id: Votes_Get
    intent: Get one vote on an event item
    question: What did a specific person vote on an agenda item?
  - id: Votes_Put
    intent: Update a vote on an event item
    question: Can I correct a vote already cast on an agenda item?
  - id: Votes_Delete
    intent: Delete a vote on an event item
    question: Can I remove a vote from an agenda item?
  - id: Votes_GetByNameId
    intent: List a person's votes
    question: Which votes has a particular person cast?
  phrasing_ops: 6
  slug: granicus-votes-api
- baseURL: https://webapi.legistar.com
  baseurl_source: declared
  description: The VoteTypes API from Granicus — 2 operation(s) for votetypes.
  name: Granicus Vote Types API
  phrasing_intents:
  - id: VoteTypes_GetAll
    intent: List a client's vote types
    question: What vote types are defined for a city's votes?
  - id: VoteTypes_Post
    intent: Add a vote type
    question: How do I add a new vote type like Aye or Nay?
  - id: VoteTypes_Get
    intent: Get one vote type
    question: What are the details of a single vote type?
  - id: VoteTypes_Put
    intent: Update a vote type
    question: How do I rename an existing vote type?
  - id: VoteTypes_Delete
    intent: Delete a vote type
    question: How do I remove a vote type I no longer use?
  phrasing_ops: 5
  slug: granicus-votetypes-api
artifact_total: 66
common:
- group: other
  href: https://artifacts.apis.io/granicus/capabilities/granicus-capability-edges.yml
  title: Granicus Business Capability Map
  type: CapabilityMap
  url: capabilities/granicus-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/granicus/well-known/granicus-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/granicus-status-security.txt
- group: build
  href: https://artifacts.apis.io/granicus/integrations/granicus-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/granicus-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/granicus/agentic-access/granicus-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/granicus-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/granicus/rules/granicus-rules.yml
  title: ''
  type: Spectral
  url: rules/granicus-rules.yml
- group: design
  href: https://artifacts.apis.io/granicus/json-ld/granicus-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/granicus-context.jsonld
- group: design
  href: https://artifacts.apis.io/granicus/vocabulary/granicus-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/granicus-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/granicus/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/granicus/data-model/granicus-data-model.yml
  title: ''
  type: DataModel
  url: data-model/granicus-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://granicus.com/trust-center/security/
- group: auth
  href: https://artifacts.apis.io/granicus/authentication/granicus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/granicus-authentication.yml
- group: design
  href: https://artifacts.apis.io/granicus/lifecycle/granicus-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/granicus-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/granicus/conformance/granicus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/granicus-conformance.yml
- group: other
  href: https://artifacts.apis.io/granicus/overlays/granicus-legistar-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/granicus-legistar-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/granicus/llms/granicus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/granicus-llms.txt
- group: agent
  href: https://artifacts.apis.io/granicus/well-known/granicus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/granicus-well-known.yml
- group: other
  href: https://artifacts.apis.io/granicus/hosts/granicus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/granicus-hosts.yml
- group: other
  href: https://artifacts.apis.io/granicus/vendors/granicus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/granicus-vendors.yml
- group: build
  href: https://artifacts.apis.io/granicus/packages/granicus-packages.yml
  title: ''
  type: SDKs
  url: packages/granicus-packages.yml
- group: build
  href: https://artifacts.apis.io/granicus/packages/granicus-packages.yml
  title: ''
  type: Packages
  url: packages/granicus-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://granicus.com/uk/security/
- group: company
  title: ''
  type: Newsroom
  url: https://granicus.com/news/24206/
- group: other
  title: ''
  type: Leadership
  url: https://granicus.com/team/jeff-ford/
- group: docs
  title: ''
  type: Documentation
  url: https://granicus.com/resources/guides/
- group: start
  title: ''
  type: GettingStarted
  url: https://support.granicus.com/s/article/Getting-Started-with-Granicus-Learning
- group: auth
  href: https://artifacts.apis.io/granicus/security/granicus-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/granicus-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/granicus/security/granicus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/granicus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://granicus.com
- group: operate
  title: ''
  type: Support
  url: https://support.granicus.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://granicus.com/customer-support/
- group: company
  title: ''
  type: Blog
  url: https://granicus.com/resources/blog/
- group: start
  title: ''
  type: Login
  url: https://granicus.com/login/
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.granicus.com/s/article/Release-Notes
- group: operate
  title: ''
  type: StatusPage
  url: https://status.granicus.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://granicus.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://granicus.com/privacy-policy/
- group: operate
  title: ''
  type: Contact
  url: https://granicus.com/contact-us/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/granicus
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/granicusinc/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Granicus
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/Granicus
- group: commercial
  href: https://artifacts.apis.io/granicus/terms/granicus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/granicus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/granicus/privacy/granicus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/granicus-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/granicus/compliance/granicus-compliance.yml
  title: ''
  type: Attestations
  url: compliance/granicus-compliance.yml
- group: other
  href: https://artifacts.apis.io/granicus/eligibility/granicus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/granicus-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/granicus/data-license/granicus-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/granicus-data-license.yml
created: '2026-10-18'
description: 'Granicus (Granicus, Inc.) describes itself as the Citizen Experience Platform for government: cloud software that, per its website, connects 330M people and 7,000+ government organizations. Its products, including the govDelivery digital communications platform, help public-sector agencies run websites, citizen engagement and notifications, meetings and agenda management, records and service delivery. Its public GitHub organization is github.com/granicus.'
finops:
- has_sources: true
  method: derived
  name: Granicus Finops
  primary_unit: ''
  service_category: ''
  slug: granicus-finops
  template: true
image: https://granicus.com/wp-content/uploads/Yoast-Logo.png
json_schemas:
- name: GranicusAction
  property_count: 7
  slug: granicus-granicus-action
- name: GranicusBody
  property_count: 20
  slug: granicus-granicus-body
- name: GranicusBodyType
  property_count: 5
  slug: granicus-granicus-body-type
- name: GranicusCodeSection
  property_count: 8
  slug: granicus-granicus-code-section
- name: GranicusEventItem
  property_count: 35
  slug: granicus-granicus-event-item
- name: GranicusEvent
  property_count: 23
  slug: granicus-granicus-event
- name: GranicusIndex
  property_count: 8
  slug: granicus-granicus-index
- name: GranicusKeyValue
  property_count: 2
  slug: granicus-granicus-key-value
- name: GranicusMatterAttachment
  property_count: 18
  slug: granicus-granicus-matter-attachment
- name: GranicusMatterCodeSection
  property_count: 8
  slug: granicus-granicus-matter-code-section
- name: GranicusMatterHistory
  property_count: 31
  slug: granicus-granicus-matter-history
- name: GranicusMatterIndex
  property_count: 7
  slug: granicus-granicus-matter-index
- name: GranicusMatterRelation
  property_count: 6
  slug: granicus-granicus-matter-relation
- name: GranicusMatterRequester
  property_count: 1
  slug: granicus-granicus-matter-requester
- name: GranicusMatter
  property_count: 54
  slug: granicus-granicus-matter
- name: GranicusMatterSponsor
  property_count: 11
  slug: granicus-granicus-matter-sponsor
- name: GranicusMatterStatus
  property_count: 10
  slug: granicus-granicus-matter-status
- name: GranicusMatterText
  property_count: 8
  slug: granicus-granicus-matter-text
- name: GranicusMatterType
  property_count: 9
  slug: granicus-granicus-matter-type
- name: GranicusOfficeRecord
  property_count: 22
  slug: granicus-granicus-office-record
- name: GranicusPerson
  property_count: 26
  slug: granicus-granicus-person
- name: GranicusRollCall
  property_count: 11
  slug: granicus-granicus-roll-call
- name: GranicusVote
  property_count: 11
  slug: granicus-granicus-vote
- name: GranicusVoteType
  property_count: 9
  slug: granicus-granicus-vote-type
jsonld:
- class_count: 25
  name: Granicus Context
  property_count: 347
  slug: granicus-context
layout: provider
modified: '2026-10-18'
name: Granicus
nav: Providers
network: true
overview: 'Granicus publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Actions API, Bodies API, Body Types API, and 23 more. Tagged areas include Company, Government, GovTech, Public Sector, and Citizen Engagement.


  The Granicus catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Granicus'' developer surface includes authentication, documentation, getting-started guide, support, engineering blog, changelog, YouTube channel, and 39 more developer resources.'
plans:
- name: Granicus Plans Pricing
  plan_count: 0
  slug: granicus-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Granicus Rate Limits
  slug: granicus-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Granicus API Rules
  rule_count: 46
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 5
  slug: granicus-rules
score:
  band: strong
  composite: 58.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.78
      facet: regulatory
      mean: 13.3
      score: 38.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.78
  coverage:
    artifact_dirs: 47
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 35.6
    contract_quality: 60.0
    developer_ergonomics: 57.6
    discoverability: 78.6
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 23
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: fedramp
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 38.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/granicus/granicus-2026-11-03T133014.png
security:
- kind: authentication
  name: Granicus Authentication
  slug: granicus-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Granicus Domain Security
  slug: granicus-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Granicus Trust Center
  slug: granicus-trust-center
  summary_line: ISO 27001, FedRAMP
skill_count: 7
skills:
- name: granicus-create-update-matter
  slug: granicus-create-update-matter
  url: https://artifacts.apis.io/granicus/skills/granicus-create-update-matter.md
- name: granicus-legistar-meeting-agenda
  slug: granicus-legistar-meeting-agenda
  url: https://artifacts.apis.io/granicus/skills/granicus-legistar-meeting-agenda.md
- name: granicus-legistar-track-legislation
  slug: granicus-legistar-track-legislation
  url: https://artifacts.apis.io/granicus/skills/granicus-legistar-track-legislation.md
- name: granicus-legistar-voting-record
  slug: granicus-legistar-voting-record
  url: https://artifacts.apis.io/granicus/skills/granicus-legistar-voting-record.md
- name: granicus-manage-actions
  slug: granicus-manage-actions
  url: https://artifacts.apis.io/granicus/skills/granicus-manage-actions.md
- name: granicus-manage-event-item-votes
  slug: granicus-manage-event-item-votes
  url: https://artifacts.apis.io/granicus/skills/granicus-manage-event-item-votes.md
- name: granicus-manage-person
  slug: granicus-manage-person
  url: https://artifacts.apis.io/granicus/skills/granicus-manage-person.md
slug: granicus
tags:
- Company
- Government
- GovTech
- Public Sector
- Citizen Engagement
- Digital Communications
- Software-as-a-Service
website: https://granicus.com
---
