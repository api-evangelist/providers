---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.2
  scored_at: '2026-12-26'
api_count: 13
apis:
- description: The University's own API developer portal and gateway — a self-hosted Gravitee API Management deployment. The portal REST API answers anonymously and is, in practice, the University's API discovery su
  name: University of Helsinki API Portal (Gravitee)
  slug: api-gateway
- description: SBOM upload to the University's Dependency Track instance from external networks. Public and running in the portal, but publishes no OpenAPI page, so no contract is stored here.
  name: Dependency Track
  slug: dependency-track
- description: Liferay headless delivery API for Flamma, the staff intranet, distributed through the University gateway. No OpenAPI page is published; the upstream contract is Liferay's.
  name: Flamma Liferay Headless API
  slug: flamma-liferay-headless
- description: Authenticated access to the Drupal JSON:API behind the internal guide, covering published and unpublished content. No OpenAPI page is published.
  name: Internal Guide CMS JSON-API
  slug: internal-guide-cms
- description: Public HAL REST API for Helda, the University's open institutional repository, running DSpace 7.6.2. Discovery/search, items, collections, communities and the metadata registry are all readable anonym
  name: Helda DSpace REST API
  slug: helda-rest
- description: OAI-PMH 2.0 harvesting endpoint for Helda. Identify returns repositoryName "Helda" with an earliest datestamp of 1976-05-13, and ListMetadataFormats returns fourteen prefixes — oai_dc, qdc, qdc_helda,
  name: Helda OAI-PMH Metadata Interface
  slug: helda-oai
- description: 'A SECOND, separate DSpace deployment — datakatalogi.helsinki.fi, running DSpace 9.0 with dspaceName "HyDatacatalogue" — cataloguing research DATA rather than publications. New: its OAI earliest datest'
  name: HY Data Catalogue DSpace REST API
  slug: datakatalogi-rest
- description: OAI-PMH 2.0 endpoint for the HY Data Catalogue. Identify returns repositoryName "HyDatacatalogue", adminEmail datakatalogi@helsinki.fi, granularity YYYY-MM-DDThh:mm:ssZ. Institution-operated and anony
  name: HY Data Catalogue OAI-PMH Interface
  slug: datakatalogi-oai
- description: OAI-PMH 2.0 endpoint for Editori, the University's open publishing service (PKP Open Journal Systems). Identify returns repositoryName "Editori - Avoimen julkaisemisen palvelu", adminEmail editori@hel
  name: Editori (journals.helsinki.fi) OAI-PMH Interface
  slug: editori-oai
- description: 'The University''s identity provider at login.helsinki.fi, machine-readable twice over. SAML: GET /idp/shibboleth returns an EntityDescriptor with entityID https://login.helsinki.fi/shibboleth, an IDPSS'
  name: HY Login Service — Shibboleth IdP + OpenID Connect
  slug: identity-provider
- description: TENANT RELATIONSHIP, NOT A UNIVERSITY CONTRACT. The University runs its own instance of Sisu, the student information system built by Funidata Oy and shared across Finnish universities, at sisu.helsin
  name: Sisu (Kori) Student Information System — University of Helsinki tenant
  slug: sisu-kori
- description: TENANT RELATIONSHIP. researchportal.helsinki.fi is an Elsevier Pure deployment (the page markup identifies Pure and Elsevier directly). It is the University's research information system and its conte
  name: University of Helsinki Research Portal — Elsevier Pure tenant
  slug: research-portal
- description: TENANT RELATIONSHIP. helka.helsinki.fi redirects to an Ex Libris Primo discovery interface with view identifier 358UOH_INST:VU1. Library discovery is the surface class that is almost always a vendor's
  name: Helka Library Discovery — Ex Libris Primo tenant
  slug: helka
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The AllNodeAttributes API from University of Helsinki — 1 operation(s) for allnodeattributes.
  name: University of Helsinki All Node Attributes API
  phrasing_intents:
  - id: getAllNodeAttributes
    intent: Fetch all nodes' attributes
    question: Can I get every attribute of every node in one call?
  phrasing_ops: 1
  slug: university-of-helsinki-allnodeattributes-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The AllSuccessorsAndPredecessors API from University of Helsinki — 1 operation(s) for allsuccessorsandpredecessors.
  name: University of Helsinki All Successors And Predecessors API
  phrasing_intents:
  - id: getAllSuccessorsAndPredecessors
    intent: List all successors and predecessors of an organisation
    question: Which organisations are successors or predecessors of a given organisation?
  phrasing_ops: 1
  slug: university-of-helsinki-allsuccessorsandpredecessors-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Annotations API from University of Helsinki — 3 operation(s) for annotations.
  name: University of Helsinki Annotations API
  phrasing_intents:
  - id: AnnotationsController_getTags
    intent: List annotation tags
    question: What tags can I use when annotating species observations?
  - id: AnnotationsController_getPage
    intent: List annotations for a root observation
    question: How do I see annotations made on a particular observation?
  - id: AnnotationsController_create
    intent: Create an annotation on an observation
    question: How do I tag a species observation with a new annotation?
  - id: AnnotationsController_delete
    intent: Delete an annotation
    question: How do I remove an annotation I added by mistake?
  phrasing_ops: 4
  slug: university-of-helsinki-annotations-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: dawasync API rest service
  name: University of Helsinki /api API
  phrasing_intents:
  - id: verb84
    intent: View the ethics professor view
    question: How do I open the ethics professor view in dawaan?
  - id: verb85
    intent: View the Power BI audit report
    question: How do I open the Power BI audit report in dawaan?
  phrasing_ops: 2
  slug: university-of-helsinki-api-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The API user API from University of Helsinki — 3 operation(s) for api user.
  name: University of Helsinki API user API
  phrasing_intents:
  - id: ApiUsersController_getInfo
    intent: Look up an API user by access token
    question: How do I see the metadata of an access token issued to someone else?
  - id: ApiUsersController_register
    intent: Register as an API user
    question: How do I register as an API user to get an access token?
  - id: ApiUsersController_update
    intent: Assign a system ID to an access token
    question: How do I link a system ID to an access token?
  - id: ApiUsersController_delete
    intent: Delete an API user by access token
    question: How do I delete an API user account by its access token?
  phrasing_ops: 4
  slug: university-of-helsinki-api-user-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Areas API from University of Helsinki — 2 operation(s) for areas.
  name: University of Helsinki Areas API
  phrasing_intents:
  - id: AreaController_get
    intent: Get a campus area by id
    question: What are the details of a specific campus area?
  - id: AreaController_getPage
    intent: List campus areas
    question: Which campus areas exist?
  phrasing_ops: 2
  slug: university-of-helsinki-areas-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Audio API from University of Helsinki — 7 operation(s) for audio.
  name: University of Helsinki Audio API
  phrasing_intents:
  - id: AudioController_upload
    intent: Upload an audio recording
    question: How do I upload an audio file to record my voice?
  - id: AudioController_getPage
    intent: List audio recordings
    question: Which audio recordings have I uploaded?
  - id: AudioController_get
    intent: Get an audio recording
    question: How do I look up one audio recording by id?
  - id: AudioController_updateMetadata
    intent: Update an audio recording's metadata
    question: How do I change the caption or intellectual rights on an audio recording?
  - id: AudioController_delete
    intent: Delete an audio recording
    question: How do I delete an audio recording?
  - id: AudioController_getMp3
    intent: Download an audio recording as MP3
    question: How do I download an audio recording as MP3?
  - id: AudioController_getThumbnail
    intent: Download an audio recording's thumbnail
    question: How do I download the thumbnail image of an audio recording?
  - id: AudioController_getWav
    intent: Download an audio recording as WAV
    question: How do I download an audio recording as WAV?
  phrasing_ops: 10
  slug: university-of-helsinki-audio-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Authentication event API from University of Helsinki — 1 operation(s) for authentication event.
  name: University of Helsinki Authentication event API
  phrasing_intents:
  - id: PersonTokenController_getInfo
    intent: Get the authentication event for a person token
    question: What happened during the authentication event for a person token?
  - id: PersonTokenController_delete
    intent: Delete a person token's authentication session
    question: How do I end the authentication session for a person token?
  phrasing_ops: 2
  slug: university-of-helsinki-authentication-event-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Autocomplete API from University of Helsinki — 3 operation(s) for autocomplete.
  name: University of Helsinki Autocomplete API
  phrasing_intents:
  - id: AutocompleteController_getPersons
    intent: Autocomplete person names
    question: How do I autocomplete a person's name in the Finnish biodiversity database?
  - id: AutocompleteController_getFriends
    intent: Autocomplete friends of a person
    question: How do I autocomplete the friends of a person I know?
  - id: AutocompleteController_getTaxa
    intent: Autocomplete species and taxa
    question: How do I autocomplete a Finnish species name?
  phrasing_ops: 3
  slug: university-of-helsinki-autocomplete-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Checklist API from University of Helsinki — 2 operation(s) for checklist.
  name: University of Helsinki Checklist API
  phrasing_intents:
  - id: ChecklistController_get
    intent: Get a checklist
    question: How do I fetch one checklist by its id?
  - id: ChecklistController_getPage
    intent: List checklists
    question: Which checklists exist in the system?
  phrasing_ops: 2
  slug: university-of-helsinki-checklist-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Checklist Versions API from University of Helsinki — 2 operation(s) for checklist versions.
  name: University of Helsinki Checklist Versions API
  phrasing_intents:
  - id: ChecklistVersionsController_get
    intent: Get a checklist version
    question: How do I look up one checklist version by its id?
  - id: ChecklistVersionsController_getPage
    intent: List checklist versions
    question: Which checklist versions exist in the system?
  phrasing_ops: 2
  slug: university-of-helsinki-checklist-versions-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Collections API from University of Helsinki — 5 operation(s) for collections.
  name: University of Helsinki Collections API
  phrasing_intents:
  - id: CollectionsController_getPage
    intent: List all collections
    question: What collections exist in the Laji database?
  - id: CollectionsController_findRoots
    intent: List root collections
    question: Which collections are at the top level of the collection tree?
  - id: CollectionsController_getTree
    intent: Get the collection tree
    question: How are collections structured hierarchically?
  - id: CollectionsController_get
    intent: Get a collection
    question: What are the details of one collection?
  - id: CollectionsController_findChildren
    intent: List a collection's children
    question: Which collections are children of a given collection?
  phrasing_ops: 5
  slug: university-of-helsinki-collections-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The CompanyContact API from University of Helsinki — 2 operation(s) for companycontact.
  name: University of Helsinki Company Contact API
  phrasing_intents:
  - id: api_company_contacts_get_collection
    intent: Search company contacts
    question: How do I find a company contact by email or phone number?
  - id: api_company_contacts_id_get
    intent: Get a company contact
    question: How do I look up one company contact by ID?
  phrasing_ops: 2
  slug: university-of-helsinki-companycontact-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The CompanyOrganization API from University of Helsinki — 3 operation(s) for companyorganization.
  name: University of Helsinki Company Organization API
  phrasing_intents:
  - id: api_company_organizations_get_collection
    intent: List company organizations
    question: Which company organizations are registered in the university directory?
  - id: api_company_organizations_id_get
    intent: Get a company organization
    question: What details are stored for one company organization?
  - id: api_company_organizations_idmembers_get_collection
    intent: List contacts in a company organization
    question: Who are the contacts in a company organization?
  phrasing_ops: 3
  slug: university-of-helsinki-companyorganization-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The CompanyTitle API from University of Helsinki — 1 operation(s) for companytitle.
  name: University of Helsinki Company Title API
  phrasing_intents:
  - id: api_company_titles_get_collection
    intent: List company titles
    question: Which company titles are registered in the company title registry?
  phrasing_ops: 1
  slug: university-of-helsinki-companytitle-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Contact API from University of Helsinki — 2 operation(s) for contact.
  name: University of Helsinki Contact API
  phrasing_intents:
  - id: api_contacts_get_collection
    intent: Search contact records
    question: How do I find a researcher by name or email?
  - id: api_contacts_id_get
    intent: Get a contact record
    question: How do I look up one contact by ID?
  - id: api_contacts_id_put
    intent: Replace a contact record
    question: How do I update a contact's profile picture or status?
  phrasing_ops: 3
  slug: university-of-helsinki-contact-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: Content type Course of type Content. Contains information related to a course, such as introduction text and an image.
  name: University of Helsinki Content - Course API
  phrasing_intents:
  - id: getNodeCourse
    intent: List course content
    question: Which course content is published on the university site?
  - id: getNodeCourseByEntityFieldComponentResults
    intent: Get component results of a course
    question: What component results are attached to a course?
  - id: getNodeCourseByEntityRelationshipsFieldComponentResults
    intent: Get component results link of a course
    question: Which component result link does a course have?
  - id: getNodeCourseByEntityRelationshipsFieldCourseMaterialGroups
    intent: Get material groups link of a course
    question: Which material groups link does a course have?
  - id: getNodeCourseByEntityFieldImage
    intent: Get the image of a course
    question: What image is attached to a course?
  - id: getNodeCourseByEntityRelationshipsFieldImage
    intent: Get the image link of a course
    question: Which image link does a course have?
  - id: getNodeCourseByEntityFieldMaterials
    intent: Get the materials of a course
    question: What materials are attached to a course?
  - id: getNodeCourseByEntityRelationshipsFieldMaterials
    intent: Get the materials link of a course
    question: Which materials link does a course have?
  phrasing_ops: 12
  slug: university-of-helsinki-content-course-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Coordinates API from University of Helsinki — 1 operation(s) for coordinates.
  name: University of Helsinki Coordinates API
  phrasing_intents:
  - id: CoordinatesController_getLocationInformation
    intent: Look up a location's coordinates
    question: How do I get the latitude and longitude for a place on campus?
  phrasing_ops: 1
  slug: university-of-helsinki-coordinates-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Documents API from University of Helsinki — 7 operation(s) for documents.
  name: University of Helsinki Documents API
  phrasing_intents:
  - id: DocumentsController_startBatchJob
    intent: Start a batch job to validate documents
    question: How do I validate a batch of documents at once?
  - id: DocumentsController_getBatchJobStatus
    intent: Check a document validation batch job
    question: Is my document validation batch job finished?
  - id: DocumentsController_completeBatchJob
    intent: Send a validated document batch to storage
    question: How do I send a batch of validated documents to the store or warehouse?
  - id: DocumentsController_validate
    intent: Validate a specimen document
    question: How do I check a newly transcribed specimen document for errors before saving it?
  - id: DocumentsController_getCountByYear
    intent: Count documents by year
    question: How many documents were collected in each year?
  - id: DocumentsController_getStatistics
    intent: Get the median document date for a place
    question: What is the median date of documents for a named place?
  - id: DocumentsController_getPage
    intent: List documents
    question: How do I list documents collected in a given year?
  - id: DocumentsController_create
    intent: Create a specimen document
    question: How do I save a newly gathered specimen as a document?
  phrasing_ops: 11
  slug: university-of-helsinki-documents-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The /dynamicorder API from University of Helsinki — 8 operation(s) for /dynamicorder.
  name: University of Helsinki /dynamicorder API
  phrasing_intents:
  - id: DynamicCatalogPost
    intent: Order a catalog device
    question: How do I order a device from the dynamic catalog?
  - id: DynamicDataCloudCephSubUserPost
    intent: Create a Ceph sub-user
    question: How do I create a sub-user for a Ceph tenant?
  - id: DynamicDataCloudCephTenantPost
    intent: Create a Ceph tenant
    question: How do I create a new Ceph tenant for a user?
  - id: DynamicOrderPost2
    intent: Order a container
    question: How do I order a container for my workload?
  - id: DynamicGPUPost
    intent: Order a GPU
    question: How do I order a GPU for my research?
  - id: DynamicIncidentPost
    intent: Report an incident
    question: How do I report an incident through dynamic order?
  - id: DynamicOrderPost
    intent: Place a dynamic order
    question: How do I place a dynamic order for a resource?
  - id: DynamicWorkstationPost
    intent: Order a workstation
    question: How do I order a workstation for my project?
  phrasing_ops: 8
  slug: university-of-helsinki-dynamicorder-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The EducationUnits API from University of Helsinki — 2 operation(s) for educationunits.
  name: University of Helsinki Education Units API
  phrasing_intents:
  - id: getEducationUnits
    intent: List education units
    question: Which education units are in the organisation registry?
  - id: getEducationUnitsV2
    intent: List education units (v2)
    question: Can I use the v2 education units endpoint?
  phrasing_ops: 2
  slug: university-of-helsinki-educationunits-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Feedback API from University of Helsinki — 1 operation(s) for feedback.
  name: University of Helsinki Feedback API
  phrasing_intents:
  - id: FeedbackController_send
    intent: Send feedback about a course
    question: How do I report a problem with a course to the university?
  phrasing_ops: 1
  slug: university-of-helsinki-feedback-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The FieldOfScience API from University of Helsinki — 1 operation(s) for fieldofscience.
  name: University of Helsinki Field Of Science API
  phrasing_intents:
  - id: api_field_of_sciences_get_collection
    intent: List research fields of science
    question: What research fields are available for contact search?
  phrasing_ops: 1
  slug: university-of-helsinki-fieldofscience-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Filter API from University of Helsinki — 2 operation(s) for filter.
  name: University of Helsinki Filter API
  phrasing_intents:
  - id: api_filters_get_collection
    intent: List saved search filters
    question: Which saved filters are available for searching contacts?
  - id: api_filters_id_get
    intent: Get a saved filter
    question: How do I view the criteria of one saved filter?
  phrasing_ops: 2
  slug: university-of-helsinki-filter-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The FinanceAndOldResearch API from University of Helsinki — 1 operation(s) for financeandoldresearch.
  name: University of Helsinki Finance And Old Research API
  phrasing_intents:
  - id: getFinanceAndOldResearch
    intent: Get finance and old research nodes
    question: Which finance and old research nodes exist in the organisation registry?
  phrasing_ops: 1
  slug: university-of-helsinki-financeandoldresearch-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The FinanceUnits API from University of Helsinki — 2 operation(s) for financeunits.
  name: University of Helsinki Finance Units API
  phrasing_intents:
  - id: getFinanceUnits
    intent: List finance units (v1)
    question: Which finance units exist in the v1 finance units list?
  - id: getFinanceUnitsWithPublicCode
    intent: List finance units by public code (v2)
    question: Can I look up a finance unit by its public code with the v2 API?
  phrasing_ops: 2
  slug: university-of-helsinki-financeunits-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The FinanceUnitsPublic API from University of Helsinki — 1 operation(s) for financeunitspublic.
  name: University of Helsinki Finance Units Public API
  phrasing_intents:
  - id: getFinanceUnitsPublic
    intent: List finance units
    question: Which finance units exist in the organisation registry?
  phrasing_ops: 1
  slug: university-of-helsinki-financeunitspublic-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The FinanceUnitsUniqueCode API from University of Helsinki — 1 operation(s) for financeunitsuniquecode.
  name: University of Helsinki Finance Units Unique Code API
  phrasing_intents:
  - id: getFinanceUnitsWithPublicCodeExclusive
    intent: Look up finance units by public code
    question: Which finance units have a given unique code?
  phrasing_ops: 1
  slug: university-of-helsinki-financeunitsuniquecode-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Form Permissions API from University of Helsinki — 3 operation(s) for form permissions.
  name: University of Helsinki Form Permissions API
  phrasing_intents:
  - id: FormPermissionsController_getPermissions
    intent: List form permissions for a person
    question: Which forms can I access as a student?
  - id: FormPermissionsController_getPermissionsByCollectionID
    intent: Get form permissions for a collection
    question: What permissions does a particular form grant?
  - id: FormPermissionsController_requestAccess
    intent: Request access to a form
    question: How do I ask to be given access to a form?
  - id: FormPermissionsController_acceptAccess
    intent: Accept someone's request to a form
    question: How do I accept a colleague's request to a form?
  - id: FormPermissionsController_revokeAccess
    intent: Revoke someone's access to a form
    question: How do I remove someone's access to a form?
  phrasing_ops: 5
  slug: university-of-helsinki-form-permissions-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Forms API from University of Helsinki — 4 operation(s) for forms.
  name: University of Helsinki Forms API
  phrasing_intents:
  - id: FormsController_getParticipants
    intent: List participants of a form
    question: Who has filled in a particular form?
  - id: FormsController_getListing
    intent: List forms
    question: What forms are available in the forms library?
  - id: FormsController_create
    intent: Create a form
    question: How do I create a new form for collecting data?
  - id: FormsController_getOne
    intent: Get a form
    question: What are the fields and settings of one form?
  - id: FormsController_update
    intent: Update a form
    question: How do I change the fields of an existing form?
  - id: FormsController_remove
    intent: Delete a form
    question: How do I delete a form I no longer need?
  - id: FormsController_transform
    intent: Preview a form transformed to schema format
    question: Can I preview how a JSON form would look as a schema?
  phrasing_ops: 7
  slug: university-of-helsinki-forms-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The GeoConvert API from University of Helsinki — 6 operation(s) for geoconvert.
  name: University of Helsinki Geo Convert API
  phrasing_intents:
  - id: convert_gis_to_table_convert_to_table_post
    intent: Convert a GIS file to a CSV table
    question: How do I turn a GeoJSON or Shapefile into a CSV with WKT geometry?
  - id: convert_with_file__post
    intent: Convert a TSV ZIP to a zipped GeoPackage
    question: How do I convert a ZIP of occurrence data to a zipped GeoPackage?
  - id: get_status_status__conversion_id__get
    intent: Check a conversion's status
    question: Has my file conversion finished yet?
  - id: health_check_health_get
    intent: Check the conversion service health
    question: Is the Geo Convert service up and running?
  - id: get_output_output__conversion_id__get
    intent: Download a completed conversion's output
    question: Where do I download the converted file once a conversion finishes?
  - id: convert_with_id__dataset_id__get
    intent: Convert a warehouse TSV or ZIP to a zipped GeoPackage
    question: How do I convert a TSV file stored in the data warehouse to a zipped GeoPackage?
  phrasing_ops: 6
  slug: university-of-helsinki-geoconvert-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Google Maps API from University of Helsinki — 1 operation(s) for google maps.
  name: University of Helsinki Google Maps API
  phrasing_intents:
  - id: geocode
    intent: Geocode an address or latitude/longitude
    question: How do I turn an address into latitude and longitude?
  phrasing_ops: 1
  slug: university-of-helsinki-google-maps-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Hosts API from University of Helsinki — 3 operation(s) for hosts.
  name: University of Helsinki Hosts API
  phrasing_intents:
  - id: getHosts
    intent: List hosts by IP, MAC or name
    question: Which hosts are registered with a given IPv4 address?
  - id: postHosts
    intent: Create a host in the network registry
    question: How do I register a new computer in the university network registry?
  - id: postHostsSearch
    intent: Search the network host registry
    question: Which devices are attached to a particular VLAN or building?
  - id: getHostsNameByNimi
    intent: Get a host by name
    question: What details are stored for one host in the registry?
  - id: putHostsNameByNimi
    intent: Replace a host record in the registry
    question: How do I move a server to a new VLAN and building?
  - id: deleteHostsNameByNimi
    intent: Delete a host
    question: How do I remove a host from the registry?
  - id: patchHostsNameByNimi
    intent: Update a host's attributes
    question: How do I change just one attribute of a host without resending the rest?
  phrasing_ops: 7
  slug: university-of-helsinki-hosts-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The HrOrganization API from University of Helsinki — 3 operation(s) for hrorganization.
  name: University of Helsinki Hr Organization API
  phrasing_intents:
  - id: api_hr_organizations_get_collection
    intent: List HR organizations
    question: Which HR organizations exist in the university?
  - id: api_hr_organizations_id_get
    intent: Get an HR organization
    question: What details are stored for one HR organization?
  - id: api_hr_organizations_idmembers_get_collection
    intent: List members of an HR organization
    question: Who are the people in a given HR department?
  phrasing_ops: 3
  slug: university-of-helsinki-hrorganization-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The HTML To PDF API from University of Helsinki — 1 operation(s) for html to pdf.
  name: University of Helsinki HTML To PDF API
  phrasing_intents:
  - id: HtmlToPdfController_htmlToPdf
    intent: Convert HTML to PDF
    question: How do I turn a web page or email into a printable PDF?
  phrasing_ops: 1
  slug: university-of-helsinki-html-to-pdf-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The HumanResourcesAndResearchGroups API from University of Helsinki — 1 operation(s) for humanresourcesandresearchgroups.
  name: University of Helsinki Human Resources And Research Groups API
  phrasing_intents:
  - id: getHumanResourcesAndResearchGroups
    intent: List research and human resources groups
    question: Which research groups and staff units exist in the organisation registry?
  phrasing_ops: 1
  slug: university-of-helsinki-humanresourcesandresearchgroups-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The HumanResourcesIamGroupPrefix API from University of Helsinki — 1 operation(s) for humanresourcesiamgroupprefix.
  name: University of Helsinki Human Resources Iam Group Prefix API
  phrasing_intents:
  - id: getHumanResourcesIamGroupPrefix
    intent: Get the human resources IAM group prefix
    question: Which IAM group prefix is used for human resources accounts?
  phrasing_ops: 1
  slug: university-of-helsinki-humanresourcesiamgroupprefix-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The HumanResourcesSubunitToUnit API from University of Helsinki — 1 operation(s) for humanresourcessubunittounit.
  name: University of Helsinki Human Resources Subunit To Unit API
  phrasing_intents:
  - id: getHumanResourcesSubunitToUnit
    intent: Find HR units and their top parent
    question: Which HR units report to a given unit?
  phrasing_ops: 1
  slug: university-of-helsinki-humanresourcessubunittounit-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The HumanResourcesWithLevel API from University of Helsinki — 1 operation(s) for humanresourceswithlevel.
  name: University of Helsinki Human Resources With Level API
  phrasing_intents:
  - id: getHumanResourcesWithLevel
    intent: Get HR units and their level
    question: Which HR units exist and at what level in the hierarchy?
  phrasing_ops: 1
  slug: university-of-helsinki-humanresourceswithlevel-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Images API from University of Helsinki — 6 operation(s) for images.
  name: University of Helsinki Images API
  phrasing_intents:
  - id: ImagesController_upload
    intent: Upload an image
    question: How do I upload a new image to the repository?
  - id: ImagesController_getPage
    intent: List images
    question: Which images have I uploaded to the image repository?
  - id: ImagesController_get
    intent: Get an image
    question: Can I fetch one image by its id?
  - id: ImagesController_updateMetadata
    intent: Update an image's metadata
    question: How do I change the intellectual rights or caption of an image?
  - id: ImagesController_delete
    intent: Delete an image
    question: How do I remove an image from the repository?
  - id: ImagesController_findLarge
    intent: Get the large image
    question: Where do I download the full-size version of an image?
  - id: ImagesController_findSquare
    intent: Get the square thumbnail
    question: Can I get a square thumbnail of an image?
  - id: ImagesController_findThumbnail
    intent: Get the thumbnail
    question: Where do I get a small thumbnail of an image?
  phrasing_ops: 9
  slug: university-of-helsinki-images-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Informal Taxon Groups API from University of Helsinki — 7 operation(s) for informal taxon groups.
  name: University of Helsinki Informal Taxon Groups API
  phrasing_intents:
  - id: InformalTaxonGroupsController_getPage
    intent: List informal taxon groups
    question: Which informal taxon groups exist in the Laji database?
  - id: InformalTaxonGroupsController_getTree
    intent: Get the full informal taxon group tree
    question: What is the complete hierarchy of informal taxon groups?
  - id: InformalTaxonGroupsController_getRoots
    intent: List top-level informal taxon groups
    question: Which informal taxon groups sit at the top of the hierarchy?
  - id: InformalTaxonGroupsController_get
    intent: Get an informal taxon group
    question: What are the details of one informal taxon group?
  - id: InformalTaxonGroupsController_getChildren
    intent: List an informal taxon group's children
    question: Which informal taxon groups are direct children of a given group?
  - id: InformalTaxonGroupsController_getParent
    intent: Get an informal taxon group's parents
    question: Which informal taxon groups are parents of a given group?
  - id: InformalTaxonGroupsController_getSiblings
    intent: List an informal taxon group's siblings
    question: Which informal taxon groups share the same parent as a given group?
  phrasing_ops: 7
  slug: university-of-helsinki-informal-taxon-groups-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Information API from University of Helsinki — 1 operation(s) for information.
  name: University of Helsinki Information API
  phrasing_intents:
  - id: InformationController_get
    intent: Get an information page
    question: How do I fetch a university information page by its id?
  phrasing_ops: 1
  slug: university-of-helsinki-information-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The JSON-LD context API from University of Helsinki — 1 operation(s) for json-ld context.
  name: University of Helsinki JSON-LD context API
  phrasing_intents:
  - id: JsonLdController_getContext
    intent: Get a JSON-LD context
    question: What does a given JSON-LD context contain?
  phrasing_ops: 1
  slug: university-of-helsinki-json-ld-context-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Logger API from University of Helsinki — 2 operation(s) for logger.
  name: University of Helsinki Logger API
  phrasing_intents:
  - id: LoggerController_log
    intent: Send a log event
    question: How do I send a log event to the logger?
  - id: LoggerController_getStatus
    intent: Check whether there are log events
    question: Has any log event been recorded in the last few minutes?
  phrasing_ops: 2
  slug: university-of-helsinki-logger-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Login API from University of Helsinki — 2 operation(s) for login.
  name: University of Helsinki Login API
  phrasing_intents:
  - id: LoginController_getTmpToken
    intent: Get a temporary token for login
    question: How do I get a temporary token and login URL for the user authentication?
  - id: LoginController_checkTmpToken
    intent: Check whether the user authenticated
    question: Has the user finished authenticating with the temporary token?
  phrasing_ops: 2
  slug: university-of-helsinki-login-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The /machine API from University of Helsinki — 1 operation(s) for /machine.
  name: University of Helsinki /machine API
  phrasing_intents:
  - id: VDIMachinePost
    intent: Request a VDI machine
    question: How do I request a virtual desktop machine with a GPU?
  phrasing_ops: 1
  slug: university-of-helsinki-machine-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Metadata API from University of Helsinki — 9 operation(s) for metadata.
  name: University of Helsinki Metadata API
  phrasing_intents:
  - id: MetadataController_getClasses
    intent: List all metadata classes
    question: What classes are defined in the metadata?
  - id: MetadataController_getClass
    intent: Get a metadata class
    question: What does a particular metadata class define?
  - id: MetadataController_getClassProperty
    intent: List properties of a class
    question: Which properties belong to a given class?
  - id: MetadataController_getProperties
    intent: List all metadata properties
    question: What metadata properties exist across the system?
  - id: MetadataController_getProperty
    intent: Get a metadata property
    question: What does a specific metadata property mean?
  - id: MetadataController_getPropertyAlt
    intent: Get alt values for a property
    question: Which alt values exist for a given property?
  - id: MetadataController_getAltsLookup
    intent: Get alts as a lookup object
    question: Can I get all alt values grouped by property name?
  - id: MetadataController_getAltsList
    intent: Get alts as a flat list
    question: Is there a flat list of all alt values?
  phrasing_ops: 9
  slug: university-of-helsinki-metadata-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Named places API from University of Helsinki — 3 operation(s) for named places.
  name: University of Helsinki Named places API
  phrasing_intents:
  - id: NamedPlacesController_reserve
    intent: Reserve a named place
    question: How do I reserve a named place for a future visit?
  - id: NamedPlacesController_cancelReservation
    intent: Cancel a named place reservation
    question: How do I cancel a reservation I made on a named place?
  - id: NamedPlacesController_getPage
    intent: List named places
    question: Which named places are available in a given municipality?
  - id: NamedPlacesController_create
    intent: Create a named place
    question: How do I add a new named place with its coordinates?
  - id: NamedPlacesController_get
    intent: Get a named place
    question: What are the details of one named place?
  - id: NamedPlacesController_update
    intent: Update a named place
    question: How do I change the name or coordinates of an existing named place?
  - id: NamedPlacesController_delete
    intent: Delete a named place
    question: How do I delete a named place I no longer need?
  phrasing_ops: 7
  slug: university-of-helsinki-named-places-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The News API from University of Helsinki — 4 operation(s) for news.
  name: University of Helsinki News API
  phrasing_intents:
  - id: NewsController_getPage
    intent: List news articles
    question: What is the latest news from the University of Helsinki?
  - id: NewsController_get
    intent: Get a news article
    question: What does a single news article contain?
  - id: fetchNewsJson
    intent: Get news in a language
    question: Can I get the news in Finnish, Swedish or English?
  - id: fetchNewsJsonUnpaginated
    intent: Get all news in Finnish
    question: Is there a way to get every published news article in Finnish at once?
  phrasing_ops: 4
  slug: university-of-helsinki-news-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The NodesInMultipleHierarchies API from University of Helsinki — 1 operation(s) for nodesinmultiplehierarchies.
  name: University of Helsinki Nodes In Multiple Hierarchies API
  phrasing_intents:
  - id: getNodesInMultipleHierarchies
    intent: Get nodes shared across public hierarchies
    question: Which nodes appear in more than one public hierarchy?
  phrasing_ops: 1
  slug: university-of-helsinki-nodesinmultiplehierarchies-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Notifications API from University of Helsinki — 2 operation(s) for notifications.
  name: University of Helsinki Notifications API
  phrasing_intents:
  - id: NotificationsController_getPage
    intent: List notifications
    question: What notifications have I received?
  - id: NotificationsController_update
    intent: Mark a notification seen or accept a friend request
    question: How do I mark a notification as seen?
  - id: NotificationsController_delete
    intent: Delete a notification
    question: How do I delete a notification?
  phrasing_ops: 3
  slug: university-of-helsinki-notifications-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The OfficialUnits API from University of Helsinki — 2 operation(s) for officialunits.
  name: University of Helsinki Official Units API
  phrasing_intents:
  - id: getOfficialUnits
    intent: List official units (v1)
    question: Which official units are registered in the v1 registry?
  - id: getOfficialUnitsV2
    intent: List official units (v2)
    question: Which official units are in the v2 registry?
  phrasing_ops: 2
  slug: university-of-helsinki-officialunits-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The /order API from University of Helsinki — 1 operation(s) for /order.
  name: University of Helsinki /order API
  phrasing_intents:
  - id: OrderPost
    intent: Order a VM, workstation or OpenShift project
    question: How do I order a virtual machine for my research project?
  phrasing_ops: 1
  slug: university-of-helsinki-order-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Organization API from University of Helsinki — 2 operation(s) for organization.
  name: University of Helsinki Organization API
  phrasing_intents:
  - id: api_organizations_get_collection
    intent: List organizational units
    question: Which organizational units exist in the university?
  - id: api_organizations_id_get
    intent: Look up an organizational unit
    question: How do I find the details of one department by its id?
  phrasing_ops: 2
  slug: university-of-helsinki-organization-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Organizations API from University of Helsinki — 2 operation(s) for organizations.
  name: University of Helsinki Organizations API
  phrasing_intents:
  - id: OrganizationsController_getPage
    intent: List all organizations
    question: Which organizations exist in the university's directory?
  - id: OrganizationsController_get
    intent: Get an organization
    question: What details are stored for one organization?
  phrasing_ops: 2
  slug: university-of-helsinki-organizations-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Person API from University of Helsinki — 6 operation(s) for person.
  name: University of Helsinki Person API
  phrasing_intents:
  - id: PersonsController_findProfileByPersonToken
    intent: Get my own profile
    question: How do I see my own profile using my person token?
  - id: PersonsController_createProfile
    intent: Create a profile
    question: How do I create a profile with a user ID and name?
  - id: PersonsController_updateProfile
    intent: Update my profile
    question: How do I change my profile description or settings?
  - id: PersonsController_findPersonByPersonId
    intent: Look up a person by user ID
    question: How do I find a person's record by their user ID?
  - id: PersonsController_findPersonByToken
    intent: Look up a person by person token
    question: How do I find a person using their person token?
  - id: PersonsController_getProfileByPersonId
    intent: Get a person's profile
    question: How do I get the profile of a person by their user ID?
  - id: PersonsController_acceptFriendRequest
    intent: Accept a friend request
    question: How do I accept a friend request from someone?
  - id: PersonsController_removeFriend
    intent: Remove a friend or block them
    question: How do I remove a friend or block them?
  phrasing_ops: 11
  slug: university-of-helsinki-person-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Publications API from University of Helsinki — 1 operation(s) for publications.
  name: University of Helsinki Publications API
  phrasing_intents:
  - id: PublicationsController_get
    intent: Get a publication by ID
    question: How do I look up one publication by its ID?
  phrasing_ops: 1
  slug: university-of-helsinki-publications-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Red List Evaluation Groups API from University of Helsinki — 7 operation(s) for red list evaluation groups.
  name: University of Helsinki Red List Evaluation Groups API
  phrasing_intents:
  - id: RedListEvaluationGroupsController_getPage
    intent: List red list evaluation groups
    question: Which evaluation groups are in the IUCN Red List taxonomy?
  - id: RedListEvaluationGroupsController_getTree
    intent: Get the full red list evaluation group tree
    question: What is the complete hierarchy of evaluation groups?
  - id: RedListEvaluationGroupsController_getRoots
    intent: List top-level evaluation groups
    question: Which evaluation groups sit at the top of the taxonomy?
  - id: RedListEvaluationGroupsController_get
    intent: Get an evaluation group
    question: How do I look up one evaluation group by id?
  - id: RedListEvaluationGroupsController_getChildren
    intent: List an evaluation group's children
    question: Which evaluation groups are under a given group?
  - id: RedListEvaluationGroupsController_getParent
    intent: Get an evaluation group's parent
    question: Which group contains a given evaluation group?
  - id: RedListEvaluationGroupsController_getSiblings
    intent: List an evaluation group's siblings
    question: Which evaluation groups share a parent with a given group?
  phrasing_ops: 7
  slug: university-of-helsinki-red-list-evaluation-groups-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The ResearchGroups API from University of Helsinki — 1 operation(s) for researchgroups.
  name: University of Helsinki Research Groups API
  phrasing_intents:
  - id: getResearchGroups
    intent: List research groups
    question: Which research groups are listed in the organisation registry?
  phrasing_ops: 1
  slug: university-of-helsinki-researchgroups-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The ResearchOrganization API from University of Helsinki — 1 operation(s) for researchorganization.
  name: University of Helsinki Research Organization API
  phrasing_intents:
  - id: api_research_organizations_get_collection
    intent: List research organizations
    question: Which research organizations exist at the University of Helsinki?
  phrasing_ops: 1
  slug: university-of-helsinki-researchorganization-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The ResearchResources API from University of Helsinki — 1 operation(s) for researchresources.
  name: University of Helsinki Research Resources API
  phrasing_intents:
  - id: getResearchResources
    intent: List research resources
    question: Which research resources are available for my project?
  phrasing_ops: 1
  slug: university-of-helsinki-researchresources-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Shorthands API from University of Helsinki — 4 operation(s) for shorthands.
  name: University of Helsinki Shorthands API
  phrasing_intents:
  - id: ShorthandController_getTripReportUnitShorthandAutocomplete
    intent: Autocomplete trip report units
    question: How do I find short forms for trip report units?
  - id: ShorthandController_getTripReportUnitListAutocomplete
    intent: Autocomplete trip report unit lists
    question: What unit lists are used in trip reports?
  - id: ShorthandController_getLineTransectUnitShorthandAutocomplete
    intent: Autocomplete line transect units
    question: How do I find short forms for line transect units?
  - id: ShorthandController_getWaterbirdPairCountUnitShorthandAutocomplete
    intent: Autocomplete waterbird pair count units
    question: What units are used for waterbird pair counts?
  phrasing_ops: 4
  slug: university-of-helsinki-shorthands-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Sound identification API from University of Helsinki — 1 operation(s) for sound identification.
  name: University of Helsinki Sound identification API
  phrasing_intents:
  - id: SoundIdentificationController_proxy
    intent: Identify a bird sound recording
    question: Can I send a bird song recording and get back the species name?
  phrasing_ops: 1
  slug: university-of-helsinki-sound-identification-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Sources API from University of Helsinki — 2 operation(s) for sources.
  name: University of Helsinki Sources API
  phrasing_intents:
  - id: SourcesController_get
    intent: Get a source by id
    question: How do I look up one source by its id?
  - id: SourcesController_getPage
    intent: List sources
    question: How do I list all sources?
  phrasing_ops: 2
  slug: university-of-helsinki-sources-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The /ss API from University of Helsinki — 3 operation(s) for /ss.
  name: University of Helsinki /ss API
  phrasing_intents:
  - id: verb86
    intent: List all row records
    question: What does the row endpoint return?
  - id: verb19
    intent: Search rows by key and entity ID
    question: How do I search rows by perustiedot or riskitasot?
  - id: verb20
    intent: List entity ID to name mappings
    question: Which entity IDs map to names?
  phrasing_ops: 3
  slug: university-of-helsinki-ss-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The SteeringGroup API from University of Helsinki — 3 operation(s) for steeringgroup.
  name: University of Helsinki Steering Group API
  phrasing_intents:
  - id: api_steering_groups_get_collection
    intent: List steering groups
    question: Which steering groups exist in the university?
  - id: api_steering_groups_id_get
    intent: Get a steering group
    question: Who is the chair of a particular steering group?
  - id: api_steering_groups_idmembers_get_collection
    intent: List members of a steering group
    question: Who are the members of a steering group?
  phrasing_ops: 3
  slug: university-of-helsinki-steeringgroup-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The SteeringGroups API from University of Helsinki — 1 operation(s) for steeringgroups.
  name: University of Helsinki Steering Groups API
  phrasing_intents:
  - id: getSteeringGroups
    intent: List steering groups
    question: Which steering groups are registered in the organisation registry?
  phrasing_ops: 1
  slug: university-of-helsinki-steeringgroups-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: Study search content. The API returns the study options and/or degree programmes content for University of Helsinki in an indexable format. The API strives to provide each content again if the content
  name: University of Helsinki Study Search API
  phrasing_intents:
  - id: fetchStudySearchStudyOptions
    intent: Export study options content
    question: Where can I get the study options content for the study search?
  - id: fetchStudySearchDegreeProgrammes
    intent: Export degree programmes content
    question: Where can I get the degree programmes content for the study search?
  - id: fetchStudySearchInfo
    intent: Get study search configuration
    question: What configuration does the study search use?
  phrasing_ops: 3
  slug: university-of-helsinki-study-search-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Suggestion API from University of Helsinki — 1 operation(s) for suggestion.
  name: University of Helsinki Suggestion API
  phrasing_intents:
  - id: api_suggestions_get_collection
    intent: Suggest contacts matching a search term
    question: Can I get contact suggestions for a name I'm typing?
  phrasing_ops: 1
  slug: university-of-helsinki-suggestion-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Taxa API from University of Helsinki — 12 operation(s) for taxa.
  name: University of Helsinki Taxa API
  phrasing_intents:
  - id: TaxaController_search
    intent: Search taxa by name
    question: How do I find a species by its scientific name?
  - id: TaxaController_getPage
    intent: List taxa in a checklist
    question: How do I list all taxa under a parent taxon?
  - id: TaxaController_getPageWithFilters
    intent: Search the Finnish species checklist
    question: How do I find Finnish species in a particular genus or family?
  - id: TaxaController_getAggregate
    intent: Aggregate species data
    question: How do I get a species count for a checklist?
  - id: TaxaController_getAggregateWithFilters
    intent: Aggregate taxa by checklist or rank
    question: How many taxa are in a checklist, by rank?
  - id: TaxaController_getSpeciesPage
    intent: List species from a checklist
    question: Which species are on the Finnish checklist?
  - id: TaxaController_getSpeciesPageWithFilters
    intent: Search species with a POST filter body
    question: How do I filter the Finnish species checklist by scientific name or vernacular name using a POST body?
  - id: TaxaController_getSpeciesAggregate
    intent: Get species aggregated by a field
    question: How do I get species counts grouped by a field?
  phrasing_ops: 20
  slug: university-of-helsinki-taxa-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The /ticket API from University of Helsinki — 1 operation(s) for /ticket.
  name: University of Helsinki /ticket API
  phrasing_intents:
  - id: TicketPost
    intent: Submit a support ticket
    question: How do I report a problem with a university service through efecte?
  phrasing_ops: 1
  slug: university-of-helsinki-ticket-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Title API from University of Helsinki — 1 operation(s) for title.
  name: University of Helsinki Title API
  phrasing_intents:
  - id: api_titles_get_collection
    intent: List academic titles
    question: What academic titles are held by staff at the University of Helsinki?
  phrasing_ops: 1
  slug: university-of-helsinki-title-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Trait API from University of Helsinki — 32 operation(s) for trait.
  name: University of Helsinki Trait API
  phrasing_intents:
  - id: getTraitSearch
    intent: Search traits across all datasets
    question: How do I search traits from every published dataset?
  - id: getTraitSearchDownload
    intent: Download trait search results as a zipped TSV
    question: How do I download trait search results as a zipped TSV file?
  - id: getTraitRowsById
    intent: Get one trait input row
    question: How do I fetch a single trait input row by its id?
  - id: putTraitRowsById
    intent: Update a trait input row
    question: How do I update the traits on an existing trait input row?
  - id: deleteTraitRowsById
    intent: Delete a trait input row
    question: How do I delete a trait input row I no longer need?
  - id: postTraitRowsValidate
    intent: Validate a new trait input row before saving
    question: How do I check whether a new trait row would be valid before submitting it?
  - id: postTraitRowsValidateUpdateById
    intent: Validate an update to a trait input row
    question: How do I check whether updating an existing trait row would be valid?
  - id: postTraitRowsValidateDeleteById
    intent: Validate deleting a trait input row
    question: How do I check whether deleting a trait row would be valid?
  phrasing_ops: 44
  slug: university-of-helsinki-trait-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The UniversityOfHelsinkiGroup API from University of Helsinki — 1 operation(s) for universityofhelsinkigroup.
  name: University of Helsinki University Of Helsinki Group API
  phrasing_intents:
  - id: getConcernGroups
    intent: List University of Helsinki groups
    question: Which groups are registered in the University of Helsinki organisation registry?
  phrasing_ops: 1
  slug: university-of-helsinki-universityofhelsinkigroup-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The UniversityOfHelsinkiSubunitToUnit API from University of Helsinki — 1 operation(s) for universityofhelsinkisubunittounit.
  name: University of Helsinki University Of Helsinki Subunit To Unit API
  phrasing_intents:
  - id: getUniversityOfHelsinkiSubunitToUnit
    intent: Find units and their top parent in the university
    question: Which units in the university konserni have a top-level parent?
  phrasing_ops: 1
  slug: university-of-helsinki-universityofhelsinkisubunittounit-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: Employee Information REST service
  name: University of Helsinki /v1 API
  phrasing_intents:
  - id: findMatchingEmployees
    intent: Search employees by name or username
    question: How do I find staff members by their name or username?
  - id: healthcheck
    intent: Check the API health
    question: Is the API up and responding right now?
  - id: listPublishedServices
    intent: List published services
    question: Which services are published and available?
  phrasing_ops: 3
  slug: university-of-helsinki-v1-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: University buildings rest service
  name: University of Helsinki V1/building/ API
  phrasing_intents:
  - id: getblist
    intent: List university buildings
    question: Which buildings are on campus?
  phrasing_ops: 1
  slug: university-of-helsinki-v1-building-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: University spaces rest service
  name: University of Helsinki V1/space/ API
  phrasing_intents:
  - id: getslist
    intent: List university spaces
    question: Which university buildings and rooms are available for booking?
  phrasing_ops: 1
  slug: university-of-helsinki-v1-space-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Warehouse API from University of Helsinki — 23 operation(s) for warehouse.
  name: University of Helsinki Warehouse API
  phrasing_intents:
  - id: postWarehousePush
    intent: Load data into the Data Warehouse
    question: How do I push new data into the university's Data Warehouse?
  - id: deleteWarehousePush
    intent: Report a document as deleted
    question: How do I remove a document from the Data Warehouse?
  - id: getWarehouseQueryDocument
    intent: Get a full document from the warehouse
    question: How do I fetch a complete document with its gatherings and units?
  - id: getWarehouseQueryDocumentAggregate
    intent: Aggregate documents by a field
    question: How do I count documents by collection or source?
  - id: getWarehouseQueryGatheringAggregate
    intent: Aggregate gatherings by a field
    question: How do I count gatherings by year or by country?
  - id: getWarehouseQueryGatheringStatistics
    intent: Run aggregate queries on gathering records
    question: Can I run aggregate queries on gathering records for a country or bird association area?
  - id: getWarehouseQueryUnitCount
    intent: Count occurrence units
    question: How many occurrence units match a taxon and date?
  - id: getWarehouseQueryUnitList
    intent: Search the species occurrence warehouse
    question: How do I find every occurrence of a species in Finland?
  phrasing_ops: 24
  slug: university-of-helsinki-warehouse-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Group API from University of Helsinki — 1 operation(s) for group.
  name: University of Helsinki Group API
  phrasing_intents:
  - id: byGroup
    intent: List members of a public group
    question: Who are the members of a public group?
  phrasing_ops: 1
  slug: university-of-helsinki-group-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Groupnames API from University of Helsinki — 1 operation(s) for groupnames.
  name: University of Helsinki Groupnames API
  phrasing_intents:
  - id: groupNames
    intent: List group names in a class
    question: What groups are available in a class?
  phrasing_ops: 1
  slug: university-of-helsinki-groupnames-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Groups API from University of Helsinki — 1 operation(s) for groups.
  name: University of Helsinki Groups API
  phrasing_intents:
  - id: groups
    intent: List group names in a class and type
    question: Which groups are available in a given class and type?
  phrasing_ops: 1
  slug: university-of-helsinki-groups-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Steeringgroupspeople API from University of Helsinki — 1 operation(s) for steeringgroupspeople.
  name: University of Helsinki Steeringgroupspeople API
  phrasing_intents:
  - id: steeringGroupsPersons
    intent: List steering group members
    question: Who are the members of steering groups?
  phrasing_ops: 1
  slug: university-of-helsinki-steeringgroupspeople-api
- baseURL: https://api.helsinki.fi/portal/environments/DEFAULT
  baseurl_source: declared
  description: The Human Resources API from University of Helsinki — 1 operation(s) for human resources.
  name: University of Helsinki Human Resources API
  phrasing_intents:
  - id: getHumanResources
    intent: List human resources records
    question: Which employees and staff records are in the organisation registry?
  phrasing_ops: 1
  slug: university-of-helsinki-human-resources-api
artifact_total: 118
common:
- group: other
  href: https://artifacts.apis.io/university-of-helsinki/capabilities/university-of-helsinki-capability-edges.yml
  title: University of Helsinki Business Capability Map
  type: CapabilityMap
  url: capabilities/university-of-helsinki-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.helsinki.fi/en
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.helsinki.fi/portal/
- group: docs
  title: ''
  type: APIReference
  url: https://api.helsinki.fi/portal/environments/DEFAULT/apis
- group: docs
  title: ''
  type: Documentation
  url: https://api.helsinki.fi/portal/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/UniversityofHelsinki
- group: build
  title: ''
  type: GitHub
  url: https://github.com/UniversityofHelsinki
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/UH-StudentServices
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/university-of-helsinki/
- group: company
  title: ''
  type: Blog
  url: https://blogs.helsinki.fi/
- group: company
  title: ''
  type: News
  url: https://www.helsinki.fi/en/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.helsinki.fi/en/about-us/processing-data-university/data-protection
- group: auth
  title: ''
  type: SecurityTxt
  url: https://www.helsinki.fi/.well-known/security.txt
- group: other
  title: ''
  type: ResearchRepository
  url: https://helda.helsinki.fi/
- group: other
  title: ''
  type: OpenData
  url: https://datakatalogi.helsinki.fi/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://helka.helsinki.fi/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://studies.helsinki.fi/courses
- group: other
  title: ''
  type: IdentityFederation
  url: https://login.helsinki.fi/idp/shibboleth
- group: other
  title: ''
  type: IdentityFederation
  url: https://haka.funet.fi/metadata/haka-metadata.xml
- group: other
  title: ''
  type: ResearchComputing
  url: https://www.helsinki.fi/en/research/research-units-and-infrastructures/research-infrastructures
- group: other
  title: ''
  type: AIPolicy
  url: https://studies.helsinki.fi/instructions/article/using-ai-support-learning
- group: docs
  href: https://artifacts.apis.io/university-of-helsinki/json-schema/university-of-helsinki-hy-organisation-api-schemas.json
  title: ''
  type: JSONSchema
  url: json-schema/university-of-helsinki-hy-organisation-api-schemas.json
- group: auth
  href: https://artifacts.apis.io/university-of-helsinki/authentication/university-of-helsinki-authentication.yml
  title: ''
  type: Authentication
  url: authentication/university-of-helsinki-authentication.yml
- group: auth
  href: https://artifacts.apis.io/university-of-helsinki/scopes/university-of-helsinki-scopes.yml
  title: ''
  type: Scopes
  url: scopes/university-of-helsinki-scopes.yml
- group: design
  href: https://artifacts.apis.io/university-of-helsinki/errors/university-of-helsinki-problem-types.yml
  title: ''
  type: Errors
  url: errors/university-of-helsinki-problem-types.yml
- group: design
  href: https://artifacts.apis.io/university-of-helsinki/conformance/university-of-helsinki-conformance.yml
  title: ''
  type: Conformance
  url: conformance/university-of-helsinki-conformance.yml
- group: design
  href: https://artifacts.apis.io/university-of-helsinki/lifecycle/university-of-helsinki-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/university-of-helsinki-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/university-of-helsinki/vocabulary/university-of-helsinki-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/university-of-helsinki-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/university-of-helsinki/examples/university-of-helsinki-examples.yml
  title: ''
  type: Examples
  url: examples/university-of-helsinki-examples.yml
- group: design
  href: https://artifacts.apis.io/university-of-helsinki/rules/university-of-helsinki-openapi-spectral-rules.yml
  title: ''
  type: Rules
  url: rules/university-of-helsinki-openapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/university-of-helsinki/json-ld/university-of-helsinki-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/university-of-helsinki-context.jsonld
- group: docs
  href: https://artifacts.apis.io/university-of-helsinki/graphql/university-of-helsinki-graphql.md
  title: ''
  type: GraphQL
  url: graphql/university-of-helsinki-graphql.md
- group: agent
  href: https://artifacts.apis.io/university-of-helsinki/well-known/university-of-helsinki-openid-configuration.json
  title: ''
  type: WellKnown
  url: well-known/university-of-helsinki-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/university-of-helsinki/security/university-of-helsinki-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/university-of-helsinki-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/university-of-helsinki/security/university-of-helsinki-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/university-of-helsinki-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-helsinki/plans/university-of-helsinki-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/university-of-helsinki-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/university-of-helsinki/rate-limits/university-of-helsinki-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/university-of-helsinki-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-helsinki/finops/university-of-helsinki-finops.yml
  title: ''
  type: FinOps
  url: finops/university-of-helsinki-finops.yml
- group: other
  href: https://artifacts.apis.io/university-of-helsinki/review.yml
  title: ''
  type: Review
  url: review.yml
- group: other
  href: https://artifacts.apis.io/university-of-helsinki/privacy/university-of-helsinki-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/university-of-helsinki-privacy-policy.yml
created: '2026-06-03'
description: 'The University of Helsinki is Finland''s oldest and largest multidisciplinary research university, founded in 1640, and it is one of the very few institutions in this cohort that operates a real, first-party API program rather than only renting vendor platforms. It runs its own Gravitee API gateway at gw.api.helsinki.fi behind a public developer portal at api.helsinki.fi, listing fifteen public APIs — organisations, buildings and spaces, employee and group directories, service management, the application-portfolio register, network registry, and the CMS behind helsinki.fi and the course pages — twelve of which publish a readable OpenAPI. Alongside that sit genuinely institution-operated scholarly and identity infrastructure: Helda (DSpace 7.6.2) and the newer HY Data Catalogue (DSpace 9.0), three live OAI-PMH endpoints, the Editori open-publishing service, the Shibboleth/OIDC identity provider at login.helsinki.fi with sixteen entities registered in the Haka federation, and
  the Finnish Biodiversity Information Facility (api.laji.fi, 177 paths), which is run by Luomus, a University institute. What the University does NOT author is equally important and is recorded here as tenancy rather than as its own work: Sisu/Kori is Funidata''s, the research portal is Elsevier Pure, and Helka is Ex Libris Primo. The gateway is affiliation-gated — keyless access is disabled and portal self-registration is off — so the catalogue and every specification are readable by anyone, while a credential requires a university or Haka identity.'
finops:
- has_sources: true
  method: derived
  name: University of Helsinki Finops
  primary_unit: ''
  service_category: ''
  slug: university-of-helsinki-finops
  template: true
graphqls:
- description: '<!-- x-method: searched -->'
  name: GraphQL at the University of Helsinki
  slug: university-of-helsinki-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/university-of-helsinki.png
json_schemas:
- name: University of Helsinki - Contact Search API — component schemas
  property_count: 0
  slug: university-of-helsinki-contact-search-api-schemas
- name: University of Helsinki - Courses content machine - JSON API — component schemas
  property_count: 0
  slug: university-of-helsinki-course-pages-cms-schemas
- name: EmployeeInformationAPI — component schemas
  property_count: 0
  slug: university-of-helsinki-employeeinformationapi-schemas
- name: Laji API — component schemas
  property_count: 0
  slug: university-of-helsinki-finbif-laji-schemas
- name: General Efecte API — component schemas
  property_count: 0
  slug: university-of-helsinki-general-efecte-api-schemas
- name: Helsinki.fi content — component schemas
  property_count: 0
  slug: university-of-helsinki-helsinki-fi-content-schemas
- name: HY Building API — component schemas
  property_count: 0
  slug: university-of-helsinki-hy-building-api-schemas
- name: Organisation Registry Public API — component schemas
  property_count: 0
  slug: university-of-helsinki-hy-organisation-api-schemas
- name: network registry — component schemas
  property_count: 0
  slug: university-of-helsinki-network-registry-api-schemas
- name: HY Person/Group API — component schemas
  property_count: 0
  slug: university-of-helsinki-persongroup-schemas
- name: ServiceAPI — component schemas
  property_count: 0
  slug: university-of-helsinki-serviceapi-schemas
jsonld:
- class_count: 30
  name: University Of Helsinki Context
  property_count: 5
  slug: university-of-helsinki-context
layout: provider
modified: '2026-08-30'
name: University of Helsinki
nav: Providers
network: true
overview: 'University of Helsinki publishes 13 API contracts, indexed on the [APIs.io](https://apis.io/) network as 97 APIs, including All Node Attributes API, All Successors And Predecessors API, Annotations API, and 94 more. Tagged areas include Education, Higher Education, University, Finland, and Nordic.


  The University of Helsinki catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  University of Helsinki''s developer surface includes API reference, documentation, GitHub presence, engineering blog, product news, authentication, code examples, and 33 more developer resources.'
plans:
- name: University of Helsinki Plans Pricing
  plan_count: 3
  slug: university-of-helsinki-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 3
  name: University of Helsinki Rate Limits
  slug: university-of-helsinki-rate-limits
rules:
- authorship: derived
  effective_rule_count: 13
  extends: []
  name: University of Helsinki — openapi rules
  rule_count: 13
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 8
  slug: university-of-helsinki-openapi-spectral-rules
scopes:
- name: University of Helsinki Scopes
  scope_count: 0
  slug: university-of-helsinki-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 49.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.66
      facet: regulatory
      mean: 18.4
      score: 42.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.54
  coverage:
    artifact_dirs: 30
    catalog_earned: 70.8
    catalog_earned_first_party: 12.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 29.5
    contract_quality: 68.8
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - finland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 49.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 84
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 42.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/university-of-helsinki/university-of-helsinki-2026-06-20T200155.png
security:
- kind: authentication
  name: University of Helsinki Authentication
  slug: university-of-helsinki-authentication
  summary_line: apiKey/http-bearer/oauth2 · 5 schemes
- kind: domain-security
  name: University of Helsinki Domain Security
  slug: university-of-helsinki-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: University of Helsinki Vulnerability Disclosure
  slug: university-of-helsinki-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: university-of-helsinki
tags:
- Education
- Higher Education
- University
- Finland
- Nordic
- Research
- Open Data
- Research Data
- Institutional Repository
- OAI-PMH
- Identity Federation
- API Gateway
- Course Catalog
- Library
- Biodiversity
website: https://www.helsinki.fi/en
---
