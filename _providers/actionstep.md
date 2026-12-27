---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 75
  human_in_the_loop: 0
  name: Actionstep Agentic Access
  operation_count: 139
  slug: actionstep-agentic-access
  summary_line: 139 operations · 75 acting
api_count: 35
apis:
- baseURL: https://api.actionstep.com
  baseurl_source: declared
  description: The Action Bill Settings API from Actionstep — 2 operation(s) for action bill settings.
  name: Actionstep Action Bill Settings API
  phrasing_intents:
  - id: getActionbillsettings
    intent: List bill settings for all matters
    question: What billing settings are configured across all my matters?
  - id: getActionbillsettingsById
    intent: Get bill settings for one matter
    question: What billing settings does a specific matter have?
  - id: putActionbillsettingsById
    intent: Update a matter's bill settings
    question: How do I change the billing arrangement on a matter?
  phrasing_ops: 3
  slug: actionstep-action-bill-settings-api
- baseURL: https://api.actionstep.com
  baseurl_source: declared
  description: The Action Folders API from Actionstep — 2 operation(s) for action folders.
  name: Actionstep Action Folders API
  phrasing_intents:
  - id: getActionfolders
    intent: List matter folders
    question: Which folders are attached to matters?
  - id: getActionfoldersById
    intent: Get a matter folder
    question: What is in a particular matter folder?
  phrasing_ops: 2
  slug: actionstep-action-folders-api
- baseURL: https://api.actionstep.com
  baseurl_source: declared
  description: The Action NetDocuments Settings API from Actionstep — 2 operation(s) for action netdocuments settings.
  name: Actionstep Action NetDocuments Settings API
  phrasing_intents:
  - id: getActionnetdocssettings
    intent: List NetDocuments settings for all matters
    question: Which NetDocuments workspace settings are configured for every matter?
  - id: postActionnetdocssettings
    intent: Create a NetDocuments settings record
    question: How do I link a matter to a NetDocuments workspace?
  - id: getActionnetdocssettingsById
    intent: Get a NetDocuments settings record
    question: What workspace settings are configured for one matter's NetDocuments link?
  - id: putActionnetdocssettingsById
    intent: Update a NetDocuments settings record
    question: How do I change the workspace a matter is linked to in NetDocuments?
  - id: deleteActionnetdocssettingsById
    intent: Delete a NetDocuments settings record
    question: How do I unlink a matter from NetDocuments by deleting its settings?
  phrasing_ops: 5
  slug: actionstep-action-netdocuments-settings-api
- baseURL: https://api.actionstep.com
  baseurl_source: declared
  description: The Action Participants API from Actionstep — 2 operation(s) for action participants.
  name: Actionstep Action Participants API
  phrasing_intents:
  - id: getActionparticipants
    intent: List matter participants
    question: Who are the participants on a matter?
  - id: postActionparticipants
    intent: Add a participant to a matter
    question: How do I add a new participant to a matter?
  - id: getActionparticipantsById
    intent: Get a matter participant
    question: What are the details of one matter participant?
  - id: deleteActionparticipantsById
    intent: Remove a participant from a matter
    question: How do I remove someone from a matter?
  phrasing_ops: 4
  slug: actionstep-action-participants-api
- baseURL: https://api.actionstep.com
  baseurl_source: declared
  description: The Action Type Participant Types API from Actionstep — 2 operation(s) for action type participant types.
  name: Actionstep Action Type Participant Types API
  phrasing_intents:
  - id: getActiontypeparticipanttypes
    intent: List matter type participant types
    question: Which participant types can be added to each matter type?
  - id: postActiontypeparticipanttypes
    intent: Add a participant type to a matter type
    question: How do I add an existing participant type to a matter type?
  - id: getActiontypeparticipanttypesById
    intent: Get a matter type participant type
    question: What are the settings of one participant type on a matter type?
  - id: putActiontypeparticipanttypesById
    intent: Update a matter type participant type
    question: How do I change whether a participant type is required on a matter type?
  - id: deleteActiontypeparticipanttypesById
    intent: Remove a participant type from a matter type
    question: How do I stop a participant type being allowed on a matter type?
  phrasing_ops: 5
  slug: actionstep-action-type-participant-types-api
- baseURL: https://api.actionstep.com
  baseurl_source: declared
  description: The Actions API from Actionstep — 2 operation(s) for actions.
  name: Actionstep Actions API
  phrasing_intents:
  - id: getActions
    intent: List matters
    question: Which matters are on my client's matter list?
  - id: getActionsById
    intent: Get a matter
    question: What is the status of a specific matter?
  - id: patchActionsById
    intent: Update a matter
    question: How do I change a matter's priority or status?
  phrasing_ops: 3
  slug: actionstep-actions-api
- baseURL: https://api.actionstep.com
  baseurl_source: declared
  description: The ActionTypes API from Actionstep — 1 operation(s) for actiontypes.
  name: Actionstep ActionTypes API
  phrasing_intents:
  - id: getActiontypes
    intent: List matter types
    question: What matter types are available for matters?
  phrasing_ops: 1
  slug: actionstep-actiontypes-api
- baseURL: https://api.actionstep.com
  baseurl_source: declared
  description: The Bills API from Actionstep — 1 operation(s) for bills.
  name: Actionstep Bills API
  phrasing_intents:
  - id: getBills
    intent: List bills
    question: Which bills have been raised to customers?
  phrasing_ops: 1
  slug: actionstep-bills-api
- baseURL: https://api.actionstep.com
  baseurl_source: declared
  description: The Contact Documents API from Actionstep — 2 operation(s) for contact documents.
  name: Actionstep Contact Documents API
  phrasing_intents:
  - id: getContactdocuments
    intent: List all contact documents
    question: Which documents are attached to a client?
  - id: postContactdocuments
    intent: Attach a document to a contact
    question: How do I attach a scanned file to a client's record?
  - id: getContactdocumentsById
    intent: Get one contact document
    question: What are the details of a specific client document?
  - id: putContactdocumentsById
    intent: Update a contact document
    question: Can I rename or re-summarize an existing client document?
  - id: deleteContactdocumentsById
    intent: Delete a contact document
    question: How do I remove a document from a client's record?
  phrasing_ops: 5
  slug: actionstep-contact-documents-api
- baseURL: https://api.actionstep.com
  baseurl_source: declared
  description: The Contact Folders API from Actionstep — 2 operation(s) for contact folders.
  name: Actionstep Contact Folders API
  phrasing_intents:
  - id: getContactfolders
    intent: List contact folders
    question: Which folders are set up for storing documents against contacts?
  - id: postContactfolders
    intent: Create a contact folder
    question: How do I create a folder to store documents against a contact?
  - id: getContactfoldersById
    intent: Get a contact folder
    question: What is the name of one contact folder?
  - id: putContactfoldersById
    intent: Rename or relink a contact folder
    question: Can I rename an existing contact folder?
  - id: deleteContactfoldersById
    intent: Delete a contact folder
    question: How do I delete a contact folder?
  phrasing_ops: 5
  slug: actionstep-contact-folders-api
- baseURL: https://api.actionstep.com
  baseurl_source: declared
  description: The Contact Notes API from Actionstep — 2 operation(s) for contact notes.
  name: Actionstep Contact Notes API
  phrasing_intents:
  - id: getContactnotes
    intent: List contact notes
    question: What notes have been recorded on contacts?
  - id: postContactnotes
    intent: Add a contact note
    question: How do I record a note about a client contact?
  - id: getContactnotesById
    intent: Get a contact note
    question: What does one contact note say?
  - id: putContactnotesById
    intent: Update a contact note
    question: Can I edit the text of an existing contact note?
  - id: deleteContactnotesById
    intent: Delete a contact note
    question: How do I remove a contact note?
  phrasing_ops: 5
  slug: actionstep-contact-notes-api
- baseURL: https://api.actionstep.com
  baseurl_source: declared
  description: The Contact Relationships API from Actionstep — 2 operation(s) for contact relationships.
  name: Actionstep Contact Relationships API
  phrasing_intents:
  - id: getContactrelationships
    intent: List contact relationships
    question: Which relationships exist between my contacts?
  - id: postContactrelationships
    intent: Create a contact relationship
    question: How do I link two contacts together?
  - id: getContactrelationshipsById
    intent: Get a contact relationship
    question: What are the details of one contact relationship?
  - id: deleteContactrelationshipsById
    intent: Delete a contact relationship
    question: How do I unlink two contacts?
  phrasing_ops: 4
  slug: actionstep-contact-relationships-api
- baseURL: https://api.actionstep.com
  baseurl_source: declared
  description: The Cultural Identity API from Actionstep — 1 operation(s) for cultural identity.
  name: Actionstep Cultural Identity API
  phrasing_intents:
  - id: getCulturalidentity
    intent: List cultural identity values
    question: What cultural identity options are available for participant demographic records?
  phrasing_ops: 1
  slug: actionstep-cultural-identity-api
- baseURL: https://api.actionstep.com
  baseurl_source: declared
  description: The Data Collection Field Dropdown Choices API from Actionstep — 2 operation(s) for data collection field dropdown choices.
  name: Actionstep Data Collection Field Dropdown Choices API
  phrasing_intents:
  - id: getDatacollectionfielddropdownchoices
    intent: List dropdown choices for data collection fields
    question: What choices are available for a custom data collection dropdown field?
  - id: postDatacollectionfielddropdownchoices
    intent: Add a choice to a data collection dropdown
    question: How do I add a new option to a custom data collection dropdown?
  - id: getDatacollectionfielddropdownchoicesById
    intent: Get one data collection dropdown choice
    question: What are the details of a single data collection dropdown choice?
  - id: putDatacollectionfielddropdownchoicesById
    intent: Update a data collection dropdown choice
    question: How do I change the order or default of an existing dropdown choice?
  - id: deleteDatacollectionfielddropdownchoicesById
    intent: Delete a data collection dropdown choice
    question: How do I remove an option from a data collection dropdown?
  phrasing_ops: 5
  slug: actionstep-data-collection-field-dropdown-choices-api
- baseURL: https://api.actionstep.com
  baseurl_source: declared
  description: The Data Collection Fields API from Actionstep — 2 operation(s) for data collection fields.
  name: Actionstep Data Collection Fields API
  phrasing_intents:
  - id: getDatacollectionfields
    intent: List data collection fields
    question: What data collection fields are available for matters?
  - id: postDatacollectionfields
    intent: Create a data collection field
    question: How do I add a new custom field to matters?
  - id: getDatacollectionfieldById
    intent: Get a data collection field
    question: What type and label does a specific data field have?
  - id: putDatacollectionfieldById
    intent: Update a data collection field
    question: How do I change the label or order of an existing data field?
  - id: deleteDatacollectionfieldById
    intent: Delete a data collection field
    question: How do I remove a custom data field from matters?
  phrasing_ops: 5
  slug: actionstep-data-collection-fields-api
- baseURL: https://api.actionstep.com
  baseurl_source: declared
  description: The Data Collection Record Values API from Actionstep — 2 operation(s) for data collection record values.
  name: Actionstep Data Collection Record Values API
  phrasing_intents:
  - id: getDatacollectionrecordvalues
    intent: List data collection record values
    question: What values are stored in my data collection records?
  - id: postDatacollectionrecordvalues
    intent: Create a data collection record value
    question: How do I add a new value to a data collection record?
  - id: getDatacollectionrecordvaluesById
    intent: Get one data collection record value
    question: What value is stored in a specific data collection record?
  - id: putDatacollectionrecordvaluesById
    intent: Update a data collection record value
    question: How do I change the value of an existing data collection record?
  phrasing_ops: 4
  slug: actionstep-data-collection-record-values-api
- baseURL: https://api.actionstep.com
  baseurl_source: declared
  description: The Data Collection Records API from Actionstep — 2 operation(s) for data collection records.
  name: Actionstep Data Collection Records API
  phrasing_intents:
  - id: getDatacollectionrecords
    intent: List data collection records
    question: What data collection records exist in ActionStep?
  - id: postDatacollectionrecords
    intent: Create a data collection record
    question: How do I create a new data collection record?
  - id: getDatacollectionrecordsById
    intent: Get a data collection record
    question: How do I fetch one data collection record by id?
  - id: deleteDatacollectionrecordsById
    intent: Delete a data collection record
    question: How do I delete a data collection record?
  phrasing_ops: 4
  slug: actionstep-data-collection-records-api
- baseURL: https://api.actionstep.com
  baseurl_source: declared
  description: The Data Collections API from Actionstep — 2 operation(s) for data collections.
  name: Actionstep Data Collections API
  phrasing_intents:
  - id: getDatacollections
    intent: List data collections
    question: What data collections are available to attach to matters?
  - id: postDatacollections
    intent: Create a data collection
    question: How do I create a new data collection for matters?
  - id: getDatacollectionById
    intent: Get a data collection
    question: How do I look up one data collection by its id?
  - id: putDatacollectionById
    intent: Update a data collection
    question: How do I rename an existing data collection?
  - id: deleteDatacollectionById
    intent: Delete a data collection
    question: How do I delete a data collection?
  phrasing_ops: 5
  slug: actionstep-data-collections-api
- baseURL: https://api.actionstep.com
  baseurl_source: declared
  description: The Disability Status API from Actionstep — 1 operation(s) for disability status.
  name: Actionstep Disability Status API
  phrasing_intents:
  - id: getDisabilitystatus
    intent: List disability status values
    question: What disability status values can I set on a participant's record?
  phrasing_ops: 1
  slug: actionstep-disability-status-api
- baseURL: https://api.actionstep.com
  baseurl_source: declared
  description: The Disbursements API from Actionstep — 2 operation(s) for disbursements.
  name: Actionstep Disbursements API
  phrasing_intents:
  - id: getDisbursements
    intent: List disbursements
    question: How do I pull all disbursements from Actionstep?
  - id: postDisbursements
    intent: Create a disbursement
    question: How do I record a disbursement for a client?
  - id: getDisbursementsById
    intent: Get a disbursement
    question: How do I look up one disbursement by id?
  - id: putDisbursementsById
    intent: Update a disbursement
    question: How do I change the amount on an existing disbursement?
  - id: deleteDisbursementsById
    intent: Delete a disbursement
    question: How do I remove a disbursement?
  phrasing_ops: 5
  slug: actionstep-disbursements-api
- baseURL: https://api.actionstep.com
  baseurl_source: declared
  description: The File Notes API from Actionstep — 2 operation(s) for file notes.
  name: Actionstep File Notes API
  phrasing_intents:
  - id: getFilenotes
    intent: List file notes
    question: What notes have been added to a file?
  - id: postFilenotes
    intent: Add a note to a file
    question: How do I add a note to a file?
  - id: getFilenotesById
    intent: Get a file note
    question: What does a specific file note say?
  - id: putFilenotesById
    intent: Replace a file note
    question: How do I edit the text of a file note?
  - id: deleteFilenotesById
    intent: Delete a file note
    question: How do I remove a note from a file?
  phrasing_ops: 5
  slug: actionstep-file-notes-api
- baseURL: https://api.actionstep.com
  baseurl_source: declared
  description: The Gender Types API from Actionstep — 2 operation(s) for gender types.
  name: Actionstep Gender Types API
  phrasing_intents:
  - id: getGendertypes
    intent: List custom gender types
    question: What custom gender types have we added?
  - id: postGendertypes
    intent: Add a custom gender type
    question: How do I add a new gender type like Non-Binary?
  - id: getGendertypesByGenderTypeName
    intent: Get a custom gender type
    question: What pronoun type is set on a custom gender type?
  - id: putGendertypesByGenderTypeName
    intent: Replace a custom gender type
    question: How do I change the pronoun type on an existing gender type?
  - id: deleteGendertypesByGenderTypeName
    intent: Delete a custom gender type
    question: Can I delete a gender type that's still assigned to a participant?
  phrasing_ops: 5
  slug: actionstep-gender-types-api
- baseURL: https://api.actionstep.com
  baseurl_source: declared
  description: The Participant Additional Notification Methods API from Actionstep — 2 operation(s) for participant additional notification methods.
  name: Actionstep Participant Additional Notification Methods API
  phrasing_intents:
  - id: getParticipantadditionalnotificationmethods
    intent: List participant notification methods
    question: Which notification methods are set up for a participant?
  - id: postParticipantadditionalnotificationmethods
    intent: Add a participant notification method
    question: How do I add an email or phone number so a participant gets notified?
  - id: getParticipantadditionalnotificationmethodsById
    intent: Get a participant's additional notification method
    question: How do I look up one additional notification method on a participant?
  - id: putParticipantadditionalnotificationmethodsById
    intent: Replace a participant notification method
    question: How do I change the address on an existing participant notification method?
  - id: deleteParticipantadditionalnotificationmethodsById
    intent: Delete a participant notification method
    question: How do I remove a notification method from a participant?
  phrasing_ops: 5
  slug: actionstep-participant-additional-notification-methods-api
- baseURL: https://api.actionstep.com
  baseurl_source: declared
  description: The Participant Data Field Dropdown Choices API from Actionstep — 2 operation(s) for participant data field dropdown choices.
  name: Actionstep Participant Data Field Dropdown Choices API
  phrasing_intents:
  - id: getParticipantdatafielddropdownchoices
    intent: List participant data field dropdown choices
    question: What values are available in a participant data field dropdown?
  - id: postParticipantdatafielddropdownchoices
    intent: Add a choice to a participant data field dropdown
    question: How do I add a new option to a participant data field dropdown?
  - id: getParticipantdatafielddropdownchoicesById
    intent: Get one participant data field dropdown choice
    question: What value and order does a specific participant data field dropdown choice have?
  - id: putParticipantdatafielddropdownchoicesById
    intent: Update a participant data field dropdown choice
    question: How do I change the order of an existing participant data field dropdown choice?
  - id: deleteParticipantdatafielddropdownchoicesById
    intent: Delete a participant data field dropdown choice
    question: How do I remove an option from a participant data field dropdown?
  phrasing_ops: 5
  slug: actionstep-participant-data-field-dropdown-choices-api
- baseURL: https://api.actionstep.com
  baseurl_source: declared
  description: The Participant Default Types API from Actionstep — 2 operation(s) for participant default types.
  name: Actionstep Participant Default Types API
  phrasing_intents:
  - id: getParticipantdefaulttypes
    intent: List participant default types
    question: Which default participant types are set on each contact?
  - id: postParticipantdefaulttypes
    intent: Add a participant default type to a contact
    question: How do I set a default participant type on a contact?
  - id: deleteParticipantdefaulttypesById
    intent: Remove a participant default type from a contact
    question: How do I remove a participant default type from a contact?
  phrasing_ops: 3
  slug: actionstep-participant-default-types-api
- baseURL: https://api.actionstep.com
  baseurl_source: declared
  description: The Participant Relationship Types API from Actionstep — 2 operation(s) for participant relationship types.
  name: Actionstep Participant Relationship Types API
  phrasing_intents:
  - id: getParticipantrelationshiptypes
    intent: List participant relationship types
    question: What participant relationship types are defined in ActionStep?
  - id: postParticipantrelationshiptypes
    intent: Create a participant relationship type
    question: How do I add a new relationship type like cohabiting partner?
  - id: getParticipantrelationshiptypesById
    intent: Get a participant relationship type
    question: What category and relationship does a given relationship type id refer to?
  - id: deleteParticipantrelationshiptypesById
    intent: Delete a participant relationship type
    question: How do I remove a participant relationship type?
  phrasing_ops: 4
  slug: actionstep-participant-relationship-types-api
- baseURL: https://api.actionstep.com
  baseurl_source: declared
  description: The Participant Type Data Fields API from Actionstep — 2 operation(s) for participant type data fields.
  name: Actionstep Participant Type Data Fields API
  phrasing_intents:
  - id: getParticipanttypedatafields
    intent: List participant type data fields
    question: What custom data fields exist for participant types?
  - id: postParticipanttypedatafields
    intent: Create a participant type data field
    question: How do I add a custom field to participant types?
  - id: getParticipanttypedatafieldsById
    intent: Get a participant type data field
    question: What type and label does one participant type data field have?
  - id: putParticipanttypedatafieldsById
    intent: Update a participant type data field
    question: How do I rename or relabel an existing participant type data field?
  - id: deleteParticipanttypedatafieldsById
    intent: Delete a participant type data field
    question: How do I remove a custom field from participant types?
  phrasing_ops: 5
  slug: actionstep-participant-type-data-fields-api
- baseURL: https://api.actionstep.com
  baseurl_source: declared
  description: The Participants API from Actionstep — 2 operation(s) for participants.
  name: Actionstep Participants API
  phrasing_intents:
  - id: getParticipants
    intent: List participants
    question: Who are all the clients and contacts in my Actionstep practice?
  - id: postParticipants
    intent: Create a participant
    question: How do I add a new client to Actionstep?
  - id: getParticipantsById
    intent: Get a participant
    question: What are the details of one participant?
  - id: putParticipantsById
    intent: Update a participant
    question: How do I change an existing participant's address or phone number?
  phrasing_ops: 4
  slug: actionstep-participants-api
- baseURL: https://api.actionstep.com
  baseurl_source: declared
  description: The Phone Records API from Actionstep — 2 operation(s) for phone records.
  name: Actionstep Phone Records API
  phrasing_intents:
  - id: getPhonerecords
    intent: List phone records
    question: What phone calls have been recorded on a matter?
  - id: postPhonerecords
    intent: Record a phone call
    question: How do I log a phone call made to a client?
  - id: getPhonerecordsById
    intent: Get a phone record
    question: What happened in one specific phone call?
  - id: putPhonerecordsById
    intent: Update a phone record
    question: Can I correct the notes on an existing phone record?
  - id: deletePhonerecordsById
    intent: Delete a phone record
    question: How do I remove a recorded phone call?
  phrasing_ops: 5
  slug: actionstep-phone-records-api
- baseURL: https://api.actionstep.com
  baseurl_source: declared
  description: The Primary Language API from Actionstep — 1 operation(s) for primary language.
  name: Actionstep Primary Language API
  phrasing_intents:
  - id: getPrimarylanguage
    intent: List primary languages for participant demographics
    question: Which primary languages can I set on a participant's demographic record?
  phrasing_ops: 1
  slug: actionstep-primary-language-api
- baseURL: https://api.actionstep.com
  baseurl_source: declared
  description: The Quick Codes API from Actionstep — 2 operation(s) for quick codes.
  name: Actionstep Quick Codes API
  phrasing_intents:
  - id: getQuickcodes
    intent: List quick codes
    question: What quick codes are set up for billing?
  - id: postQuickcodes
    intent: Create a quick code
    question: How do I add a new quick code for a client?
  - id: getQuickcodesById
    intent: Get a quick code
    question: What does a particular quick code mean?
  - id: putQuickcodesById
    intent: Update a quick code
    question: How do I change the description of an existing quick code?
  phrasing_ops: 4
  slug: actionstep-quick-codes-api
- baseURL: https://api.actionstep.com
  baseurl_source: declared
  description: The REST Hooks API from Actionstep — 2 operation(s) for rest hooks.
  name: Actionstep REST Hooks API
  phrasing_intents:
  - id: getResthooks
    intent: List REST hooks
    question: Which events am I currently receiving webhooks for?
  - id: postResthooks
    intent: Create a REST hook
    question: How do I get notified by webhook when a new client is added?
  - id: getResthooksById
    intent: Get a REST hook
    question: What URL and event does one of my REST hooks use?
  - id: putResthooksById
    intent: Update a REST hook
    question: How do I change the URL a REST hook calls?
  - id: deleteResthooksById
    intent: Delete a REST hook
    question: How do I stop a webhook from firing?
  phrasing_ops: 5
  slug: actionstep-rest-hooks-api
- baseURL: https://api.actionstep.com
  baseurl_source: declared
  description: The Tasks API from Actionstep — 2 operation(s) for tasks.
  name: Actionstep Tasks API
  phrasing_intents:
  - id: getTasks
    intent: List tasks
    question: What tasks are assigned to me?
  - id: postTasks
    intent: Create a task
    question: How do I add a new task to a matter?
  - id: getTasksById
    intent: Get a task
    question: What is the status of a specific task?
  - id: putTasksById
    intent: Update a task
    question: How do I mark a task as completed?
  - id: deleteTasksById
    intent: Delete a task
    question: How do I remove a task from a matter?
  phrasing_ops: 5
  slug: actionstep-tasks-api
- baseURL: https://api.actionstep.com
  baseurl_source: declared
  description: The Time Entries API from Actionstep — 2 operation(s) for time entries.
  name: Actionstep Time Entries API
  phrasing_intents:
  - id: getTimeentries
    intent: List time entries
    question: How do I pull all time entries from Actionstep?
  - id: postTimeentries
    intent: Record a time entry
    question: How do I log hours worked on a matter?
  - id: getTimeentriesById
    intent: Get a time entry
    question: What hours and billable amount are on one time entry?
  - id: putTimeentriesById
    intent: Update a time entry
    question: How do I change the hours on an existing time entry?
  - id: deleteTimeentriesById
    intent: Delete a time entry
    question: How do I remove a time entry I recorded by mistake?
  phrasing_ops: 5
  slug: actionstep-time-entries-api
- baseURL: https://api.actionstep.com
  baseurl_source: declared
  description: The UTBMS Codes API from Actionstep — 2 operation(s) for utbms codes.
  name: Actionstep UTBMS Codes API
  phrasing_intents:
  - id: getUtbmscodes
    intent: List UTBMS codes
    question: What UTBMS codes are set up in my ActionStep account?
  - id: postUtbmscodes
    intent: Create a UTBMS code
    question: How do I add a new UTBMS code for time tracking?
  - id: getUtbmscodesById
    intent: Get a UTBMS code
    question: What category and description does one UTBMS code have?
  - id: putUtbmscodesById
    intent: Update a UTBMS code
    question: How do I rename an existing UTBMS code?
  - id: deleteUtbmscodesById
    intent: Delete a UTBMS code
    question: How do I remove a UTBMS code we no longer bill with?
  phrasing_ops: 5
  slug: actionstep-utbms-codes-api
artifact_total: 80
collections:
- collection_type: open
  name: Action (Matter) Bill Settings Action Bill Settings API
  slug: open-actionstep-action-bill-settings-api
- collection_type: open
  name: Action (Matter) Bill Settings Action Bill Settings Action Folders API
  slug: open-actionstep-action-folders-api
- collection_type: open
  name: Action (Matter) Bill Settings Action Bill Settings Action NetDocuments Settings API
  slug: open-actionstep-action-netdocuments-settings-api
- collection_type: open
  name: Action (Matter) Bill Settings Action Bill Settings Action Participants API
  slug: open-actionstep-action-participants-api
- collection_type: open
  name: Action (Matter) Bill Settings Action Bill Settings Action Type Participant Types API
  slug: open-actionstep-action-type-participant-types-api
- collection_type: open
  name: Action (Matter) Bill Settings Action Bill Settings Actions API
  slug: open-actionstep-actions-api
- collection_type: open
  name: Action (Matter) Bill Settings Action Bill Settings ActionTypes API
  slug: open-actionstep-actiontypes-api
- collection_type: open
  name: Action (Matter) Bill Settings Action Bill Settings Bills API
  slug: open-actionstep-bills-api
- collection_type: open
  name: Action (Matter) Bill Settings Action Bill Settings Contact Documents API
  slug: open-actionstep-contact-documents-api
- collection_type: open
  name: Action (Matter) Bill Settings Action Bill Settings Contact Folders API
  slug: open-actionstep-contact-folders-api
- collection_type: open
  name: Action (Matter) Bill Settings Action Bill Settings Contact Notes API
  slug: open-actionstep-contact-notes-api
- collection_type: open
  name: Action (Matter) Bill Settings Action Bill Settings Contact Relationships API
  slug: open-actionstep-contact-relationships-api
- collection_type: open
  name: Action (Matter) Bill Settings Action Bill Settings Cultural Identity API
  slug: open-actionstep-cultural-identity-api
- collection_type: open
  name: Action (Matter) Bill Settings Action Bill Settings Data Collection Field Dropdown Choices API
  slug: open-actionstep-data-collection-field-dropdown-choices-api
- collection_type: open
  name: Action (Matter) Bill Settings Action Bill Settings Data Collection Fields API
  slug: open-actionstep-data-collection-fields-api
- collection_type: open
  name: Action (Matter) Bill Settings Action Bill Settings Data Collection Record Values API
  slug: open-actionstep-data-collection-record-values-api
- collection_type: open
  name: Action (Matter) Bill Settings Action Bill Settings Data Collection Records API
  slug: open-actionstep-data-collection-records-api
- collection_type: open
  name: Action (Matter) Bill Settings Action Bill Settings Data Collections API
  slug: open-actionstep-data-collections-api
- collection_type: open
  name: Action (Matter) Bill Settings Action Bill Settings Disability Status API
  slug: open-actionstep-disability-status-api
- collection_type: open
  name: Action (Matter) Bill Settings Action Bill Settings Disbursements API
  slug: open-actionstep-disbursements-api
- collection_type: open
  name: Action (Matter) Bill Settings Action Bill Settings File Notes API
  slug: open-actionstep-file-notes-api
- collection_type: open
  name: Action (Matter) Bill Settings Action Bill Settings Gender Types API
  slug: open-actionstep-gender-types-api
- collection_type: open
  name: Action (Matter) Bill Settings Action Bill Settings Participant Additional Notification Methods API
  slug: open-actionstep-participant-additional-notification-methods-api
- collection_type: open
  name: Action (Matter) Bill Settings Action Bill Settings Participant Data Field Dropdown Choices API
  slug: open-actionstep-participant-data-field-dropdown-choices-api
- collection_type: open
  name: Action (Matter) Bill Settings Action Bill Settings Participant Default Types API
  slug: open-actionstep-participant-default-types-api
- collection_type: open
  name: Action (Matter) Bill Settings Action Bill Settings Participant Relationship Types API
  slug: open-actionstep-participant-relationship-types-api
- collection_type: open
  name: Action (Matter) Bill Settings Action Bill Settings Participant Type Data Fields API
  slug: open-actionstep-participant-type-data-fields-api
- collection_type: open
  name: Action (Matter) Bill Settings Action Bill Settings Participants API
  slug: open-actionstep-participants-api
- collection_type: open
  name: Action (Matter) Bill Settings Action Bill Settings Phone Records API
  slug: open-actionstep-phone-records-api
- collection_type: open
  name: Action (Matter) Bill Settings Action Bill Settings Primary Language API
  slug: open-actionstep-primary-language-api
- collection_type: open
  name: Action (Matter) Bill Settings Action Bill Settings Quick Codes API
  slug: open-actionstep-quick-codes-api
- collection_type: open
  name: Action (Matter) Bill Settings Action Bill Settings REST Hooks API
  slug: open-actionstep-rest-hooks-api
- collection_type: open
  name: Action (Matter) Bill Settings Action Bill Settings Tasks API
  slug: open-actionstep-tasks-api
- collection_type: open
  name: Action (Matter) Bill Settings Action Bill Settings Time Entries API
  slug: open-actionstep-time-entries-api
- collection_type: open
  name: Action (Matter) Bill Settings Action Bill Settings UTBMS Codes API
  slug: open-actionstep-utbms-codes-api
common:
- group: other
  href: https://artifacts.apis.io/actionstep/capabilities/actionstep-capability-edges.yml
  title: Actionstep Business Capability Map
  type: CapabilityMap
  url: capabilities/actionstep-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/actionstep/agentic-access/actionstep-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/actionstep-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/actionstep/security/actionstep-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/actionstep-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/actionstep/security/actionstep-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/actionstep-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/actionstep/security/actionstep-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/actionstep-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.actionstep.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.actionstep.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/actionstep
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/actionstep
- group: company
  title: ''
  type: Blog
  url: https://www.actionstep.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.actionstep.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.actionstep.com
- group: other
  title: ''
  type: X
  url: https://x.com/actionstep
- group: operate
  title: ''
  type: Support
  url: https://support.actionstep.com
- group: commercial
  href: https://artifacts.apis.io/actionstep/plans/actionstep-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/actionstep-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/actionstep/rate-limits/actionstep-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/actionstep-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/actionstep/finops/actionstep-finops.yml
  title: ''
  type: FinOps
  url: finops/actionstep-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.actionstep.com/blog/feed/
- group: design
  href: https://artifacts.apis.io/actionstep/vocabulary/actionstep-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/actionstep-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/actionstep/json-ld/actionstep-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/actionstep-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/actionstep/terms/actionstep-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/actionstep-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/actionstep/compliance/actionstep-compliance.yml
  title: ''
  type: Attestations
  url: compliance/actionstep-compliance.yml
- group: other
  href: https://artifacts.apis.io/actionstep/eligibility/actionstep-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/actionstep-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/actionstep/ai-preferences/actionstep-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/actionstep-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/actionstep/data-license/actionstep-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/actionstep-data-license.yml
created: '2026-06-13'
description: Actionstep is a cloud-based legal practice management platform serving midsize law firms with a REST API for managing matters, contacts, documents, tasks, billing, trust accounting, and law firm financial reporting. The API enables developers to build integrations using Actionstep as the back-end database with built-in data structures and business models for workflow, document management, calendaring, time sheets, billing, and general ledger.
finops:
- has_sources: true
  method: derived
  name: Actionstep Finops
  primary_unit: ''
  service_category: ''
  slug: actionstep-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/actionstep.png
jsonld:
- class_count: 0
  name: Actionstep Context
  property_count: 35
  slug: actionstep-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.actionstep.com over HTTP.
  name: Actionstep MCP Server
  slug: actionstep
modified: '2026-06-13'
name: Actionstep
nav: Providers
network: true
overview: 'Actionstep publishes 35 API contracts indexed on the [APIs.io](https://apis.io/) network, including Action Bill Settings API, Action Folders API, Action NetDocuments Settings API, and 32 more. Tagged areas include Legal, Practice Management, Law Firms, Matter, and Billing.


  The Actionstep catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Actionstep''s developer surface includes documentation, engineering blog, pricing, support, and 21 more developer resources.'
plans:
- name: Actionstep Plans Pricing
  plan_count: 7
  slug: actionstep-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 4
  name: Actionstep Rate Limits
  slug: actionstep-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Actionstep API Rules
  rule_count: 43
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 6
  slug: actionstep-rules
score:
  band: developing
  composite: 50.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.69
  coverage:
    artifact_dirs: 30
    catalog_earned: 72.0
    catalog_earned_first_party: 12.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 27.3
    contract_quality: 53.6
    developer_ergonomics: 44.2
    discoverability: 73.3
    operational_transparency: 35.7
  previous_composite: 50.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 35
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/actionstep/actionstep-2026-06-20T164049.png
security:
- kind: domain-security
  name: Actionstep Domain Security
  slug: actionstep-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Actionstep Vulnerability Disclosure
  slug: actionstep-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Actionstep Trust Center
  slug: actionstep-trust-center
  summary_line: SOC 2
slug: actionstep
tags:
- Legal
- Practice Management
- Law Firms
- Matter
- Billing
- Documents
- Trust Accounting
- Contacts
- Workflows
website: https://www.actionstep.com
---
