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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.9
  scored_at: '2026-12-26'
api_count: 30
apis:
- description: 'CivicData.com is Accela''s free open-data platform for government agencies, described on its own site as "a free open data platform built by Accela" and "Built on open source using CKAN". It exposes a '
  name: CivicData Open Data API (CKAN) — END OF LIFE
  slug: civicdata-open-data-api-ckan-end-of-life
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: This is to return the version number of the AA server that is running, which allows the mobile app to make decisions as to what API's they have available.
  name: Accela AA Version API
  phrasing_intents:
  - id: v4.get.serverProperties
    intent: Get the running AA server version
    question: Which version of the Accela Automation server is running?
  phrasing_ops: 1
  slug: accela-aa-version-api
- baseURL: http://apis.accela.com
  baseurl_source: contract
  description: An address provides details about the physical location of a parcel, building, contact, and so forth. An address is part of a property's APO (address, parcel, owner) information that is typically asso
  name: Accela Addresses API
  phrasing_intents:
  - id: v4.get.addresses
    intent: List reference addresses
    question: How do I get all the reference addresses in Civic Platform?
  - id: v4.get.addresses.id
    intent: Get a reference address
    question: What are the details of one reference address?
  - id: v4.put.addresses.id
    intent: Update a reference address
    question: How do I change the street number on a reference address?
  - id: v4.get.addresses.id.conditions
    intent: List conditions on an address
    question: What conditions are attached to a reference address?
  - id: v4.get.addresses.id.parcels
    intent: List parcels attached to an address
    question: Which parcels are associated with a reference address?
  - id: v4.get.addresses.id.records
    intent: List records attached to an address
    question: Which records reference a given address?
  phrasing_ops: 6
  slug: accela-addresses-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Agencies API from Accela — 5 operation(s) for agencies.
  name: Accela Agencies API
  phrasing_intents:
  - id: v4.get.agencies
    intent: List agencies configured in Construct
    question: Which agencies are enabled in Construct Admin Portal?
  - id: v4.get.agencies.name
    intent: Get an agency's configuration
    question: What information is stored for a specific agency?
  - id: v4.get.agencies.name.logo
    intent: Get an agency's logo
    question: Where do I get an agency's logo image?
  - id: v4.get.agencies.name.environments
    intent: List an agency's API environments
    question: Which API environments does an agency have?
  - id: v4.get.agencies.name.environments.env.status
    intent: Check an agency environment's availability
    question: Is a particular agency environment available?
  phrasing_ops: 5
  slug: accela-agencies-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The **announcements** API endpoints allow apps to get agency and public announcements, and mark them as read announcements.
  name: Accela Announcements API
  phrasing_intents:
  - id: v4.get.announcements
    intent: List public announcements
    question: What public announcements are posted in the system?
  - id: v4.put.announcements.ids.read
    intent: Mark announcements as read
    question: How do I mark several announcements as read at once?
  phrasing_ops: 2
  slug: accela-announcements-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: App settings are defined when a developer registers the app on [Accela Developer Portal](https://developer.accela.com). These settings include app name, ID, and so forth.
  name: Accela App Settings API
  phrasing_intents:
  - id: v4.get.appsettings
    intent: Get application settings
    question: How do I read the settings for my registered app?
  phrasing_ops: 1
  slug: accela-app-settings-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: 'In Civic Platform, an assessment is synonymous to an asset condition assessment. An asset condition assessment is a scheduled maintenance review and/or a quality review of a group of assets. Agencies '
  name: Accela Assessments API
  phrasing_intents:
  - id: v4.get.assessments.mine
    intent: List condition assessments assigned to me
    question: Which condition assessments are assigned to the logged-in user?
  - id: v4.get.assessments.id
    intent: Get a condition assessment
    question: What condition score and inspector were recorded on a specific assessment?
  - id: v4.put.assessments.id
    intent: Update a condition assessment
    question: How do I record the inspector's score on a condition assessment?
  - id: v4.delete.assessments.ids
    intent: Delete condition assessments
    question: Can I delete several condition assessments at once?
  phrasing_ops: 4
  slug: accela-assessments-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: An agency can define custom attributes for each type of assessment.
  name: Accela Assessments/Attributes API
  phrasing_intents:
  - id: v4.get.assessments.id.attributes.meta
    intent: Get condition assessment type attributes metadata
    question: What custom attributes are configured for a condition assessment type?
  phrasing_ops: 1
  slug: accela-assessments-attributes-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: Inspectors can attach documents and photos as needed to the asset condition assessment record, and record the assignments and costs that occur on the assessment.
  name: Accela Assessments/Documents API
  phrasing_intents:
  - id: v4.get.assessments.assessmentId.documents
    intent: List documents attached to an assessment
    question: What photos and documents are attached to a condition assessment?
  - id: v4.post.assessments.assessmentId.documents
    intent: Attach documents to an assessment
    question: How do I attach photos or documents to a condition assessment?
  - id: v4.delete.assessments.assessmentId.documents.documentIds
    intent: Delete documents from an assessment
    question: How do I remove documents from a condition assessment?
  phrasing_ops: 3
  slug: accela-assessments-documents-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: 'During an assessment, an inspector may make observations about the condition of the asset. For example, he may go to a certain area to look at the condition of the sidewalk and determine if there any '
  name: Accela Assessments/Observations API
  phrasing_intents:
  - id: v4.get.assessments.id.observations
    intent: List observations on a condition assessment
    question: What observations were recorded on a condition assessment?
  - id: v4.put.assessments.id.observations
    intent: Create, update or delete assessment observations
    question: How do I add or edit notes on an inspection?
  - id: v4.get.assessments.id.observations.meta
    intent: Get the observation fields for an assessment type
    question: What custom fields does an inspection type have?
  phrasing_ops: 3
  slug: accela-assessments-observations-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: Asset assessments often alert agencies to problems that need attention. A work order is the starting point in the repair process. Associating a work order with an assessment helps track the work order
  name: Accela Assessments/Work Orders API
  phrasing_intents:
  - id: v4.get.assessments.caId.records
    intent: List work orders on an assessment
    question: What work orders are linked to a condition assessment?
  - id: v4.post.assessments.id.workorders
    intent: Link work orders to an assessment
    question: How do I link work orders to a condition assessment?
  phrasing_ops: 2
  slug: accela-assessments-work-orders-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: 'Assets can be any object that an agency owns or maintains. Assets have standard properties such as date of service, start value, current value, depreciation value, salvage value, size, etc. To manage '
  name: Accela Assets API
  phrasing_intents:
  - id: v4.get.assets
    intent: List all assets
    question: How do I list every asset in my civic asset inventory?
  - id: v4.get.assets.ids
    intent: Get several assets by ID
    question: How do I fetch a few specific assets when I already know their IDs?
  - id: v4.delete.assets.ids
    intent: Delete assets
    question: How do I remove assets I no longer track?
  - id: v4.put.assets.id
    intent: Update an asset
    question: How do I change an asset's value or status?
  - id: v4.get.assets.id.linkedAssets
    intent: List assets linked to one asset
    question: Which other assets are linked to a given asset?
  - id: v4.post.assets.id.usages
    intent: Record usage for an asset
    question: How do I log that an asset is being used?
  phrasing_ops: 6
  slug: accela-assets-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: Condition assessments apply to assets that change or deteriorate over time. These assets may require a visual condition assessment to effectively manage their life cycle. Transaction records and docum
  name: Accela Assets/Assessments API
  phrasing_intents:
  - id: v4.post.assets.id.assessments
    intent: Record a condition assessment for an asset
    question: How do I record the condition of an asset after an inspection?
  phrasing_ops: 1
  slug: accela-assets-assessments-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: In addition to these asset properties, assets can also have custom attributes which are customized characteristics of assets, structures, and establishments. Asset custom attributes can be grouped int
  name: Accela Assets/Attributes API
  phrasing_intents:
  - id: getV4AssetsByIdAttributes
    intent: Get an asset's custom attribute values
    question: What custom attribute values are stored on a property asset?
  - id: v4.put.assets.id.attributes
    intent: Update an asset's custom attribute values
    question: How do I change the custom attribute values on an asset?
  - id: v4.get.assets.id.attributes.meta
    intent: Get metadata of an asset's custom attributes
    question: What metadata is configured for an asset's custom attributes?
  phrasing_ops: 3
  slug: accela-assets-attributes-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: Document collaterals can be attached to assets.
  name: Accela Assets/Documents API
  phrasing_intents:
  - id: v4.get.assets.assetId.documents
    intent: List documents attached to an asset
    question: What documents are attached to a city asset?
  - id: v4.post.assets.assetId.documents
    intent: Attach documents to an asset
    question: How do I attach photos or reports to a city asset?
  - id: v4.delete.assets.assetId.documents.documentIds
    intent: Delete documents from an asset
    question: Can I remove documents from an asset?
  phrasing_ops: 3
  slug: accela-assets-documents-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: Assets can be associated to transactional records when an asset assessment necessitates a service work order or if an application pertains to an agency asset.
  name: Accela Assets/Records API
  phrasing_intents:
  - id: v4.get.assets.records
    intent: Get records for assets
    question: Which records are attached to a set of assets?
  - id: v4.get.assets.assetId.records
    intent: Get all records for one asset
    question: How do I pull every record for a single asset?
  phrasing_ops: 2
  slug: accela-assets-records-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: API for batch API requests.
  name: Accela Batch API
  phrasing_intents:
  - id: v4.post.batch
    intent: Run several agency requests in one batch
    question: Can I send up to 25 different requests to multiple agencies in one call?
  phrasing_ops: 1
  slug: accela-batch-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: A citizen user designates a delegate by first sending them an invitation. The invited citizen users can accept or reject invitations. When the invited citizen users accept the invitation, they officia
  name: Accela Citizen Access Delegate Invitations API
  phrasing_intents:
  - id: v4.get.citizenaccess.citizens.invitations
    intent: List delegate invitations I received
    question: Which delegate requests have been sent to me?
  - id: v4.put.citizenaccess.citizens.invitation.id
    intent: Accept or reject a delegate invitation
    question: How do I accept a delegate request I was sent?
  phrasing_ops: 2
  slug: accela-citizen-access-delegate-invitations-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: description here
  name: Accela Citizen Access Delegate Management API
  phrasing_intents:
  - id: v4.get.citizenaccess.citizens.delegatePrivileges
    intent: List my citizen delegates' privileges
    question: Which permissions do the users I've authorized as delegates have?
  - id: v4.get.citizenaccess.citizens.delegates
    intent: List my citizen delegates
    question: Who am I currently delegating my account to?
  - id: v4.post.citizenaccess.citizens.delegates
    intent: Send delegate requests to citizen users
    question: How do I authorize another citizen user to act on my behalf?
  - id: v4.delete.citizenaccess.citizens.delegates.ids
    intent: Revoke my citizen delegates
    question: How do I take away someone's access to my account?
  phrasing_ops: 4
  slug: accela-citizen-access-delegate-management-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The **citizenaccess** API endpoints allow a logged-in Citizen Access user to register and manage his or her own account profile, status, and contacts.
  name: Accela Citizen Access Self-Registration API
  phrasing_intents:
  - id: v4.post.citizenaccess.register
    intent: Register a new citizen user
    question: How do I register a new citizen user with the agency?
  - id: v4.get.civicid.citizenaccess.profile
    intent: Get my citizen profile
    question: What profile information is stored for the citizen I'm logged in as?
  - id: v4.get.civicid.citizenaccess.contacts
    intent: List my citizen contacts
    question: Who are the contacts on my citizen account?
  - id: v4.post.civicid.citizenaccess.contacts
    intent: Add contacts to my citizen profile
    question: How do I add a contact to my citizen profile?
  - id: v4.delete.civicid.citizenaccess.contacts.ids
    intent: Delete contacts from my citizen profile
    question: How do I remove a contact from my citizen profile?
  phrasing_ops: 5
  slug: accela-citizen-access-self-registration-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: description here
  name: Accela Citizen Access User Management API
  phrasing_intents:
  - id: v4.get.citizenaccess.citizens
    intent: List citizen users I can see
    question: Which citizen users can an authorized agent see?
  - id: v4.post.citizenaccess.citizens
    intent: Add a citizen user
    question: How do I add a new citizen user to my account?
  - id: v4.put.citizens.id
    intent: Update a citizen user's profile
    question: How do I change a citizen user's email or phone number?
  - id: v4.get.citizenaccess.citizens.id.accounts
    intent: Check a citizen's account status
    question: What is the status of the accounts linked to a citizen user?
  - id: v4.put.citizenaccess.citizens.id.accounts
    intent: Update a citizen's account status
    question: How do I change the status of accounts a citizen user has?
  - id: v4.post.citizens.id.contacts
    intent: Add contacts to a citizen user
    question: How do I add contacts to a citizen user?
  - id: v4.delete.citizens.id.contacts.contactIds
    intent: Remove contacts from a citizen user
    question: How do I unlink contacts from a citizen user?
  - id: v4.put.citizens.id.password
    intent: Reset a citizen user's password
    question: How do I reset a citizen user's password?
  phrasing_ops: 9
  slug: accela-citizen-access-user-management-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The CivicId API from Accela — 3 operation(s) for civicid.
  name: Accela Civic ID API
  phrasing_intents:
  - id: getV4CivicidAccounts
    intent: List accounts linked to my Civic ID
    question: Which agency accounts are linked to my Civic ID login?
  - id: v4.post.civicid.accounts
    intent: Link an agency account to my Civic ID
    question: How do I link my agency user account to my Civic ID login?
  - id: v4.get.civicid.accounts.id
    intent: Get one linked account
    question: What are the details of one account linked to my Civic ID?
  - id: v4.delete.civicid.accounts.id
    intent: Unlink an account from my Civic ID
    question: How do I unlink an agency account from my Civic ID?
  - id: v4.get.civicid.profile
    intent: Get my Civic ID profile
    question: What profile information is stored for my Civic ID?
  phrasing_ops: 5
  slug: accela-civicid-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: '**Conditions** The system provides standard conditions for different record types(permits, licenses, inspections, and so forth). Depending on the condition, condition violations result in one of the f'
  name: Accela Conditions API
  phrasing_intents:
  - id: v4.get.conditions.standard
    intent: List standard conditions
    question: What standard conditions are available for a given type or severity?
  - id: v4.get.conditionApprovals.standard
    intent: List approval conditions
    question: Which conditions require approval before a permit can issue?
  phrasing_ops: 2
  slug: accela-conditions-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Contacts/Addresses API from Accela — 2 operation(s) for contacts/addresses.
  name: Accela Contacts/Addresses API
  phrasing_intents:
  - id: v4.get.contacts.id.addresses
    intent: List a contact's addresses
    question: What addresses are on file for a contact?
  - id: v4.post.contacts.id.addresses
    intent: Add an address to a contact
    question: How do I add a new address to a contact?
  - id: v4.put.contacts.contactId.addresses.id
    intent: Update a contact's address
    question: How do I change an address on a contact?
  phrasing_ops: 3
  slug: accela-contacts-addresses-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: A reference contact captures information about people or organizations involved in a business process. Contacts include licensed professionals, such as contractors, architects, engineers, and develope
  name: Accela Contacts API
  phrasing_intents:
  - id: v4.get.contacts
    intent: List reference contacts
    question: How do I find all the reference contacts in my system?
  - id: v4.post.contacts
    intent: Create a reference contact
    question: How do I add a new reference contact to the contact database?
  - id: v4.get.contacts.ids
    intent: Get reference contacts by ID
    question: How do I look up specific reference contacts by their IDs?
  - id: v4.delete.contacts.ids
    intent: Delete reference contacts
    question: How do I remove reference contacts from the system?
  - id: v4.put.contacts.id
    intent: Update a reference contact
    question: How do I change an existing reference contact's email or phone number?
  phrasing_ops: 5
  slug: accela-contacts-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Contacts/Conditions API from Accela — 2 operation(s) for contacts/conditions.
  name: Accela Contacts/Conditions API
  phrasing_intents:
  - id: v4.get.contacts.contactId.conditions
    intent: List a contact's conditions
    question: What conditions are on a contact?
  - id: v4.post.contacts.contactId.conditions
    intent: Add a condition to a contact
    question: How do I add a condition to a contact?
  - id: v4.delete.contacts.contactId.conditions.id
    intent: Delete a contact's condition
    question: How do I remove a condition from a contact?
  - id: v4.put.contacts.contactId.conditions.id
    intent: Update a contact's condition
    question: How do I change the expiration date of a condition on a contact?
  phrasing_ops: 4
  slug: accela-contacts-conditions-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Contacts/Custom Forms API from Accela — 3 operation(s) for contacts/custom forms.
  name: Accela Contacts/Custom Forms API
  phrasing_intents:
  - id: v4.get.contacts.id.customForms
    intent: List a contact's custom forms
    question: Which custom forms are on a contact's profile?
  - id: v4.put.contacts.id.customForms
    intent: Update a contact's custom forms
    question: How do I change the custom forms on a contact?
  - id: v4.get.contacts.id.customForms.meta
    intent: Get metadata for a contact's custom forms
    question: What does each custom form on a contact look like?
  - id: v4.get.contacts.id.customForms.formId.meta
    intent: Get metadata for a contact's custom form
    question: What fields make up a custom form on a licenced professional contact?
  phrasing_ops: 4
  slug: accela-contacts-custom-forms-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Contacts/Custom Tables API from Accela — 3 operation(s) for contacts/custom tables.
  name: Accela Contacts/Custom Tables API
  phrasing_intents:
  - id: v4.get.contacts.contactId.customTables
    intent: List a contact's custom tables
    question: Which custom tables are attached to a contact?
  - id: v4.put.contacts.contactId.customTables
    intent: Update a contact's custom tables
    question: How do I update the custom tables on a contact?
  - id: v4.get.contacts.contactId.customTables.meta
    intent: Get metadata for all of a contact's custom tables
    question: What metadata exists for every custom table on a contact?
  - id: v4.get.contacts.contactId.customTables.tableId.meta
    intent: Get metadata for a contact's custom table
    question: What is the metadata of a custom table on a business contact?
  phrasing_ops: 4
  slug: accela-contacts-custom-tables-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Contacts/Records API from Accela — 1 operation(s) for contacts/records.
  name: Accela Contacts/Records API
  phrasing_intents:
  - id: v4.get.contacts.id.records
    intent: List a contact's records
    question: What records are on file for a contact?
  phrasing_ops: 1
  slug: accela-contacts-records-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Documents API enables apps to upload and download documents, and attach a document to a record or inspection.
  name: Accela Documents API
  phrasing_intents:
  - id: v4.get.documents.documentIds
    intent: Get several documents by ID
    question: How do I fetch a batch of documents when I already have their IDs?
  - id: v4.get.documents.documentId.download
    intent: Download a document
    question: How do I download the actual file behind a document ID?
  - id: v4.put.documents.documentId
    intent: Update a document's details
    question: How do I change a document's category or status?
  - id: v4.get.documents.documentId.thumbnail
    intent: Get a thumbnail of an image document
    question: How do I get a thumbnail preview of an image document?
  phrasing_ops: 4
  slug: accela-documents-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: 'Filters are user queries that are stored in Civic Platform and enable users to find information easily. Filters are configured in Civic Platform''s Data Filter Portlet to display only the data that is '
  name: Accela Filters API
  phrasing_intents:
  - id: v4.get.filters
    intent: List saved search filters
    question: What saved searches have I saved in Civic Platform?
  - id: v4.post.filters.id.results
    intent: Run a saved search filter
    question: How do I run a saved search filter?
  phrasing_ops: 2
  slug: accela-filters-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Geocoding API provides geo-coded address information based on map services configured on [Construct Admin Portal](https://admin.accela.com) > Agencies > {Agency} > Agency Settings > GIS Settings.
  name: Accela Geocoding API
  phrasing_intents:
  - id: v4.get.geo.geocode.reverse
    intent: Reverse geocode coordinates to an address
    question: What address is located at a given latitude and longitude?
  phrasing_ops: 1
  slug: accela-geocoding-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Gis API from Accela — 1 operation(s) for gis.
  name: Accela Gis API
  phrasing_intents:
  - id: v4.get.gis.dynamic.themes
    intent: Get GIS dynamic themes for a service
    question: What dynamic map themes are available for a service?
  phrasing_ops: 1
  slug: accela-gis-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Inspections API from Accela — 15 operation(s) for inspections.
  name: Accela Inspections API
  phrasing_intents:
  - id: v4.get.inspections
    intent: List inspections
    question: Which inspections have been scheduled for a given inspector?
  - id: v4.get.inspections.ids
    intent: Get inspections by ID
    question: How do I fetch the details of specific inspections by their IDs?
  - id: v4.delete.inspections.ids
    intent: Delete inspections
    question: How do I delete inspections that were scheduled by mistake?
  - id: v4.get.inspections.availableDates
    intent: Get inspection scheduling dates
    question: What dates are available to schedule an inspection?
  - id: v4.get.inspections.checkAvailability
    intent: Check inspection availability
    question: Is an inspector available for a record's inspection type this month?
  - id: v4.post.inspections.schedule
    intent: Schedule an inspection
    question: How do I schedule an inspection for a record?
  - id: v4.put.inspections.id
    intent: Update an inspection
    question: How do I reschedule an inspection I already scheduled?
  - id: v4.put.inspections.id.reschedule
    intent: Reschedule an inspection
    question: How do I move an inspection to a new date and time?
  phrasing_ops: 17
  slug: accela-inspections-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Inspections/Checklists API from Accela — 2 operation(s) for inspections/checklists.
  name: Accela Inspections/Checklists API
  phrasing_intents:
  - id: v4.get.inspections.inspectionId.checklists
    intent: List checklists for an inspection
    question: What checklists are attached to an inspection?
  - id: v4.post.inspections.inspectionId.checklists
    intent: Create checklists for an inspection
    question: How do I add a checklist to an inspection?
  - id: v4.delete.inspections.inspectionId.checklists.ids
    intent: Delete checklists from an inspection
    question: Can I delete checklists from an inspection?
  phrasing_ops: 3
  slug: accela-inspections-checklists-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Inspections/Checklists/Checklist Items API from Accela — 6 operation(s) for inspections/checklists/checklist items.
  name: Accela Inspections/Checklists/Checklist Items API
  phrasing_intents:
  - id: v4.get.inspections.inspectionId.checklists.checklistId.checklistItems
    intent: List items on an inspection checklist
    question: What items are on a building inspection checklist?
  - id: v4.put.inspections.checklists.id.checklistItems
    intent: Update checklist items for a checklist
    question: How do I update the items on an inspection checklist?
  - id: v4.get.inspections.inspectionId.checklists.checklistId.checklistItems.checklistItemId.histories
    intent: Get an inspection checklist item's history
    question: Who changed a checklist item and when?
  - id: v4.get.inspections.inspectionId.checklists.checklistId.checklistItems.checklistItemId.statuses
    intent: Get the status history of an inspection item
    question: What was the audit trail of an inspection checklist item?
  - id: v4.get.inspections.inspectionId.checklists.checklistId.checklistItems.search
    intent: Search inspection checklist items
    question: How do I search an inspection checklist for a keyword?
  - id: v4.get.inspections.inspectionId.checklists.checklistId.checklistItems.checklistItemId.documents
    intent: List documents attached to a checklist item
    question: What documents are attached to an inspection checklist item?
  - id: v4.post.inspections.inspectionId.checklists.checklistId.checklistItems.checklistItemId.documents
    intent: Attach documents to a checklist item
    question: How do I attach photos or documents to an inspection checklist item?
  phrasing_ops: 7
  slug: accela-inspections-checklists-checklist-items-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Inspections/Checklists/Checklist Items/Custom Forms API from Accela — 3 operation(s) for inspections/checklists/checklist items/custom forms.
  name: Accela Inspections/Checklists/Checklist Items/Custom Forms API
  phrasing_intents:
  - id: v4.get.inspections.id.checklists.checklistId.checklistItems.checklistItemId.customForms
    intent: List custom forms on an inspection checklist item
    question: What custom forms are attached to a checklist item on an inspection?
  - id: v4.put.inspections.id.checklists.checklistId.checklistItems.checklistItemId.customForms
    intent: Update custom forms on an inspection checklist item
    question: How do I change the custom form values on an inspection checklist item?
  - id: v4.get.inspections.id.checklists.checklistId.checklistItems.checklistItemId.customForms.meta
    intent: Get custom form metadata for an inspection checklist item
    question: What custom form metadata is available for an inspection checklist item?
  - id: v4.get.inspections.id.checklists.checklistId.checklistItems.checklistItemId.customForms.formId.meta
    intent: Get a custom form's metadata
    question: What fields does a custom form on an inspection checklist item define?
  phrasing_ops: 4
  slug: accela-inspections-checklists-checklist-items-custom-forms-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Inspections/Checklists/Checklist Items/Custom Tables API from Accela — 4 operation(s) for inspections/checklists/checklist items/custom tables.
  name: Accela Inspections/Checklists/Checklist Items/Custom Tables API
  slug: accela-inspections-checklists-checklist-items-custom-tables-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Inspections/Condition Approvals API from Accela — 3 operation(s) for inspections/condition approvals.
  name: Accela Inspections/Condition Approvals API
  phrasing_intents:
  - id: v4.get.inspections.inspectionId.conditionApprovals
    intent: List an inspection's approval conditions
    question: What approval conditions apply to an inspection?
  - id: v4.post.inspections.inspectionId.conditionApprovals
    intent: Add approval conditions to an inspection
    question: How do I add conditions of approval to an inspection?
  - id: v4.get.inspections.inspectionId.conditionApprovals.id
    intent: Get an inspection approval condition
    question: What are the details of one approval condition on an inspection?
  - id: v4.put.inspections.inspectionId.conditionApprovals.id
    intent: Update an inspection approval condition
    question: How do I change the expiration date of an approval condition on an inspection?
  - id: v4.delete.inspections.inspectionId.conditionApprovals.ids
    intent: Delete approval conditions from an inspection
    question: How do I remove approval conditions from an inspection?
  phrasing_ops: 5
  slug: accela-inspections-condition-approvals-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Inspections/Conditions API from Accela — 4 operation(s) for inspections/conditions.
  name: Accela Inspections/Conditions API
  phrasing_intents:
  - id: v4.get.inspections.inspectionId.conditions
    intent: List conditions on an inspection
    question: What conditions apply to an inspection?
  - id: v4.post.inspections.inspectionId.conditions
    intent: Add conditions to an inspection
    question: How do I add a set of conditions to an inspection?
  - id: v4.get.inspections.inspectionId.conditions.id
    intent: Get one inspection condition
    question: What are the details of a single condition on an inspection?
  - id: v4.put.inspections.inspectionId.conditions.id
    intent: Update an inspection condition
    question: How do I change the status or comments on an inspection condition?
  - id: v4.delete.inspections.inspectionId.conditions.ids
    intent: Delete conditions from an inspection
    question: How do I remove conditions from an inspection?
  - id: v4.get.inspections.inspectionId.conditions.id.histories
    intent: Get the history of an inspection condition
    question: What changes have been made to a condition on an inspection?
  phrasing_ops: 6
  slug: accela-inspections-conditions-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Inspections/Documents API from Accela — 2 operation(s) for inspections/documents.
  name: Accela Inspections/Documents API
  phrasing_intents:
  - id: v4.get.inspections.inspectionId.documents
    intent: List documents attached to an inspection
    question: What documents are attached to an inspection?
  - id: v4.post.inspections.inspectionId.documents
    intent: Attach files to an inspection
    question: How do I attach documents to an inspection?
  - id: v4.delete.inspections.inspectionId.documents.ids
    intent: Delete documents from an inspection
    question: How do I remove files from an inspection?
  phrasing_ops: 3
  slug: accela-inspections-documents-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Inspections/Time Accounting API from Accela — 3 operation(s) for inspections/time accounting.
  name: Accela Inspections/Time Accounting API
  phrasing_intents:
  - id: v4.get.inspections.inspectionId.timeAccounting
    intent: List an inspection's time accounting entries
    question: How do I see the time spent on an inspection?
  - id: v4.post.inspections.inspectionId.timeAccounting
    intent: Add time accounting entries to an inspection
    question: How do I log hours worked on an inspection?
  - id: v4.put.inspections.inspectionId.timeAccounting.id
    intent: Update an inspection time accounting entry
    question: Can I change the hours or rate on an inspection time entry?
  - id: v4.delete.inspections.inspectionId.timeAccounting.ids
    intent: Delete inspection time accounting entries
    question: How do I remove time accounting entries from an inspection?
  phrasing_ops: 4
  slug: accela-inspections-time-accounting-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Inspectors API from Accela — 2 operation(s) for inspectors.
  name: Accela Inspectors API
  phrasing_intents:
  - id: v4.get.inspectors
    intent: List inspectors in the agency
    question: Who are the inspectors assigned to a department?
  - id: v4.get.inspectors.id
    intent: Get an inspector
    question: What are the details of one inspector?
  phrasing_ops: 2
  slug: accela-inspectors-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: 'An invoice fee can either be generated manually in the Civic Platform''s Payment Processing portlet or automatically if configured in Civic Platform Administration. The Invoice API enables apps to get '
  name: Accela Invoices API
  phrasing_intents:
  - id: v4.get.invoices.invoiceIds
    intent: Get invoice details by ID
    question: How do I look up the details of one or more invoices by their IDs?
  phrasing_ops: 1
  slug: accela-invoices-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: API for tracking vehicle mileage associated with inspections.
  name: Accela Mileage API
  phrasing_intents:
  - id: v4.post.mileage
    intent: Record a vehicle mileage entry for an inspector
    question: How do I log the miles an inspector drove on a given day?
  phrasing_ops: 1
  slug: accela-mileage-api
- baseURL: http://apis.accela.com
  baseurl_source: contract
  description: An owner defines an individual or entity related to a parcel so that the owner becomes the responsible party and point of contact for the parcel. The parcel owner must initiate or approve all work don
  name: Accela Owners API
  phrasing_intents:
  - id: v4.get.owners
    intent: List reference owners
    question: Which property owners are registered in my agency database?
  - id: v4.get.owners.id
    intent: Get a land owner
    question: What details are kept for a reference owner?
  - id: v4.get.owners.ownerId.conditions
    intent: List conditions on an owner
    question: What liens or conditions are on a property owner's account?
  phrasing_ops: 3
  slug: accela-owners-api
- baseURL: http://apis.accela.com
  baseurl_source: contract
  description: A parcel defines a piece of land with a specific location and legally defined boundaries. The county assessor's office typically maintains information about all land parcels within its jurisdiction an
  name: Accela Parcels API
  phrasing_intents:
  - id: v4.get.parcels
    intent: Find reference parcels by parcel number or owner
    question: How do I find the reference parcel for a given parcel number?
  - id: v4.get.parcels.id
    intent: Get a reference parcel
    question: What are the details of a specific reference parcel?
  - id: v4.get.parcels.id.addresses
    intent: List addresses attached to a parcel
    question: Which addresses are tied to a reference parcel?
  - id: v4.get.parcels.parcelId.owners
    intent: List owners of a parcel
    question: Who owns a given reference parcel?
  - id: v4.get.parcels.parcelId.conditions
    intent: List conditions on a parcel
    question: What conditions are recorded against a parcel?
  - id: v4.get.parcels.id.records
    intent: List records tied to a parcel
    question: Which records are associated with a reference parcel?
  - id: v4.delete.parcels.id.documents.ids
    intent: Delete documents attached to a parcel
    question: How do I remove documents attached to a parcel?
  phrasing_ops: 7
  slug: accela-parcels-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: Payments represent the acceptance of monetary funds submitted to the agency in relation to a transactional record. The system uses payments to invoice for services rendered and to create credit card t
  name: Accela Payments API
  phrasing_intents:
  - id: v4.post.payments.initialize
    intent: Initialize a payment transaction
    question: How do I start a payment for a permit or license before sending it to the payment processor?
  - id: v4.put.payments.id
    intent: Commit a payment to the record
    question: How does the payment processor send the final payment details back to Civic Platform?
  - id: v4.put.payments.paymentId.void
    intent: Void a payment
    question: How do I reverse a payment that was committed by mistake?
  - id: v4.get.transaction.fees
    intent: Get fees for a payment transaction
    question: What convenience fees were charged on a payment transaction?
  phrasing_ops: 4
  slug: accela-payments-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: A professional is a contractor, architect, engineer, developer, or associated organization. The system requires that all professionals be licensed. Similar to reference contacts, licensed professional
  name: Accela Professionals API
  phrasing_intents:
  - id: v4.get.professionals
    intent: List licensed professionals
    question: Which licensed professionals are registered in our agency database?
  - id: v4.get.professionals.ids
    intent: Get licensed professionals by ID
    question: How do I fetch specific licensed professionals by their IDs?
  - id: v4.delete.professionals.ids
    intent: Delete licensed professionals
    question: How do I remove licensed professionals from the database?
  - id: v4.post.professionals
    intent: Create a licensed professional
    question: How do I add a new licensed professional to the database?
  - id: v4.put.professionals.id
    intent: Update a licensed professional
    question: How do I update an existing licensed professional's record?
  - id: v4.put.professionals.id.custom.forms
    intent: Update a professional's custom forms
    question: How do I update the custom forms filled out by a licensed professional?
  - id: v4.put.professionals.id.template.forms
    intent: Update a professional's template forms
    question: How do I update the template forms a licensed professional uses?
  - id: v4.get.professionals.id.custom.forms.meta.data
    intent: Get a professional's custom form metadata
    question: What custom forms has a licensed professional filled out?
  phrasing_ops: 10
  slug: accela-professionals-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Professionals/Conditions API from Accela — 1 operation(s) for professionals/conditions.
  name: Accela Professionals/Conditions API
  phrasing_intents:
  - id: v4.get.professionals.id.conditions
    intent: List a licensed professional's conditions
    question: What conditions are on a licensed professional?
  phrasing_ops: 1
  slug: accela-professionals-conditions-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Professionals/Records API from Accela — 1 operation(s) for professionals/records.
  name: Accela Professionals/Records API
  phrasing_intents:
  - id: v4.get.professionals.id.records
    intent: List a professional's records
    question: Which records are associated with a licensed professional?
  phrasing_ops: 1
  slug: accela-professionals-records-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: Activities related to a record can be assigned to a staff member when the activities require further action, such as a follow-up inspection or service maintenance.
  name: Accela Records/Activities API
  phrasing_intents:
  - id: v4.get.records.recordId.activities
    intent: List a record's activities
    question: What has happened on a record over time?
  - id: v4.post.records.recordId.activities
    intent: Add an activity to a record
    question: How do I log a new task against a record?
  - id: v4.put.records.recordId.activities.id
    intent: Update a record activity
    question: How do I change the due date of a task on a record?
  phrasing_ops: 3
  slug: accela-records-activities-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: A record can have at least one associated address, such as the address of the application contact or the location of a permit application, service request, or work order.
  name: Accela Records/Addresses API
  phrasing_intents:
  - id: v4.get.records.recordId.addresses
    intent: List addresses on a record
    question: What addresses are linked to a property or application record?
  - id: v4.post.records.recordId.addresses
    intent: Add addresses to a record
    question: How do I add a mailing or site address to a record?
  - id: v4.put.records.recordId.addresses.id
    intent: Update an address on a record
    question: How do I change the street name or postal code on a record's address?
  - id: v4.delete.records.recordId.addresses.ids
    intent: Delete addresses from a record
    question: How do I remove an old address from a record?
  phrasing_ops: 4
  slug: accela-records-addresses-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Records/Addresses/Custom Forms API from Accela — 2 operation(s) for records/addresses/custom forms.
  name: Accela Records/Addresses/Custom Forms API
  phrasing_intents:
  - id: v4.get.records.recordId.addresses.addressId.customForms
    intent: Get custom forms on a record address
    question: What custom forms are attached to an address on a record?
  - id: v4.get.records.recordId.addresses.addressId.customForms.meta
    intent: Get custom form field metadata for an address
    question: What fields do the custom forms on a record address have?
  phrasing_ops: 2
  slug: accela-records-addresses-custom-forms-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: A record is a fundamental Civic Platform object that captures an agency's daily process tranactions, such as applications, permits, cases, licenses, service requests, and work orders.
  name: Accela Records API
  phrasing_intents:
  - id: v4.get.records
    intent: List all records
    question: What records exist in Civic Platform across all modules?
  - id: v4.post.records
    intent: Create a full record
    question: How do I create a new record from scratch?
  - id: v4.get.records.describe.create
    intent: See required fields to create a record type
    question: What fields does Civic Platform require to create a permit record?
  - id: v4.post.records.initialize
    intent: Save an incomplete application as a partial record
    question: Can I save an application I'm still filling out without submitting it?
  - id: v4.get.records.mine
    intent: List records assigned to me
    question: Which records are assigned to the logged-in user?
  - id: v4.delete.records.ids
    intent: Delete records
    question: How do I delete one or more records?
  - id: v4.get.records.ids
    intent: Get specific records by ID
    question: How do I fetch one or more records by their IDs?
  - id: v4.put.records.id
    intent: Update a record's details
    question: How do I change the status or balance on an existing record?
  phrasing_ops: 14
  slug: accela-records-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: A work order record is linked to assets that require inspection, repair service, or any kind of task that needs to be performed and tracked in the system.
  name: Accela Records/Assets API
  phrasing_intents:
  - id: v4.get.records.recordId.assets
    intent: List assets attached to a record
    question: Which assets are attached to a particular record?
  - id: v4.post.records.recordId.assets
    intent: Add assets to a record
    question: How do I attach new assets to a record?
  - id: v4.delete.records.recordId.assets.ids
    intent: Remove assets from a record
    question: How do I remove assets from a record?
  phrasing_ops: 3
  slug: accela-records-assets-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: A staff user can add comments regarding the record, or can choose from standard comments that have been configured for the agency.
  name: Accela Records/Comments API
  phrasing_intents:
  - id: v4.get.records.recordId.comments
    intent: List comments on a record
    question: What comments have been left on a planning record?
  - id: v4.post.records.recordId.comments
    intent: Add a comment to a record
    question: How do I add a comment to a record?
  - id: v4.put.records.recordId.comments.id
    intent: Update a comment on a record
    question: Can I edit a comment already on a record?
  - id: v4.delete.records.recordId.comments.ids
    intent: Delete comments from a record
    question: How do I remove comments from a record?
  phrasing_ops: 4
  slug: accela-records-comments-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Records/Condition Approvals API from Accela — 3 operation(s) for records/condition approvals.
  name: Accela Records/Condition Approvals API
  phrasing_intents:
  - id: v4.get.records.recordId.conditionApprovals
    intent: List approval conditions on a record
    question: What approval conditions are attached to a record?
  - id: v4.post.records.recordId.conditionApprovals
    intent: Add approval conditions to a record
    question: How do I attach new approval conditions to a record?
  - id: v4.get.records.recordId.conditionApprovals.id
    intent: Get one approval condition on a record
    question: What are the details of a single approval condition on a record?
  - id: v4.put.records.recordId.conditionApprovals.id
    intent: Update an approval condition on a record
    question: How do I change the expiration date of an approval condition?
  - id: v4.delete.records.recordId.conditionApprovals.ids
    intent: Delete approval conditions from a record
    question: How do I remove approval conditions from a record?
  phrasing_ops: 5
  slug: accela-records-condition-approvals-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: A condition is a requirement that you can apply to an application (or component of an application), that the application must fulfill to qualify for approval. Although conditions do not necessarily im
  name: Accela Records/Conditions API
  phrasing_intents:
  - id: v4.get.records.recordId.conditions
    intent: List conditions on a record
    question: What conditions are attached to a planning or building record?
  - id: v4.post.records.recordId.conditions
    intent: Add a condition to a record
    question: How do I add a new condition to a record?
  - id: v4.get.records.recordId.conditions.id
    intent: Get one condition on a record
    question: What are the details of a single condition on a record?
  - id: v4.put.records.recordId.conditions.id
    intent: Update a condition on a record
    question: How do I change the expiration date of a condition on a record?
  - id: v4.get.records.recordId.conditions.id.histories
    intent: Get the history of a record condition
    question: Who changed a condition on a record and when?
  - id: v4.delete.records.recordId.conditions.ids
    intent: Delete conditions from a record
    question: How do I remove conditions from a record?
  phrasing_ops: 6
  slug: accela-records-conditions-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: One or more reference contacts can be associated to an application or service request.
  name: Accela Records/Contacts API
  phrasing_intents:
  - id: v4.get.records.recordId.contacts
    intent: List contacts on a record
    question: Which contacts are associated with a permit record?
  - id: v4.post.records.recordId.contacts
    intent: Add contacts to a record
    question: How do I add new applicants or owners to a record?
  - id: v4.put.records.recordId.contacts.id
    intent: Update a contact on a record
    question: Can I change an applicant's phone number on a record?
  - id: v4.delete.records.recordId.contacts.ids
    intent: Remove contacts from a record
    question: How do I remove people from a record?
  - id: v4.get.records.recordId.contacts.contactId.addresses
    intent: List addresses for a contact on a record
    question: What addresses are on file for a contact on a record?
  - id: v4.post.records.recordId.contacts.contactId.addresses
    intent: Add addresses to a contact on a record
    question: How do I add a mailing address to a contact on a record?
  - id: v4.put.records.recordId.contacts.contactId.addresses.id
    intent: Update an address on a contact on a record
    question: Can I correct a mailing address on a contact's record?
  - id: v4.delete.records.recordId.contacts.contactId.addresses.ids
    intent: Remove addresses from a contact on a record
    question: How do I remove a mailing address from a contact on a record?
  phrasing_ops: 8
  slug: accela-records-contacts-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Records/Contacts/Custom Forms API from Accela — 3 operation(s) for records/contacts/custom forms.
  name: Accela Records/Contacts/Custom Forms API
  phrasing_intents:
  - id: v4.get.records.recordId.contacts.contactId.customForms
    intent: List a contact's custom forms on a record
    question: What custom forms are attached to a contact on a record?
  - id: v4.put.records.recordId.contacts.contactId.customForms
    intent: Update a contact's custom forms on a record
    question: How do I change the custom form values on a record contact?
  - id: v4.get.records.recordId.contacts.contactId.customForms.meta
    intent: Get custom forms metadata for a record contact
    question: What custom forms are available for a contact on a record?
  - id: v4.get.records.recordId.contacts.contactId.customForms.formId.meta
    intent: Get one custom form's metadata for a record contact
    question: What are the field definitions of a specific custom form on a contact?
  phrasing_ops: 4
  slug: accela-records-contacts-custom-forms-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Records/Contacts/Custom Tables API from Accela — 3 operation(s) for records/contacts/custom tables.
  name: Accela Records/Contacts/Custom Tables API
  phrasing_intents:
  - id: v4.get.records.recordId.contacts.contactId.customTables
    intent: List a contact's custom tables
    question: What custom tables are attached to a contact on a transactional record?
  - id: v4.put.records.recordId.contacts.contactId.customTables
    intent: Update a contact's custom tables
    question: How do I add, update or delete rows in a contact's custom table?
  - id: v4.get.records.recordId.contacts.contactId.customTables.meta
    intent: Get metadata of a contact's custom tables
    question: What column names and data types do a contact's custom tables have?
  - id: v4.get.records.recordId.contacts.contactId.customTables.tableId.meta
    intent: Get metadata of one custom table
    question: What columns does a specific custom table on a contact contain?
  phrasing_ops: 4
  slug: accela-records-contacts-custom-tables-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Records/Costs API from Accela — 2 operation(s) for records/costs.
  name: Accela Records/Costs API
  phrasing_intents:
  - id: v4.get.records.recordId.costs
    intent: Get costs on a record
    question: What costs are attached to a building permit record?
  - id: v4.delete.records.recordId.costs.ids
    intent: Delete costs from a record
    question: Can I remove several cost lines from a record at once?
  - id: v4.put.records.recordId.costs.id
    intent: Update a cost on a record
    question: How do I change the details of a cost already attached to an Accela record?
  phrasing_ops: 3
  slug: accela-records-costs-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Records/Custom Forms API from Accela — 3 operation(s) for records/custom forms.
  name: Accela Records/Custom Forms API
  phrasing_intents:
  - id: v4.get.records.recordId.customForms
    intent: List custom forms on a record
    question: Which custom forms are attached to a record?
  - id: v4.put.records.recordId.customForms
    intent: Update a record's custom forms
    question: How do I save custom form data on a record?
  - id: v4.get.records.recordId.customForms.meta
    intent: Get metadata for a record's custom forms
    question: What detailed metadata is stored for a record's custom forms?
  - id: v4.get.records.recordId.customForms.formId.meta
    intent: Get metadata for one specific custom form
    question: What does the metadata look like for a single custom form on a record?
  phrasing_ops: 4
  slug: accela-records-custom-forms-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Records/Custom Tables API from Accela — 4 operation(s) for records/custom tables.
  name: Accela Records/Custom Tables API
  phrasing_intents:
  - id: v4.get.records.recordId.customTables
    intent: List a record's custom tables
    question: Which custom tables are attached to a record?
  - id: v4.put.records.recordId.customTables
    intent: Update a record's custom tables
    question: How do I update the custom tables on a record?
  - id: v4.get.records.recordId.customTables.tableId
    intent: Get one custom table on a record
    question: How do I read a single custom table attached to a record?
  - id: v4.get.records.recordId.customTables.meta
    intent: Get metadata for a record's custom tables
    question: What metadata is stored about all custom tables on a record?
  - id: v4.get.records.recordId.customTables.tableId.meta
    intent: Get metadata for one custom table on a record
    question: What is the metadata for one specific custom table on a record?
  phrasing_ops: 5
  slug: accela-records-custom-tables-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Records/Documents API from Accela — 3 operation(s) for records/documents.
  name: Accela Records/Documents API
  phrasing_intents:
  - id: v4.get.records.recordId.documentCategories
    intent: List document categories for a record
    question: Which document types are attached to a record?
  - id: v4.get.records.recordId.documents
    intent: List documents on a record
    question: What documents are attached to a record?
  - id: v4.post.records.recordId.documents
    intent: Attach documents to a record
    question: How do I attach files to a record?
  - id: v4.delete.records.recordId.documents.documentIds
    intent: Delete documents from a record
    question: How do I remove documents from a record?
  phrasing_ops: 4
  slug: accela-records-documents-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Records/Fees API from Accela — 2 operation(s) for records/fees.
  name: Accela Records/Fees API
  phrasing_intents:
  - id: v4.get.records.recordId.fees
    intent: List fees on a record
    question: What fees are scheduled on a building permit record?
  - id: v4.post.records.recordId.fees
    intent: Charge fees on a record
    question: How do I add fees to a record?
  - id: v4.put.records.recordId.fees.estimate
    intent: Estimate fees for a record
    question: What will the fees cost for a record before I charge them?
  phrasing_ops: 3
  slug: accela-records-fees-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Records/Inspections API from Accela — 2 operation(s) for records/inspections.
  name: Accela Records/Inspections API
  phrasing_intents:
  - id: v4.get.records.recordId.inspections
    intent: List inspections scheduled for a record
    question: What inspections are scheduled for a building permit record?
  - id: v4.get.records.recordIds.inspectionTypes
    intent: List inspection types for records
    question: Which inspection types are available for a set of records?
  phrasing_ops: 2
  slug: accela-records-inspections-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Records/Invoices API from Accela — 1 operation(s) for records/invoices.
  name: Accela Records/Invoices API
  phrasing_intents:
  - id: v4.get.records.recordId.invoices
    intent: List a record's invoices
    question: What invoices are owed on a building permit record?
  - id: v4.post.records.recordId.invoices
    intent: Add or link invoices to a record
    question: How do I add new invoices to a permit record?
  phrasing_ops: 2
  slug: accela-records-invoices-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Records/Owners API from Accela — 3 operation(s) for records/owners.
  name: Accela Records/Owners API
  phrasing_intents:
  - id: v4.get.records.recordId.owners
    intent: List owners of a record
    question: Who is listed as an owner on a property record?
  - id: v4.post.records.recordId.owners
    intent: Add owners to a record
    question: How do I add a new owner to a record?
  - id: v4.put.records.recordId.owners.id
    intent: Update an owner on a record
    question: How do I change the phone number of an owner on a record?
  - id: v4.delete.records.recordId.owners.ids
    intent: Remove owners from a record
    question: How do I remove owners from a record?
  phrasing_ops: 4
  slug: accela-records-owners-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Records/Parcels API from Accela — 3 operation(s) for records/parcels.
  name: Accela Records/Parcels API
  phrasing_intents:
  - id: v4.get.records.recordId.parcels
    intent: List parcels on a record
    question: Which parcels are attached to a property record?
  - id: v4.post.records.recordId.parcels
    intent: Add a parcel to a record
    question: How do I add a new parcel to a property record?
  - id: v4.put.records.recordId.parcels.id
    intent: Update a parcel on a record
    question: How do I change the legal description of a parcel on a record?
  - id: v4.delete.records.recordId.parcels.ids
    intent: Remove parcels from a record
    question: How do I detach parcels from a property record?
  phrasing_ops: 4
  slug: accela-records-parcels-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Records/Part Transactions API from Accela — 2 operation(s) for records/part transactions.
  name: Accela Records/Part Transactions API
  phrasing_intents:
  - id: v4.get.records.recordId.partTransaction
    intent: Get a record's part transaction
    question: What part transaction is attached to a record?
  - id: v4.post.records.recordId.partTransaction
    intent: Create a part transaction on a record
    question: How do I add a part transaction to a record?
  - id: v4.delete.records.recordId.partTransaction.ids
    intent: Void part transactions on a record
    question: How do I void part transactions on a record?
  phrasing_ops: 3
  slug: accela-records-part-transactions-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Records/Payments API from Accela — 2 operation(s) for records/payments.
  name: Accela Records/Payments API
  phrasing_intents:
  - id: v4.get.records.recordId.payments
    intent: List payments on a record
    question: What payments have been made on a permit or application record?
  - id: v4.get.records.recordId.payments.paymentId
    intent: Get one payment on a record
    question: How do I look up a single payment on a record?
  phrasing_ops: 2
  slug: accela-records-payments-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Records/Professionals API from Accela — 3 operation(s) for records/professionals.
  name: Accela Records/Professionals API
  phrasing_intents:
  - id: v4.get.records.recordId.professionals
    intent: List professionals on a record
    question: Which licensed professionals are listed on a particular record?
  - id: v4.post.records.recordId.professionals
    intent: Add a professional to a record
    question: How do I associate a new licensed professional with a record?
  - id: v4.put.records.recordId.professionals.id
    intent: Update a professional on a record
    question: How do I change a professional's license number on a record?
  - id: v4.delete.records.recordId.professionals.ids
    intent: Remove professionals from a record
    question: How do I unlink professionals from a record without deleting them?
  phrasing_ops: 4
  slug: accela-records-professionals-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Records/Trust Accounts API from Accela — 1 operation(s) for records/trust accounts.
  name: Accela Records/Trust Accounts API
  phrasing_intents:
  - id: v4.get.records.recordId.trustAccounts
    intent: List trust accounts on a record
    question: Which trust accounts are on a property record?
  phrasing_ops: 1
  slug: accela-records-trust-accounts-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Records/Votes API from Accela — 2 operation(s) for records/votes.
  name: Accela Records/Votes API
  phrasing_intents:
  - id: v4.get.records.recordId.votes
    intent: List votes cast on a record
    question: How did each person vote on a public record?
  - id: v4.post.records.recordId.votes
    intent: Vote on a record
    question: How do I vote on a public record?
  - id: v4.get.records.recordId.votes.summary
    intent: Summarize votes on a record
    question: What is the total number of votes for and against a record?
  phrasing_ops: 3
  slug: accela-records-votes-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Records/Workflows API from Accela — 7 operation(s) for records/workflows.
  name: Accela Records/Workflows API
  phrasing_intents:
  - id: v4.get.records.recordId.workflowTasks
    intent: List workflow tasks on a record
    question: What workflow tasks are assigned to a permit record?
  - id: v4.get.records.recordId.workflowTasks.id
    intent: Get one workflow task on a record
    question: What is the status of a specific workflow task on a record?
  - id: v4.put.records.recordId.workflowTasks.id
    intent: Update a workflow task on a record
    question: How do I mark a workflow task on a record as approved?
  - id: v4.get.records.recordId.workflowTasks.id.statuses
    intent: List statuses of a workflow task
    question: What status history has a workflow task on a record gone through?
  - id: v4.get.records.recordId.workflowTasks.comments.histories
    intent: List workflow task comment histories
    question: Who commented on the workflow tasks for a record and when?
  - id: v4.get.records.recordId.workflowTasks.histories
    intent: Get workflow task history for a record
    question: How do I see the workflow task history for a record?
  - id: v4.get.records.recordId.workflowTasks.taskId.customForms
    intent: List custom forms for a workflow task
    question: What custom forms contain task-specific information for a workflow task?
  - id: v4.put.records.recordId.workflowTasks.taskId.customForms
    intent: Update custom forms for a workflow task
    question: How do I update the custom forms on a workflow task?
  phrasing_ops: 9
  slug: accela-records-workflows-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: Civic Platform provides a set of standard reports, developed with reporting tools such as Crystal Reports, Microsoft Reporting Services. The Reports API sends requests to the report server to create r
  name: Accela Reports API
  phrasing_intents:
  - id: v4.post.reports.reportId
    intent: Run a report
    question: How do I generate a report by its ID?
  phrasing_ops: 1
  slug: accela-reports-api
- baseURL: http://apis.accela.com
  baseurl_source: contract
  description: The Search API from Accela — 13 operation(s) for search.
  name: Accela Search API
  phrasing_intents:
  - id: v4.post.search.addresses
    intent: Search addresses
    question: How do I find an address by street name and postal code?
  - id: v4.post.search.agencies
    intent: Find agencies by location
    question: How do I find the local agency serving a given latitude and longitude?
  - id: v4.post.search.assets
    intent: Search assets by geolocation
    question: How do I find assets within a GIS area?
  - id: v4.get.search.global
    intent: Search records across the agency
    question: How do I search all records across my agency?
  - id: v4.post.search.assessments
    intent: Search condition assessments
    question: How do I find condition assessments assigned to a particular inspector?
  - id: v4.post.search.contacts
    intent: Search contacts
    question: How do I find a contact by email address?
  - id: v4.post.search.costs
    intent: Search cost items
    question: How do I find cost items by name or type?
  - id: v4.post.search.inspections
    intent: Search inspections
    question: How do I find inspections scheduled for a specific address?
  phrasing_ops: 13
  slug: accela-search-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Settings/Activities API from Accela — 3 operation(s) for settings/activities.
  name: Accela Settings/Activities API
  phrasing_intents:
  - id: v4.get.settings.activities.priorities
    intent: List activity priorities
    question: What priority levels can I assign to an activity?
  - id: v4.get.settings.activities.statuses
    intent: List activity statuses
    question: What activity statuses are set up for applications in Civic Platform?
  - id: v4.get.settings.activities.types
    intent: List activity types
    question: What activity types are configured?
  phrasing_ops: 3
  slug: accela-settings-activities-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Settings/Addresses API from Accela — 7 operation(s) for settings/addresses.
  name: Accela Settings/Addresses API
  phrasing_intents:
  - id: v4.get.settings.addresses.countries
    intent: List countries for addresses
    question: Which countries can I use in an address?
  - id: v4.get.settings.addresses.customForms
    intent: Get metadata for address custom forms
    question: What fields are in each address template?
  - id: v4.get.settings.addresses.states
    intent: List states for addresses
    question: Which states are available for addresses?
  - id: v4.get.settings.addresses.streetDirections
    intent: List street directions for addresses
    question: What street directions are available for addresses?
  - id: v4.get.settings.addresses.streetFractions
    intent: List street fractions for addresses
    question: Which street fractions are available for addresses?
  - id: v4.get.settings.addresses.streetSuffixes
    intent: List street suffixes for addresses
    question: Which street types like Road or Avenue are available for addresses?
  - id: v4.get.settings.addresses.unitTypes
    intent: List unit types for addresses
    question: Which unit types like unit or suite can I use in an address?
  phrasing_ops: 7
  slug: accela-settings-addresses-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Settings/Assessments API from Accela — 1 operation(s) for settings/assessments.
  name: Accela Settings/Assessments API
  phrasing_intents:
  - id: v4.get.settings.assessments.types
    intent: List condition assessment types
    question: What condition assessment types are configured in Civic Platform?
  phrasing_ops: 1
  slug: accela-settings-assessments-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Settings/Asset Types API from Accela — 5 operation(s) for settings/asset types.
  name: Accela Settings/Asset Types API
  phrasing_intents:
  - id: v4.get.settings.assettypes.classTypes
    intent: List asset class types
    question: What asset class types come out of the box in Civic Platform?
  - id: v4.get.settings.assettypes.ratingTypes
    intent: List asset rating types
    question: What asset rating types are configured?
  - id: v4.get.settings.assettypes.recordtypes
    intent: List record types for an asset type
    question: Which record types are configured for a given asset type?
  - id: v4.get.settings.assettypes.types
    intent: List asset types
    question: What asset types are configured in Civic Platform?
  - id: v4.get.settings.assettypes.usageTypes
    intent: List asset usage types
    question: What asset usage types are configured?
  phrasing_ops: 5
  slug: accela-settings-asset-types-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Settings/Assets API from Accela — 3 operation(s) for settings/assets.
  name: Accela Settings/Assets API
  phrasing_intents:
  - id: v4.get.settings.assets.groups
    intent: List asset groups
    question: What asset groups are configured in Civic Platform?
  - id: v4.get.settings.assets.sizeUnits
    intent: List asset size units
    question: Which size units can I use for asset records?
  - id: v4.get.settings.assets.statuses
    intent: List asset statuses
    question: What statuses can an asset record have?
  phrasing_ops: 3
  slug: accela-settings-assets-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Settings/Comments API from Accela — 2 operation(s) for settings/comments.
  name: Accela Settings/Comments API
  phrasing_intents:
  - id: v4.get.settings.comments
    intent: List standard comment groups and types
    question: What standard comment groups and types are available in Civic Platform?
  - id: v4.get.settings.comments.groups
    intent: List standard comment groups
    question: Which standard comment groups exist in the system?
  phrasing_ops: 2
  slug: accela-settings-comments-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Settings/Conditions API from Accela — 4 operation(s) for settings/conditions.
  name: Accela Settings/Conditions API
  phrasing_intents:
  - id: v4.get.settings.conditionApprovals.statuses
    intent: List condition approval statuses
    question: What statuses can a condition approval take?
  - id: v4.get.settings.conditions.priorities
    intent: List standard condition priorities
    question: What priorities are available for standard conditions?
  - id: v4.get.settings.conditions.statuses
    intent: List standard condition statuses
    question: What statuses can a standard condition have?
  - id: v4.get.settings.conditions.types
    intent: List standard condition types
    question: What condition types are available for standard conditions?
  phrasing_ops: 4
  slug: accela-settings-conditions-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Settings/Contacts API from Accela — 7 operation(s) for settings/contacts.
  name: Accela Settings/Contacts API
  phrasing_intents:
  - id: v4.get.settings.contacts.preferredChannels
    intent: List contact preferred channels
    question: Which preferred channels can I use when contacting a person?
  - id: v4.get.settings.contacts.races
    intent: List contact races
    question: What races are available for a contact?
  - id: v4.get.settings.contacts.relations
    intent: List contact relations
    question: What relations can I assign to a contact?
  - id: v4.get.settings.contacts.salutations
    intent: List contact salutations
    question: Which salutations are available for a contact?
  - id: v4.get.settings.contacts.types
    intent: List contact types
    question: What contact types are configured in Civic Platform?
  - id: v4.get.settings.contacts.types.id.customForms
    intent: List custom forms for a contact type
    question: Which custom forms are defined for a contact type?
  - id: v4.get.settings.contacts.types.id.customTables
    intent: List custom tables for a contact type
    question: What custom tables are defined for a contact type?
  phrasing_ops: 7
  slug: accela-settings-contacts-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Settings/Costs API from Accela — 6 operation(s) for settings/costs.
  name: Accela Settings/Costs API
  phrasing_intents:
  - id: v4.get.settings.costs.accounts
    intent: List cost accounts
    question: Which cost accounts are set up for fees in my agency?
  - id: v4.get.settings.costs.factors
    intent: List cost factors
    question: What cost factors are configured for fees?
  - id: v4.get.settings.costs.types
    intent: List cost types
    question: What cost types are defined for fees?
  - id: v4.get.settings.costs.types.typeName.items
    intent: List items of a cost type
    question: What items belong to a particular cost type?
  - id: v4.get.settings.costs.unitTypes
    intent: List cost unit types
    question: What unit types are available for costs?
  - id: v4.post.settings.costs.types.items
    intent: Search cost type items
    question: Can I search cost type items with a query?
  phrasing_ops: 6
  slug: accela-settings-costs-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Settings/Departments API from Accela — 2 operation(s) for settings/departments.
  name: Accela Settings/Departments API
  phrasing_intents:
  - id: v4.get.settings.departments
    intent: List agency departments
    question: Which departments exist in the agency?
  - id: v4.get.settings.departments.id.staffs
    intent: List staff in a department
    question: Who are the staff members in a given department?
  phrasing_ops: 2
  slug: accela-settings-departments-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Settings/Documents API from Accela — 6 operation(s) for settings/documents.
  name: Accela Settings/Documents API
  phrasing_intents:
  - id: v4.get.documents.types
    intent: List document types and groups
    question: What document types and groups are configured in Civic Platform?
  - id: v4.post.settings.documents.folders
    intent: Create document folders
    question: How do I add new document folders to the system?
  - id: v4.put.settings.documents.folders
    intent: Update document folders
    question: How do I rename or reorganize existing document folders?
  - id: v4.delete.settings.documents.folders.ids
    intent: Delete document folders
    question: How do I delete several document folders at once?
  - id: v4.get.settings.documents.categories
    intent: List document categories
    question: What document categories are available for my agency?
  - id: v4.get.settings.documents.folderGroups
    intent: List folder groups
    question: Which folder groups exist in the document settings?
  - id: v4.put.settings.documents.folderGroups
    intent: Update folder groups
    question: How do I change the settings of existing folder groups?
  - id: v4.get.settings.documents.folders.groupId
    intent: List folders in a folder group
    question: What folders belong to a particular folder group?
  phrasing_ops: 8
  slug: accela-settings-documents-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Settings/Drilldowns API from Accela — 1 operation(s) for settings/drilldowns.
  name: Accela Settings/Drilldowns API
  phrasing_intents:
  - id: v4.get.settings.drillDowns.drillId
    intent: Get values for a drilldown field
    question: What values populate a drilldown field in a form?
  phrasing_ops: 1
  slug: accela-settings-drilldowns-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Settings/Inspections API from Accela — 12 operation(s) for settings/inspections.
  name: Accela Settings/Inspections API
  phrasing_intents:
  - id: v4.get.settings.inspections.checklists
    intent: List inspection checklists
    question: What inspection checklists can I use for an inspection?
  - id: v4.get.settings.inspections.checklists.ids
    intent: Get specific inspection checklists
    question: How do I fetch several inspection checklists by ID?
  - id: v4.get.settings.inspections.checklists.checklistId.checklistItems.checklistItemId.customForms
    intent: List custom forms for a checklist item
    question: Which custom forms are attached to a checklist item?
  - id: v4.get.settings.inspections.checklists.checklistId.checklistItems.checklistItemId.customTables
    intent: List custom tables for a checklist item
    question: Which custom tables are defined for a checklist item?
  - id: v4.get.settings.inspections.checklistsGroups
    intent: List inspection checklist groups
    question: What groups are inspection checklists organized into?
  - id: v4.get.settings.inspections.checklists.statuses
    intent: List inspection checklist statuses
    question: What statuses can inspection checklists be in?
  - id: v4.get.settings.inspections.types
    intent: List inspection types
    question: What inspection types are available?
  - id: v4.get.settings.inspections.types.ids
    intent: Get specific inspection types
    question: How do I fetch several inspection types by ID?
  phrasing_ops: 12
  slug: accela-settings-inspections-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Settings/Modules API from Accela — 1 operation(s) for settings/modules.
  name: Accela Settings/Modules API
  phrasing_intents:
  - id: v4.get.settings.modules
    intent: List Civic Platform modules
    question: Which modules are available in Civic Platform?
  phrasing_ops: 1
  slug: accela-settings-modules-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Settings/Owners API from Accela — 1 operation(s) for settings/owners.
  name: Accela Settings/Owners API
  phrasing_intents:
  - id: v4.get.settings.owners.customForms
    intent: Get owner custom form metadata
    question: What field metadata is available for owner custom forms?
  phrasing_ops: 1
  slug: accela-settings-owners-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Settings/Parcels API from Accela — 1 operation(s) for settings/parcels.
  name: Accela Settings/Parcels API
  phrasing_intents:
  - id: v4.get.settings.parcels.customForms
    intent: Get parcel custom form metadata
    question: What fields are in each parcel custom form template?
  phrasing_ops: 1
  slug: accela-settings-parcels-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Settings/Parts API from Accela — 2 operation(s) for settings/parts.
  name: Accela Settings/Parts API
  phrasing_intents:
  - id: v4.get.settings.parts.locations
    intent: List part locations
    question: Which locations are set up for parts in Civic Platform?
  - id: v4.get.settings.parts.types
    intent: List part types
    question: What part types are configured in the settings?
  phrasing_ops: 2
  slug: accela-settings-parts-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Settings/Pick Lists API from Accela — 2 operation(s) for settings/pick lists.
  name: Accela Settings/Pick Lists API
  phrasing_intents:
  - id: v4.get.settings.pickLists
    intent: List all pick lists
    question: Which pick lists are defined in Civic Platform?
  - id: v4.get.settings.pickLists.id
    intent: Get one pick list
    question: What values are in a specific pick list?
  phrasing_ops: 2
  slug: accela-settings-pick-lists-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Settings/Priorities API from Accela — 1 operation(s) for settings/priorities.
  name: Accela Settings/Priorities API
  phrasing_intents:
  - id: v4.get.settings.priorities
    intent: List priority codes
    question: What priority codes are available for service requests?
  phrasing_ops: 1
  slug: accela-settings-priorities-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Settings/Professsionals API from Accela — 3 operation(s) for settings/professsionals.
  name: Accela Settings/Professsionals API
  phrasing_intents:
  - id: v4.get.settings.professionals.licenseBoards
    intent: List professional license boards
    question: Which license boards are configured for professionals?
  - id: v4.get.settings.professionals.salutations
    intent: List professional salutations
    question: What salutations are available for professionals?
  - id: v4.get.settings.professionals.types
    intent: List professional license types
    question: What license types exist for professionals?
  phrasing_ops: 3
  slug: accela-settings-professsionals-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Settings/Records API from Accela — 8 operation(s) for settings/records.
  name: Accela Settings/Records API
  phrasing_intents:
  - id: v4.get.settings.records.constructionTypes
    intent: List construction types for records
    question: What construction types can a record type have?
  - id: v4.get.settings.records.expirationStatuses
    intent: List record expiration statuses
    question: What expiration statuses can records use?
  - id: v4.get.settings.records.types
    intent: List record types
    question: What record types are configured?
  - id: v4.get.settings.records.types.recordTypeId.assetTypes
    intent: List asset types for a record type
    question: Which asset types are allowed for a record type?
  - id: v4.get.settings.records.types.id.customForms
    intent: List custom forms for a record type
    question: Which custom forms are defined for a record type?
  - id: v4.get.settings.records.types.id.customTables
    intent: List custom tables for a record type
    question: Which custom tables are defined for a record type?
  - id: v4.get.settings.records.types.id.fees.schedules
    intent: List fee schedules for a record type
    question: What fee schedules are available for a record type?
  - id: v4.get.settings.records.types.id.statuses
    intent: List statuses for a record type
    question: What statuses can a record type use?
  phrasing_ops: 8
  slug: accela-settings-records-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Settings/Reports API from Accela — 3 operation(s) for settings/reports.
  name: Accela Settings/Reports API
  phrasing_intents:
  - id: v4.get.settings.reports.categories
    intent: List report categories
    question: What report categories are available in Civic Platform?
  - id: v4.get.settings.reports.definitions
    intent: List report definitions
    question: Which report definitions exist in Civic Platform?
  - id: v4.get.settings.reports.definitions.reportId
    intent: Get a report definition
    question: What are the settings of a specific report?
  phrasing_ops: 3
  slug: accela-settings-reports-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: The Settings/Time Accounting API from Accela — 2 operation(s) for settings/time accounting.
  name: Accela Settings/Time Accounting API
  phrasing_intents:
  - id: v4.get.settings.timeAccounting.groups
    intent: List time accounting groups
    question: What time accounting groups are set up for time tracking?
  - id: v4.get.settings.timeAccounting.types
    intent: List time accounting types for a group
    question: What time accounting types exist for a given group?
  phrasing_ops: 2
  slug: accela-settings-time-accounting-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: Shopping carts allow public users to add and manage multiple record payment transactions.A shopping cart contains attributes indicating the payment processing type and whether the shopping cart item i
  name: Accela Shopping Carts API
  phrasing_intents:
  - id: v4.get.shoppingCart
    intent: List all shopping carts
    question: Which shopping carts exist in the system?
  - id: v4.post.shoppingCart
    intent: Create a shopping cart
    question: How do I create a new shopping cart?
  - id: v4.get.shoppingCart.ids
    intent: Get shopping carts by id
    question: What is stored in specific shopping carts?
  - id: v4.delete.shoppingCart.ids
    intent: Delete shopping carts
    question: How do I remove shopping carts?
  - id: v4.put.shoppingCart.id
    intent: Update a shopping cart
    question: How do I mark a shopping cart as paid now?
  phrasing_ops: 5
  slug: accela-shopping-carts-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: For general time accounting, Civic Platform provides the ability for employees to record the amount of time spent in performing their daily tasks, the descriptions and costs of materials used while pe
  name: Accela Time Accounting API
  phrasing_intents:
  - id: v4.get.timeAccounting
    intent: List time accounting records
    question: Can I pull all time accounting entries for a project?
  - id: v4.post.timeAccounting
    intent: Create a time accounting record
    question: How do I record time spent on an enforcement action?
  - id: v4.delete.timeAccounting.ids
    intent: Delete time accounting records
    question: Can I remove time accounting entries I entered by mistake?
  - id: v4.put.timeAccounting.id
    intent: Update a time accounting record
    question: Can I change the duration or rate on a time entry?
  phrasing_ops: 4
  slug: accela-time-accounting-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: Agency customers can deposit money into a trust account that the customer can drawn from when they need to pay fees for an application. This is helpful for customers that have a large amount of work t
  name: Accela Trust Accounts API
  phrasing_intents:
  - id: v4.get.trustAccounts
    intent: List trust accounts
    question: Which trust accounts hold funds for my projects?
  phrasing_ops: 1
  slug: accela-trust-accounts-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: '**Agency Users** Although "users" is a broad and general term, the Accela API''s User object (user API resource) represents the agency user. An agency user is a staff member of the agency who logs in t'
  name: Accela Users API
  phrasing_intents:
  - id: v4.get.users
    intent: List agency users
    question: How do I list all users in an agency?
  - id: v4.get.users.me
    intent: Get my own user account
    question: What are my own user account details?
  - id: v4.get.users.user_id.groups
    intent: List groups a user belongs to
    question: Which user groups does a given user belong to?
  phrasing_ops: 3
  slug: accela-users-api
- baseURL: https://apis.accela.com
  baseurl_source: declared
  description: '**Workflow Tasks** A workflow is a sequence of tasks that agency users follow to process a record. When a user submits a new application, the system creates a record of a certain record type and launc'
  name: Accela Workflows API
  phrasing_intents:
  - id: v4.get.workflowTasks.mine
    intent: List my workflow tasks
    question: What workflow tasks are assigned to me?
  phrasing_ops: 1
  slug: accela-workflows-api
- baseURL: https://www.civicdata.com/api/3
  baseurl_source: declared
  description: The Oauth2 API from Accela — 3 operation(s) for oauth2.
  name: Accela Oauth2 API
  phrasing_intents:
  - id: oauth2.authorize
    intent: Start the OAuth2 authorization code flow
    question: How do I get an authorization code for a citizen app?
  - id: oauth2.token
    intent: Exchange an authorization code for an access token
    question: How do I turn an authorization code into an access token?
  - id: oauth2.tokeninfo
    intent: Validate an access token
    question: Is this access token still valid?
  phrasing_ops: 3
  slug: accela-oauth2-api
- baseURL: https://www.civicdata.com/api/3
  baseurl_source: declared
  description: The Document Review API supports integration of the Civic Platform's Electronic Document Review ("EDR") feature with third-party document review tools.
  name: Accela Document Review API
  phrasing_intents:
  - id: v4.post.documentReview.records.recordId.documents
    intent: Attach a document report to a record
    question: How does a third-party document review tool send a correction notice to Civic Platform?
  - id: v4.post.documentReview.records.recordId.documents.documentId.checkin
    intent: Check in a reviewed document
    question: How do I check in a document file with review comments back to Civic Platform?
  - id: v4.post.documentReview.documents.documentId.comments
    intent: Add a comment to a document
    question: How do I leave a comment on a document being reviewed?
  - id: v4.get.documentReview.documents.documentId.comments.commentIds.
    intent: Get comments on a document
    question: What comments exist on a document?
  - id: v4.delete.documentReview.documents.documentId.comments.commentIds
    intent: Delete comments from a document
    question: How do I remove comments from a document?
  - id: v4.put.documentReview.documents.documentId.comments.commentId
    intent: Update a document comment
    question: How do I change the status of a comment on a document?
  - id: v4.put.documentReview.documents.documentId.tasks.id.
    intent: Update a document review task status
    question: How do I sync a document review task's status with Civic Platform?
  phrasing_ops: 7
  slug: accela-document-review-api
artifact_total: 120
common:
- group: other
  href: https://artifacts.apis.io/accela/capabilities/accela-capability-edges.yml
  title: Accela Business Capability Map
  type: CapabilityMap
  url: capabilities/accela-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/accela/overlays/accela-records-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/accela-records-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/accela/security/accela-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/accela-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.accela.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.accela.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.accela.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.accela.com/docs/api_reference/api-index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.accela.com/docs/construct-gettingStarted.html
- group: operate
  title: ''
  type: Support
  url: https://www.accela.com/services/technical-support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://success.accela.com/s/
- group: company
  title: ''
  type: Blog
  url: https://www.accela.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.accela.com/blog/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Accela-Inc
- group: start
  title: ''
  type: SignUp
  url: https://developer.accela.com/Register/Register
- group: start
  title: ''
  type: Login
  url: https://developer.accela.com/Login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.accela.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.accela.com/privacy-policy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.accela.com/docs/construct_api_v4_rel_notes.html
- group: operate
  href: https://artifacts.apis.io/accela/changelog/accela-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/accela-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.accela.com/civic-platform/security/
- group: agent
  href: https://artifacts.apis.io/accela/llms/accela-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/accela-llms.txt
- group: agent
  href: https://artifacts.apis.io/accela/well-known/accela-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/accela-well-known.yml
- group: auth
  href: https://artifacts.apis.io/accela/authentication/accela-authentication.yml
  title: ''
  type: Authentication
  url: authentication/accela-authentication.yml
- group: auth
  href: https://artifacts.apis.io/accela/scopes/accela-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/accela-scopes.yml
- group: design
  href: https://artifacts.apis.io/accela/conventions/accela-conventions.yml
  title: ''
  type: Conventions
  url: conventions/accela-conventions.yml
- group: design
  href: https://artifacts.apis.io/accela/errors/accela-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/accela-problem-types.yml
- group: design
  href: https://artifacts.apis.io/accela/lifecycle/accela-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/accela-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/accela/conformance/accela-conformance.yml
  title: ''
  type: Conformance
  url: conformance/accela-conformance.yml
- group: design
  href: https://artifacts.apis.io/accela/data-model/accela-data-model.yml
  title: ''
  type: DataModel
  url: data-model/accela-data-model.yml
- group: build
  href: https://artifacts.apis.io/accela/packages/accela-packages.yml
  title: ''
  type: Packages
  url: packages/accela-packages.yml
- group: build
  href: https://artifacts.apis.io/accela/packages/accela-packages.yml
  title: ''
  type: SDKs
  url: packages/accela-packages.yml
- group: start
  href: https://artifacts.apis.io/accela/sandbox/accela-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/accela-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/accela/plans/accela-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/accela-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/accela/rate-limits/accela-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/accela-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/accela/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/accela/components/accela-components.yml
  title: ''
  type: Components
  url: components/accela-components.yml
- group: commercial
  href: https://artifacts.apis.io/accela/terms/accela-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/accela-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/accela/privacy/accela-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/accela-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/accela/compliance/accela-compliance.yml
  title: ''
  type: Attestations
  url: compliance/accela-compliance.yml
- group: other
  href: https://artifacts.apis.io/accela/eligibility/accela-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/accela-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/accela/data-license/accela-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/accela-data-license.yml
created: '2026-09-06'
description: Accela is a San Ramon, California govtech company whose cloud Civic Platform runs permitting, planning, licensing, code enforcement, inspections, asset management and citizen service requests for state and local government agencies worldwide. Its public developer surface is the Accela Construct API (V4) — a 417-operation REST API served from apis.accela.com and documented as fifteen Swagger 2.0 documents on the Accela Developer Portal, covering records, inspections, contacts and professionals, addresses/parcels/owners, assets and assessments, documents, payments and shopping carts, reports, search, citizens, CivicID and platform settings. Access is OAuth 2.0 against auth.accela.com with agency- and environment-scoped tokens, and every request is bound to a specific government tenant through the x-accela-agency and x-accela-environment headers.
finops:
- has_sources: true
  method: derived
  name: Accela Finops
  primary_unit: ''
  service_category: ''
  slug: accela-finops
  template: true
image: https://www.accela.com/wp-content/uploads/2026/07/AccelaLogo-website.webp
layout: provider
modified: '2026-09-06'
name: Accela
nav: Providers
network: true
overview: 'Accela publishes 30 API contracts, indexed on the [APIs.io](https://apis.io/) network as 109 APIs, including AA Version API, Addresses API, Agencies API, and 106 more. Tagged areas include GovTech, Government, Permitting, Licensing, and Code Enforcement.


  The Accela catalog on APIs.io includes 1 Spectral governance ruleset.


  Accela''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, changelog, and 34 more developer resources.'
plans:
- name: Accela Plans Pricing
  plan_count: 0
  slug: accela-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Accela Rate Limits
  slug: accela-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Accela API Rules
  rule_count: 49
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 20
  slug: accela-rules
scopes:
- name: Accela Scopes
  scope_count: 32
  slug: accela-scopes
  summary_line: 32 scopes · authorization_code/implicit/password
score:
  band: strong
  composite: 56.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.5
      facet: regulatory
      mean: 13.3
      score: 43.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.98
  coverage:
    artifact_dirs: 39
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 54.1
    developer_ergonomics: 71.5
    discoverability: 78.6
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 108
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 43.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/accela/accela-2026-10-11T092503.png
security:
- kind: authentication
  name: Accela Authentication
  slug: accela-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Accela Domain Security
  slug: accela-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: accela-lookup-permits-at-an-address
  slug: accela-lookup-permits-at-an-address
  url: https://artifacts.apis.io/accela/skills/accela-lookup-permits-at-an-address.md
- name: accela-pay-permit-fees
  slug: accela-pay-permit-fees
  url: https://artifacts.apis.io/accela/skills/accela-pay-permit-fees.md
- name: accela-schedule-an-inspection
  slug: accela-schedule-an-inspection
  url: https://artifacts.apis.io/accela/skills/accela-schedule-an-inspection.md
- name: accela-submit-a-permit-application
  slug: accela-submit-a-permit-application
  url: https://artifacts.apis.io/accela/skills/accela-submit-a-permit-application.md
slug: accela
tags:
- GovTech
- Government
- Permitting
- Licensing
- Code Enforcement
- Inspection
- Asset Management
- Citizen Engagement
- Land Management
- Civic Platform
- Public Sector
- Software-as-a-Service
website: https://www.accela.com/
---
