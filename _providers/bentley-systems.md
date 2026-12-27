---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 25.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 175
  human_in_the_loop: 0
  name: Bentley Systems Agentic Access
  operation_count: 319
  slug: bentley-systems-agentic-access
  summary_line: 319 operations · 175 acting
api_count: 31
apis:
- description: Server-side visualization service for rendering iTwins in web browsers without client compute. Supports interactive viewers and image generation.
  name: iTwin Visualization API
  slug: itwin-visualization-api
- baseURL: https://api.bentley.com/reality-management
  baseurl_source: declared
  description: Access resources for the iTwin Reality Management API.
  name: Bentley Systems Access API
  phrasing_intents:
  - id: GetAccess
    intent: Check read access to reality data
    question: Who currently has read access to a reality data set?
  - id: CreateAcce
    intent: Grant read access to reality data
    question: How do I give someone read access to a reality data set?
  - id: getRealityDataByRealityDataIdWriteaccess
    intent: Check write access to reality data
    question: Can I see who has write access to a reality dataset?
  - id: postRealityDataByRealityDataIdWriteaccess
    intent: Create write access to reality data
    question: How do I grant someone write access to a reality dataset?
  phrasing_ops: 4
  slug: bentley-systems-access-api
- baseURL: https://api.bentley.com/schedules
  baseurl_source: declared
  description: Animations resources for the iTwin Schedules API.
  name: Bentley Systems Animations API
  phrasing_intents:
  - id: GetAnimations
    intent: List animations for a schedule
    question: What animations have been created for a 4D schedule?
  - id: CreateAnimation
    intent: Create an animation for a schedule
    question: How do I generate an animation from a 4D schedule?
  phrasing_ops: 2
  slug: bentley-systems-animations-api
- baseURL: https://api.bentley.com/forms
  baseurl_source: declared
  description: Attachments resources for the iTwin Forms API.
  name: Bentley Systems Attachments API
  phrasing_intents:
  - id: GetAttachments
    intent: List attachments on a form
    question: What attachments are attached to an iModel Forms form?
  - id: CreateAttachment
    intent: Attach a file to a form
    question: How do I attach a file to an iModel Forms form?
  - id: getByIssueIdAttachments
    intent: List attachments on an issue
    question: What attachments are attached to an issue?
  - id: postByIssueIdAttachments
    intent: Attach a file to an issue
    question: How do I attach a file to an issue?
  phrasing_ops: 4
  slug: bentley-systems-attachments-api
- baseURL: https://api.bentley.com/issues
  baseurl_source: declared
  description: Audit Trail resources for the iTwin Issues API.
  name: Bentley Systems Audit Trail API
  phrasing_intents:
  - id: GetAuditTrail
    intent: List an issue's audit trail entries
    question: Who changed an issue and when?
  - id: CreateAuditTrail
    intent: Add an audit trail entry to an issue
    question: How do I log a comment on an issue?
  phrasing_ops: 2
  slug: bentley-systems-audit-trail-api
- baseURL: https://api.bentley.com/synchronization
  baseurl_source: declared
  description: Authorization resources for the iTwin Synchronization API.
  name: Bentley Systems Authorization API
  phrasing_intents:
  - id: GetAuthorization
    intent: Get the current authorization information
    question: What authorization is currently configured for synchronization?
  - id: CreateAuthorization
    intent: Create authorization for synchronization
    question: How do I set up authorization for syncing design files?
  phrasing_ops: 2
  slug: bentley-systems-authorization-api
- baseURL: https://api.bentley.com/imodels
  baseurl_source: declared
  description: Manage iModel baseline files.
  name: Bentley Systems Baselines API
  phrasing_intents:
  - id: GetBaselineFile
    intent: Get an iModel baseline file
    question: How do I download the baseline file for an iModel?
  - id: GetBaselines
    intent: List a schedule's baselines
    question: What baselines have been set on a schedule?
  - id: CreateBaseline
    intent: Create a baseline on a schedule
    question: How do I set a baseline on a schedule?
  phrasing_ops: 3
  slug: bentley-systems-baselines-api
- baseURL: https://api.bentley.com/imodels
  baseurl_source: declared
  description: Acquire and release briefcases for iModel authoring sessions.
  name: Bentley Systems Briefcases API
  phrasing_intents:
  - id: GetBriefcases
    intent: List briefcases of an iModel
    question: Which briefcases exist for an iModel?
  - id: AcquireBriefcase
    intent: Acquire a briefcase on an iModel
    question: How do I acquire a briefcase on an iModel?
  phrasing_ops: 2
  slug: bentley-systems-briefcases-api
- baseURL: https://api.bentley.com/schedules
  baseurl_source: declared
  description: Calendars resources for the iTwin Schedules API.
  name: Bentley Systems Calendars API
  phrasing_intents:
  - id: GetCalendars
    intent: List calendars in a schedule
    question: What calendars are defined in my 4D schedule?
  - id: CreateCalendar
    intent: Create a calendar in a schedule
    question: How do I add a new calendar to a 4D schedule?
  phrasing_ops: 2
  slug: bentley-systems-calendars-api
- baseURL: https://api.bentley.com/library
  baseurl_source: declared
  description: Catalog resources for the iTwin Library API.
  name: Bentley Systems Catalog API
  phrasing_intents:
  - id: GetCatalog
    intent: List component catalogs
    question: Which reusable component catalogs exist in my iTwin?
  - id: CreateCatalog
    intent: Create a component catalog
    question: How do I create a new catalog for reusable components?
  - id: getCatalogsByCatalogId
    intent: Get a component catalog
    question: What are the details of one component catalog?
  - id: UpdateCatalog
    intent: Update a component catalog
    question: Can I rename or edit a component catalog?
  - id: DeleteCatalog
    intent: Delete a component catalog
    question: How do I delete a reusable catalog?
  phrasing_ops: 5
  slug: bentley-systems-catalog-api
- baseURL: https://api.bentley.com/library
  baseurl_source: declared
  description: Categories resources for the iTwin Library API.
  name: Bentley Systems Categories API
  phrasing_intents:
  - id: GetCategories
    intent: List a catalog's categories
    question: What categories are defined in a component catalog?
  - id: CreateCategorie
    intent: Create a category in a catalog
    question: How do I add a new category to a component catalog?
  phrasing_ops: 2
  slug: bentley-systems-categories-api
- baseURL: https://api.bentley.com/curated-content
  baseurl_source: declared
  description: Cesium resources for the iTwin Cesium Curated Content API.
  name: Bentley Systems Cesium API
  phrasing_intents:
  - id: GetCesium
    intent: Get the Cesium geospatial content endpoint
    question: What does the Cesium geospatial content endpoint return?
  - id: CreateCesium
    intent: Create a Cesium geospatial content endpoint
    question: How do I create a Cesium geospatial content endpoint?
  phrasing_ops: 2
  slug: bentley-systems-cesium-api
- baseURL: https://api.bentley.com/changedelements
  baseurl_source: declared
  description: Change Tracking resources for the iTwin Changed Elements API.
  name: Bentley Systems Change Tracking API
  phrasing_intents:
  - id: GetChangeTracking
    intent: Get change tracking results
    question: What changed between two iModel versions?
  - id: CreateChangeTracking
    intent: Create a change tracking report
    question: How do I generate a change tracking report for a version range?
  phrasing_ops: 2
  slug: bentley-systems-change-tracking-api
- baseURL: https://api.bentley.com/imodels
  baseurl_source: declared
  description: Manage changesets that record modifications to an iModel.
  name: Bentley Systems Changesets API
  phrasing_intents:
  - id: GetChangesets
    intent: List changesets in an iModel
    question: What changesets have been committed to an iModel?
  - id: CreateChangeset
    intent: Commit a changeset to an iModel
    question: How do I commit a new changeset to an iModel?
  - id: GetChangeset
    intent: Get one changeset in an iModel
    question: What is recorded in a specific changeset?
  phrasing_ops: 3
  slug: bentley-systems-changesets-api
- baseURL: https://api.bentley.com/issues
  baseurl_source: declared
  description: Comments resources for the iTwin Issues API.
  name: Bentley Systems Comments API
  phrasing_intents:
  - id: GetComments
    intent: List comments on an issue
    question: What comments have been left on an issue?
  - id: CreateComment
    intent: Comment on an issue
    question: How do I add a comment to an issue?
  phrasing_ops: 2
  slug: bentley-systems-comments-api
- baseURL: https://api.bentley.com/changedelements
  baseurl_source: declared
  description: Comparisons resources for the iTwin Changed Elements API.
  name: Bentley Systems Comparisons API
  phrasing_intents:
  - id: GetComparisons
    intent: List comparisons between iModel versions
    question: What comparisons have been run between two versions of my iModel?
  - id: CreateComparison
    intent: Create a comparison between iModel versions
    question: How do I compare two versions of an iModel to see what changed?
  phrasing_ops: 2
  slug: bentley-systems-comparisons-api
- baseURL: https://api.bentley.com/library
  baseurl_source: declared
  description: Components resources for the iTwin Library API.
  name: Bentley Systems Components API
  phrasing_intents:
  - id: GetComponents
    intent: List components in a catalog
    question: What components are in a catalog?
  - id: CreateComponent
    intent: Create a component in a catalog
    question: How do I add a new component to a catalog?
  - id: getCatalogsByCatalogIdComponentsByComponentId
    intent: Get a component in a catalog
    question: How do I look up one component in a catalog?
  - id: UpdateComponent
    intent: Update a component in a catalog
    question: How do I change a component's details in a catalog?
  - id: DeleteComponent
    intent: Delete a component from a catalog
    question: How do I remove a component from a catalog?
  phrasing_ops: 5
  slug: bentley-systems-components-api
- baseURL: https://api.bentley.com/carboncalculation
  baseurl_source: declared
  description: Configurations resources for the iTwin Carbon Calculation API.
  name: Bentley Systems Configurations API
  phrasing_intents:
  - id: GetConfigurations
    intent: List EC3 carbon calculation configurations
    question: Which EC3 configurations exist for my carbon calculations?
  - id: CreateConfiguration
    intent: Create an EC3 carbon calculation configuration
    question: How do I set up a new carbon calculation configuration?
  phrasing_ops: 2
  slug: bentley-systems-configurations-api
- baseURL: https://api.bentley.com/synchronization
  baseurl_source: declared
  description: Connections resources for the iTwin Synchronization API.
  name: Bentley Systems Connections API
  phrasing_intents:
  - id: GetConnections
    intent: List storage connections for an iModel
    question: Which storage connections are set up for my iModel?
  - id: CreateConnection
    intent: Add a storage connection to an iModel
    question: How do I connect an iModel to a storage location for file sync?
  phrasing_ops: 2
  slug: bentley-systems-connections-api
- baseURL: https://api.bentley.com/synchronization
  baseurl_source: declared
  description: Connectors resources for the iTwin Synchronization API.
  name: Bentley Systems Connectors API
  phrasing_intents:
  - id: GetConnectors
    intent: List file synchronization connectors
    question: Which connectors are set up to sync design files into iModels?
  - id: CreateConnector
    intent: Create a file synchronization connector
    question: How do I sync design files from Azure Blob into an iModel?
  phrasing_ops: 2
  slug: bentley-systems-connectors-api
- baseURL: https://api.bentley.com/storage
  baseurl_source: declared
  description: Content resources for the iTwin Storage API.
  name: Bentley Systems Content API
  phrasing_intents:
  - id: GetContent
    intent: Download a file's content
    question: How do I download the current content of a file in an iTwin?
  - id: CreateContent
    intent: Upload content to a file
    question: How do I upload new content to an existing file?
  phrasing_ops: 2
  slug: bentley-systems-content-api
- baseURL: https://api.bentley.com/realitydataanalysis
  baseurl_source: declared
  description: Detectors resources for the iTwin Reality Analysis API.
  name: Bentley Systems Detectors API
  phrasing_intents:
  - id: GetDetectors
    intent: List object detection detectors
    question: Which object detection detectors are available for reality data?
  - id: CreateDetector
    intent: Create a detector
    question: How do I create a new detector for reality data analysis?
  phrasing_ops: 2
  slug: bentley-systems-detectors-api
- baseURL: https://api.bentley.com/sensor-data
  baseurl_source: declared
  description: Devices resources for the iTwin Sensor Data API.
  name: Bentley Systems Devices API
  phrasing_intents:
  - id: GetDevices
    intent: List sensor data devices
    question: Which sensor data devices are registered in my iTwin?
  - id: CreateDevice
    intent: Register a sensor data device
    question: How do I register a new sensor device to send telemetry?
  phrasing_ops: 2
  slug: bentley-systems-devices-api
- baseURL: https://api.bentley.com/webhooks
  baseurl_source: declared
  description: Events resources for the iTwin Webhooks API.
  name: Bentley Systems Events API
  phrasing_intents:
  - id: GetEvents
    intent: List event types for webhooks
    question: Which event types can I subscribe to for webhooks?
  - id: CreateEvent
    intent: Create a webhook event type
    question: How do I register a new event type for webhooks?
  phrasing_ops: 2
  slug: bentley-systems-events-api
- baseURL: https://api.bentley.com/imodels-export
  baseurl_source: declared
  description: Export resources for the iTwin Export API.
  name: Bentley Systems Export API
  phrasing_intents:
  - id: GetExport
    intent: List export jobs
    question: Which export jobs have I created?
  - id: CreateExport
    intent: Start an export job
    question: How do I export an iModel to 3D Tiles or glTF?
  - id: getExportsByExportId
    intent: Get an export job
    question: How do I check the status of one export job?
  - id: UpdateExport
    intent: Update an export job
    question: Can I change an export job after it starts?
  - id: DeleteExport
    intent: Delete an export job
    question: How do I delete an export job I no longer need?
  phrasing_ops: 5
  slug: bentley-systems-export-api
- baseURL: https://api.bentley.com/itwins
  baseurl_source: declared
  description: Exports resources for the iTwins API.
  name: Bentley Systems Exports API
  phrasing_intents:
  - id: GetExports
    intent: List exports for an iTwin
    question: What exports have been created for an iTwin?
  - id: CreateExport
    intent: Export an iTwin
    question: How do I export an iTwin?
  phrasing_ops: 2
  slug: bentley-systems-exports-api
- baseURL: https://api.bentley.com/scenes
  baseurl_source: declared
  description: Extensions resources for the iTwin Scenes API.
  name: Bentley Systems Extensions API
  phrasing_intents:
  - id: GetExtensions
    intent: List extensions on a scene
    question: Which extensions are configured on a viewer scene?
  - id: CreateExtension
    intent: Add an extension to a scene
    question: How do I add a new extension to a viewer scene?
  phrasing_ops: 2
  slug: bentley-systems-extensions-api
- baseURL: https://api.bentley.com/grouping-and-mapping
  baseurl_source: declared
  description: Extractions resources for the iTwin Grouping and Mapping API.
  name: Bentley Systems Extractions API
  phrasing_intents:
  - id: GetExtractions
    intent: List element extractions for a mapping
    question: Which elements are extracted for a grouping mapping?
  - id: CreateExtraction
    intent: Create an element extraction for a mapping
    question: How do I add a new element extraction to a mapping?
  phrasing_ops: 2
  slug: bentley-systems-extractions-api
- baseURL: https://api.bentley.com/geospatial-features
  baseurl_source: declared
  description: Features resources for the iTwin Geospatial Features API.
  name: Bentley Systems Features API
  phrasing_intents:
  - id: GetFeatures
    intent: List geospatial feature collections
    question: Which GeoJSON feature collections exist in my project?
  - id: CreateFeature
    intent: Create a geospatial feature collection
    question: How do I add a new GeoJSON feature collection to my project?
  - id: getCollectionsByCollectionId
    intent: Get one geospatial feature collection
    question: What are the details of a specific feature collection?
  - id: UpdateFeature
    intent: Update a geospatial feature collection
    question: Can I change the geometry of an existing feature collection?
  - id: DeleteFeature
    intent: Delete a geospatial feature collection
    question: How do I remove a feature collection from my project?
  phrasing_ops: 5
  slug: bentley-systems-features-api
- baseURL: https://api.bentley.com/storage
  baseurl_source: declared
  description: Files resources for the iTwin Storage API.
  name: Bentley Systems Files API
  phrasing_intents:
  - id: GetFiles
    intent: List files in a folder
    question: Which files are stored in a given folder?
  - id: CreateFile
    intent: Upload a file into a folder
    question: How do I upload a file into an iTwin folder?
  - id: getFilesByFileId
    intent: Get a file
    question: How do I look up one file by its ID?
  - id: UpdateFile
    intent: Update a file
    question: How do I change the details of an existing file?
  - id: DeleteFile
    intent: Delete a file
    question: How do I delete a file from an iTwin folder?
  phrasing_ops: 5
  slug: bentley-systems-files-api
- baseURL: https://api.bentley.com/storage
  baseurl_source: declared
  description: Folders resources for the iTwin Storage API.
  name: Bentley Systems Folders API
  phrasing_intents:
  - id: GetFolders
    intent: List subfolders of a folder
    question: What folders are inside a given folder?
  - id: CreateFolder
    intent: Create a folder inside a folder
    question: How do I create a new folder inside an existing folder?
  phrasing_ops: 2
  slug: bentley-systems-folders-api
- baseURL: https://api.bentley.com/issues
  baseurl_source: declared
  description: Forms resources for the iTwin Issues API.
  name: Bentley Systems Forms API
  phrasing_intents:
  - id: GetForms
    intent: List issue forms
    question: What issue forms are available for creating issues?
  - id: CreateForm
    intent: Create an issue form
    question: How do I create a new form for issues?
  phrasing_ops: 2
  slug: bentley-systems-forms-api
- baseURL: https://api.bentley.com/accesscontrol
  baseurl_source: declared
  description: Groups resources for the iTwin Access Control API.
  name: Bentley Systems Groups API
  phrasing_intents:
  - id: GetGroups
    intent: List groups in an iTwin
    question: Which groups are defined in my iTwin?
  - id: CreateGroup
    intent: Create a group in an iTwin
    question: How do I create a new group for an iTwin?
  - id: getMappingsByMappingIdGroups
    intent: List groups mapped to a grouping mapping
    question: Which groups are mapped by a grouping mapping?
  - id: postMappingsByMappingIdGroups
    intent: Add a group to a grouping mapping
    question: How do I add a group to a grouping mapping?
  - id: getGroups
    intent: List all groups
    question: What groups exist across all my iTwins?
  - id: postGroups
    intent: Create a group
    question: How do I create a group without an iTwin context?
  - id: getGroupsByGroupId
    intent: Get a group
    question: How do I look up one group by its ID?
  - id: UpdateGroup
    intent: Update a group
    question: How do I rename or change a group?
  phrasing_ops: 9
  slug: bentley-systems-groups-api
- baseURL: https://api.bentley.com/savedviews
  baseurl_source: declared
  description: Images resources for the iTwin Saved Views API.
  name: Bentley Systems Images API
  phrasing_intents:
  - id: GetImages
    intent: Get a saved view image
    question: Can I download a thumbnail of a saved view?
  - id: CreateImage
    intent: Generate a saved view image
    question: How do I generate a thumbnail of a saved view?
  phrasing_ops: 2
  slug: bentley-systems-images-api
- baseURL: https://api.bentley.com/imodels
  baseurl_source: declared
  description: Create, query, clone, fork, and delete iModels.
  name: Bentley Systems iModels API
  phrasing_intents:
  - id: GetIModels
    intent: List iModels in an iTwin
    question: Which iModels exist in my iTwin?
  - id: CreateIModel
    intent: Create an iModel
    question: How do I create a new iModel in an iTwin?
  - id: GetIModel
    intent: Get an iModel
    question: What are the details of one iModel?
  - id: UpdateIModel
    intent: Update an iModel's name or description
    question: Can I rename an existing iModel?
  - id: DeleteIModel
    intent: Delete an iModel
    question: How do I delete an iModel?
  - id: CloneIModel
    intent: Clone an iModel into an iTwin
    question: How do I copy an iModel into another iTwin?
  - id: ForkIModel
    intent: Fork an iModel into an iTwin
    question: Can I create a new iTwin from an existing iModel?
  phrasing_ops: 7
  slug: bentley-systems-imodels-api
- baseURL: https://api.bentley.com/forms
  baseurl_source: declared
  description: Instances resources for the iTwin Forms API.
  name: Bentley Systems Instances API
  phrasing_intents:
  - id: GetInstances
    intent: List form instances
    question: Which inspection forms have been submitted?
  - id: CreateInstance
    intent: Submit a form instance
    question: How do I submit a checklist form for an inspection?
  - id: getFormsByFormId
    intent: Get a form instance
    question: Can I fetch one submitted form instance?
  - id: UpdateInstance
    intent: Update a form instance
    question: Can I edit answers on a form I already submitted?
  - id: DeleteInstance
    intent: Delete a form instance
    question: Can I delete a submitted inspection form?
  phrasing_ops: 5
  slug: bentley-systems-instances-api
- baseURL: https://api.bentley.com/accesscontrol
  baseurl_source: declared
  description: Invitations resources for the iTwin Access Control API.
  name: Bentley Systems Invitations API
  phrasing_intents:
  - id: GetInvitations
    intent: List invitations to an iTwin
    question: Who has been invited to an iTwin?
  - id: CreateInvitation
    intent: Invite someone to an iTwin
    question: How do I invite a colleague to an iTwin?
  phrasing_ops: 2
  slug: bentley-systems-invitations-api
- baseURL: https://api.bentley.com/issues
  baseurl_source: declared
  description: Issues resources for the iTwin Issues API.
  name: Bentley Systems Issues API
  phrasing_intents:
  - id: GetIssues
    intent: List issues
    question: What issues are open on my project?
  - id: CreateIssue
    intent: Create an issue
    question: How do I log a defect or observation as an issue?
  - id: getByIssueId
    intent: Get an issue
    question: What are the details of one issue?
  - id: UpdateIssue
    intent: Update an issue
    question: Can I change the status or assignee of an issue?
  - id: DeleteIssue
    intent: Delete an issue
    question: How do I delete an issue?
  phrasing_ops: 5
  slug: bentley-systems-issues-api
- baseURL: https://api.bentley.com/itwins
  baseurl_source: declared
  description: iTwins resources for the iTwins API.
  name: Bentley Systems iTwins API
  phrasing_intents:
  - id: GetiTwins
    intent: List iTwins
    question: Which iTwins do I have access to?
  - id: CreateiTwin
    intent: Create an iTwin
    question: How do I create a new iTwin container?
  phrasing_ops: 2
  slug: bentley-systems-itwins-api
- baseURL: https://api.bentley.com/accesscontrol
  baseurl_source: declared
  description: Jobs resources for the iTwin Access Control API.
  name: Bentley Systems Jobs API
  phrasing_intents:
  - id: GetJobs
    intent: List jobs in an iTwin
    question: Which jobs are running in an iTwin?
  - id: CreateJob
    intent: Create a job in an iTwin
    question: How do I start a new job inside an iTwin?
  - id: getEc3Jobs
    intent: List EC3 jobs
    question: What EC3 jobs have been run?
  - id: postEc3Jobs
    intent: Create an EC3 job
    question: How do I create an EC3 job?
  - id: getJobs
    intent: List all jobs across iTwins
    question: Which jobs exist across all iTwins?
  - id: postJobs
    intent: Create a job across iTwins
    question: How do I create a job that spans all iTwins?
  - id: getJobsByJobId
    intent: Get a job
    question: What is the status of a specific job?
  - id: UpdateJob
    intent: Update a job
    question: How do I update a job's settings?
  phrasing_ops: 11
  slug: bentley-systems-jobs-api
- baseURL: https://api.bentley.com/scenes
  baseurl_source: declared
  description: Layers resources for the iTwin Scenes API.
  name: Bentley Systems Layers API
  phrasing_intents:
  - id: GetLayers
    intent: List layers in a scene
    question: What layers are in a viewer scene?
  - id: CreateLayer
    intent: Add a layer to a scene
    question: How do I add a new layer to a viewer scene?
  - id: getBySceneIdLayersByLayerId
    intent: Get a layer in a scene
    question: How do I read one layer's settings in a scene?
  - id: UpdateLayer
    intent: Update a layer in a scene
    question: How do I change a layer's visibility or order in a scene?
  - id: DeleteLayer
    intent: Remove a layer from a scene
    question: How do I remove a layer from a viewer scene?
  phrasing_ops: 5
  slug: bentley-systems-layers-api
- baseURL: https://api.bentley.com/imodels
  baseurl_source: declared
  description: Acquire and release element-level locks during authoring.
  name: Bentley Systems Locks API
  phrasing_intents:
  - id: GetLocks
    intent: List locks on an iModel
    question: Which users hold locks on an iModel?
  - id: UpdateLocks
    intent: Update locks on an iModel
    question: Can I change the locks on an iModel?
  phrasing_ops: 2
  slug: bentley-systems-locks-api
- baseURL: https://api.bentley.com/grouping-and-mapping
  baseurl_source: declared
  description: Mappings resources for the iTwin Grouping and Mapping API.
  name: Bentley Systems Mappings API
  phrasing_intents:
  - id: GetMappings
    intent: List all mappings
    question: What mappings are defined in my project?
  - id: CreateMapping
    intent: Create a mapping
    question: How do I define a new mapping?
  - id: getMappingsByMappingId
    intent: Get a mapping
    question: What does a specific mapping contain?
  - id: UpdateMapping
    intent: Update a mapping
    question: Can I change an existing mapping?
  - id: DeleteMapping
    intent: Delete a mapping
    question: How do I remove a mapping?
  - id: getReportingMappings
    intent: List reporting mappings
    question: Which mappings are used for reporting?
  - id: postReportingMappings
    intent: Create a reporting mapping
    question: How do I create a mapping for reporting?
  - id: getReportingMappingsByMappingId
    intent: Retrieve a single reporting mapping by ID
    question: What are the settings of one particular reporting mapping I already know the ID of?
  phrasing_ops: 12
  slug: bentley-systems-mappings-api
- baseURL: https://api.bentley.com/carboncalculation
  baseurl_source: declared
  description: Materials resources for the iTwin Carbon Calculation API.
  name: Bentley Systems Materials API
  phrasing_intents:
  - id: GetMaterials
    intent: List EC3 materials
    question: Which materials are available for carbon calculations?
  - id: CreateMaterial
    intent: Add a material to EC3
    question: How do I add a new material to EC3?
  phrasing_ops: 2
  slug: bentley-systems-materials-api
- baseURL: https://api.bentley.com/users
  baseurl_source: declared
  description: Me resources for the iTwin Users API.
  name: Bentley Systems Me API
  phrasing_intents:
  - id: GetMe
    intent: Get my iTwin user profile
    question: What profile information is available for the user I'm signed in as?
  - id: CreateMe
    intent: Create my iTwin user profile
    question: How do I create a user profile for the signed-in user?
  phrasing_ops: 2
  slug: bentley-systems-me-api
- baseURL: https://api.bentley.com/accesscontrol
  baseurl_source: declared
  description: Members resources for the iTwin Access Control API.
  name: Bentley Systems Members API
  phrasing_intents:
  - id: GetMembers
    intent: List members of an iTwin
    question: Who has access to my iTwin?
  - id: CreateMember
    intent: Add a member to an iTwin
    question: How do I invite a user to an iTwin?
  phrasing_ops: 2
  slug: bentley-systems-members-api
- baseURL: https://api.bentley.com/mesh-export
  baseurl_source: declared
  description: Mesh Export resources for the iTwin Mesh Export API.
  name: Bentley Systems Mesh Export API
  phrasing_intents:
  - id: GetMeshExport
    intent: List mesh exports
    question: Which mesh exports have I created?
  - id: CreateMeshExport
    intent: Create a mesh export
    question: How do I export 3D mesh geometry from an iModel?
  - id: getByExportId
    intent: Get a mesh export
    question: What is the status of one mesh export?
  - id: UpdateMeshExport
    intent: Update a mesh export
    question: Can I update an existing mesh export?
  - id: DeleteMeshExport
    intent: Delete a mesh export
    question: How do I delete a mesh export I no longer need?
  phrasing_ops: 5
  slug: bentley-systems-mesh-export-api
- baseURL: https://api.bentley.com/pnid
  baseurl_source: declared
  description: Models resources for the iTwin P&ID to iTwin API.
  name: Bentley Systems Models API
  phrasing_intents:
  - id: GetModels
    intent: List models
    question: Which models exist in my project?
  - id: CreateModel
    intent: Create a model
    question: How do I create a new model?
  phrasing_ops: 2
  slug: bentley-systems-models-api
- baseURL: https://api.bentley.com/namedgroups
  baseurl_source: declared
  description: Named Groups resources for the iTwin Named Groups API.
  name: Bentley Systems Named Groups API
  phrasing_intents:
  - id: GetNamedGroups
    intent: List named groups
    question: Which named groups have I saved in my iTwin?
  - id: CreateNamedGroup
    intent: Create a named group
    question: How do I save a selection as a named group?
  - id: getByGroupId
    intent: Get a named group
    question: What is the definition of one named group?
  - id: UpdateNamedGroup
    intent: Update a named group
    question: Can I change the definition of an existing named group?
  - id: DeleteNamedGroup
    intent: Delete a named group
    question: How do I delete a named group I no longer need?
  phrasing_ops: 5
  slug: bentley-systems-named-groups-api
- baseURL: https://api.bentley.com/imodels
  baseurl_source: declared
  description: Create and query named versions that pin a point in an iModel's history.
  name: Bentley Systems Named Versions API
  phrasing_intents:
  - id: GetNamedVersions
    intent: List named versions of an iModel
    question: What named versions exist in my iModel?
  - id: CreateNamedVersion
    intent: Create a named version from a changeset
    question: How do I create a named version from a changeset?
  - id: GetNamedVersion
    intent: Get a named version
    question: What changesets make up a named version?
  phrasing_ops: 3
  slug: bentley-systems-named-versions-api
- baseURL: https://api.bentley.com/sensor-data
  baseurl_source: declared
  description: Observations resources for the iTwin Sensor Data API.
  name: Bentley Systems Observations API
  phrasing_intents:
  - id: GetObservations
    intent: List sensor observations
    question: What sensor data has been recorded for my assets?
  - id: CreateObservation
    intent: Record a sensor observation
    question: How do I send a new sensor reading into the store?
  phrasing_ops: 2
  slug: bentley-systems-observations-api
- baseURL: https://api.bentley.com/library
  baseurl_source: declared
  description: Parameters resources for the iTwin Library API.
  name: Bentley Systems Parameters API
  phrasing_intents:
  - id: GetParameters
    intent: List a component's parameters
    question: What parameters does a component in my catalog support?
  - id: CreateParameter
    intent: Add a parameter to a component
    question: How do I add a new parameter to a component in a catalog?
  phrasing_ops: 2
  slug: bentley-systems-parameters-api
- baseURL: https://api.bentley.com/accesscontrol
  baseurl_source: declared
  description: Permissions resources for the iTwin Access Control API.
  name: Bentley Systems Permissions API
  phrasing_intents:
  - id: GetPermissions
    intent: List permissions on an iTwin
    question: Which users have what permissions on an iTwin?
  - id: CreatePermission
    intent: Grant a permission on an iTwin
    question: How do I give a user a permission on an iTwin?
  phrasing_ops: 2
  slug: bentley-systems-permissions-api
- baseURL: https://api.bentley.com/edfs
  baseurl_source: declared
  description: Policies resources for the Enterprise Data Federation Service (EDFS) API.
  name: Bentley Systems Policies API
  phrasing_intents:
  - id: GetPolicies
    intent: List data access policies
    question: What data access policies are configured?
  - id: CreatePolicie
    intent: Create a data access policy
    question: How do I create a new data access policy?
  phrasing_ops: 2
  slug: bentley-systems-policies-api
- baseURL: https://api.bentley.com/grouping-and-mapping
  baseurl_source: declared
  description: Properties resources for the iTwin Grouping and Mapping API.
  name: Bentley Systems Properties API
  phrasing_intents:
  - id: GetProperties
    intent: List properties in a group mapping
    question: What properties are mapped to a group in a property mapping?
  - id: CreatePropertie
    intent: Add a property to a group mapping
    question: How do I add a property to a group in a property mapping?
  phrasing_ops: 2
  slug: bentley-systems-properties-api
- baseURL: https://api.bentley.com/edfs
  baseurl_source: declared
  description: Queries resources for the Enterprise Data Federation Service (EDFS) API.
  name: Bentley Systems Queries API
  phrasing_intents:
  - id: GetQueries
    intent: List saved queries
    question: Which saved queries do I have?
  - id: CreateQuerie
    intent: Save a new query
    question: How do I save a new query?
  phrasing_ops: 2
  slug: bentley-systems-queries-api
- baseURL: https://api.bentley.com/reality-management
  baseurl_source: declared
  description: Reality Data resources for the iTwin Reality Management API.
  name: Bentley Systems Reality Data API
  phrasing_intents:
  - id: GetRealityData
    intent: List reality data
    question: What reality data is available in my project?
  - id: CreateRealityData
    intent: Create reality data
    question: How do I add a new reality data record?
  - id: getRealityDataByRealityDataId
    intent: Get a reality data record
    question: How do I look up one reality data record by ID?
  - id: UpdateRealityData
    intent: Update reality data
    question: How do I edit an existing reality data record?
  - id: DeleteRealityData
    intent: Delete reality data
    question: How do I delete a reality data record?
  phrasing_ops: 5
  slug: bentley-systems-reality-data-api
- baseURL: https://api.bentley.com/itwins
  baseurl_source: declared
  description: Recents resources for the iTwins API.
  name: Bentley Systems Recents API
  phrasing_intents:
  - id: GetRecents
    intent: List recently used iTwins
    question: Which iTwins have I worked with most recently?
  - id: CreateRecent
    intent: Add an iTwin to my recent picks
    question: How do I mark an iTwin as recently used?
  phrasing_ops: 2
  slug: bentley-systems-recents-api
- baseURL: https://api.bentley.com/carboncalculation
  baseurl_source: declared
  description: Reports resources for the iTwin Carbon Calculation API.
  name: Bentley Systems Reports API
  phrasing_intents:
  - id: GetReports
    intent: List EC3 reports
    question: Which reports exist in the EC3 reporting service?
  - id: CreateReport
    intent: Create an EC3 report
    question: How do I create a new report in EC3?
  - id: getReportingReports
    intent: List reporting reports
    question: Which reports are available in reporting?
  - id: postReportingReports
    intent: Create a reporting report
    question: How do I create a report in the reporting service?
  - id: getReportingReportsByReportId
    intent: Get a reporting report
    question: How do I view one report in the reporting service?
  - id: UpdateReport
    intent: Update a reporting report
    question: How do I edit an existing report in reporting?
  - id: DeleteReport
    intent: Delete a reporting report
    question: How do I delete a report from the reporting service?
  - id: getReportingReportsByReportIdDatasources
    intent: List a reporting report's data sources
    question: Which data sources feed a reporting report?
  phrasing_ops: 9
  slug: bentley-systems-reports-api
- baseURL: https://api.bentley.com/itwins
  baseurl_source: declared
  description: Repositories resources for the iTwins API.
  name: Bentley Systems Repositories API
  phrasing_intents:
  - id: GetRepositories
    intent: List repositories in an iTwin
    question: What repositories exist in my iTwin?
  - id: CreateRepositorie
    intent: Create a repository in an iTwin
    question: How do I create a new storage container in an iTwin?
  phrasing_ops: 2
  slug: bentley-systems-repositories-api
- baseURL: https://api.bentley.com/schedules
  baseurl_source: declared
  description: Resources resources for the iTwin Schedules API.
  name: Bentley Systems Resources API
  phrasing_intents:
  - id: GetResources
    intent: List resources on a schedule
    question: What resources are defined on a construction schedule?
  - id: CreateResource
    intent: Add a resource to a schedule
    question: How do I add a new resource to a construction schedule?
  - id: getByScheduleIdResourcesByResourceId
    intent: Get one resource on a schedule
    question: How do I look up a single resource on a schedule?
  - id: UpdateResource
    intent: Update a resource on a schedule
    question: How do I edit an existing resource on a schedule?
  - id: DeleteResource
    intent: Delete a resource from a schedule
    question: How do I remove a resource from a construction schedule?
  phrasing_ops: 5
  slug: bentley-systems-resources-api
- baseURL: https://api.bentley.com/accesscontrol
  baseurl_source: declared
  description: Roles resources for the iTwin Access Control API.
  name: Bentley Systems Roles API
  phrasing_intents:
  - id: GetRoles
    intent: List roles on an iTwin
    question: Which roles and permissions are set on an iTwin?
  - id: CreateRole
    intent: Create a role on an iTwin
    question: How do I add a new role to an iTwin?
  phrasing_ops: 2
  slug: bentley-systems-roles-api
- baseURL: https://api.bentley.com/clashdetection
  baseurl_source: declared
  description: Runs resources for the iTwin Clash Detection API.
  name: Bentley Systems Runs API
  phrasing_intents:
  - id: GetRuns
    intent: List runs across all projects
    question: Which runs have been started across all my projects?
  - id: CreateRun
    intent: Start a new run
    question: How do I kick off a new run?
  - id: getRunsByRunId
    intent: Get one run
    question: What is the status of a specific run?
  - id: UpdateRun
    intent: Update a run
    question: Can I change a run's settings after it starts?
  - id: DeleteRun
    intent: Delete a run
    question: How do I delete a run I no longer need?
  - id: getImodelsByIModelIdStorageConnectionsByConnectionIdRun
    intent: Start a run on an iModel storage connection
    question: How do I kick off a run on an iModel storage connection?
  - id: postImodelsByIModelIdStorageConnectionsByConnectionIdRun
    intent: Run a transformation from a storage connection
    question: How do I trigger a transform on an iModel from an external storage connection?
  - id: getByTransformationIdRun
    intent: Start a run on a transformation
    question: How do I kick off a run on a transformation?
  phrasing_ops: 9
  slug: bentley-systems-runs-api
- baseURL: https://api.bentley.com/savedviews
  baseurl_source: declared
  description: Saved Views resources for the iTwin Saved Views API.
  name: Bentley Systems Saved Views API
  phrasing_intents:
  - id: GetSavedViews
    intent: List saved views in an iModel
    question: Which saved views have I stored in an iModel?
  - id: CreateSavedView
    intent: Save a new view in an iModel
    question: How do I save a camera position and display style as a saved view?
  - id: getBySavedViewId
    intent: Get one saved view
    question: What camera and display settings does a specific saved view have?
  - id: UpdateSavedView
    intent: Update a saved view
    question: Can I change the camera or display style of an existing saved view?
  - id: DeleteSavedView
    intent: Delete a saved view
    question: How do I remove a saved view I no longer need?
  phrasing_ops: 5
  slug: bentley-systems-saved-views-api
- baseURL: https://api.bentley.com/scenes
  baseurl_source: declared
  description: Scenes resources for the iTwin Scenes API.
  name: Bentley Systems Scenes API
  phrasing_intents:
  - id: GetScenes
    intent: List 3D viewer scenes
    question: Which 3D viewer scenes have I created?
  - id: CreateScene
    intent: Create a 3D viewer scene
    question: How do I create a new viewer scene?
  - id: getBySceneId
    intent: Get a 3D viewer scene
    question: What are the details of one viewer scene?
  - id: UpdateScene
    intent: Update a 3D viewer scene
    question: How do I change the settings of a viewer scene?
  - id: DeleteScene
    intent: Delete a 3D viewer scene
    question: How do I delete a viewer scene?
  phrasing_ops: 5
  slug: bentley-systems-scenes-api
- baseURL: https://api.bentley.com/schedules
  baseurl_source: declared
  description: Schedules resources for the iTwin Schedules API.
  name: Bentley Systems Schedules API
  phrasing_intents:
  - id: GetSchedules
    intent: List construction schedules
    question: Which construction schedules exist in my project?
  - id: CreateSchedule
    intent: Create a construction schedule
    question: How do I create a new construction schedule?
  - id: getByScheduleId
    intent: Get a construction schedule
    question: How do I view one construction schedule?
  - id: UpdateSchedule
    intent: Update a construction schedule
    question: How do I edit an existing construction schedule?
  - id: DeleteSchedule
    intent: Delete a construction schedule
    question: How do I delete a construction schedule?
  phrasing_ops: 5
  slug: bentley-systems-schedules-api
- baseURL: https://api.bentley.com/edfs
  baseurl_source: declared
  description: Schemas resources for the Enterprise Data Federation Service (EDFS) API.
  name: Bentley Systems Schemas API
  phrasing_intents:
  - id: GetSchemas
    intent: List data schemas
    question: Which data schemas are available for federation?
  - id: CreateSchema
    intent: Create a data schema
    question: How do I define a new schema for federated data?
  phrasing_ops: 2
  slug: bentley-systems-schemas-api
- baseURL: https://api.bentley.com/sensor-data
  baseurl_source: declared
  description: Sensors resources for the iTwin Sensor Data API.
  name: Bentley Systems Sensors API
  phrasing_intents:
  - id: GetSensors
    intent: List sensors
    question: Which sensors are registered in my iTwin?
  - id: CreateSensor
    intent: Register a sensor
    question: How do I register a new sensor?
  phrasing_ops: 2
  slug: bentley-systems-sensors-api
- baseURL: https://api.bentley.com/accesscontrol
  baseurl_source: declared
  description: Shares resources for the iTwin Access Control API.
  name: Bentley Systems Shares API
  phrasing_intents:
  - id: GetShares
    intent: List shares on an iTwin
    question: Who has been given access to my iTwin?
  - id: CreateShare
    intent: Share an iTwin with a user
    question: How do I share an iTwin with a colleague?
  phrasing_ops: 2
  slug: bentley-systems-shares-api
- baseURL: https://api.bentley.com/synchronization
  baseurl_source: declared
  description: Source Files resources for the iTwin Synchronization API.
  name: Bentley Systems Source Files API
  phrasing_intents:
  - id: GetSourceFiles
    intent: List source files in a storage connection
    question: Which native design files are in my storage connection?
  - id: CreateSourceFile
    intent: Add a source file to a storage connection
    question: How do I add a native design file to a storage connection?
  phrasing_ops: 2
  slug: bentley-systems-source-files-api
- baseURL: https://api.bentley.com/edfs
  baseurl_source: declared
  description: Sources resources for the Enterprise Data Federation Service (EDFS) API.
  name: Bentley Systems Sources API
  phrasing_intents:
  - id: GetSources
    intent: List data sources
    question: Which data sources are configured for federation?
  - id: CreateSource
    intent: Add a data source
    question: How do I add a new source for federated data?
  - id: getSourcesBySourceId
    intent: Get a data source
    question: What are the details of one data source?
  - id: UpdateSource
    intent: Update a data source
    question: How do I change the configuration of an existing source?
  - id: DeleteSource
    intent: Delete a data source
    question: How do I remove a source from federation?
  phrasing_ops: 5
  slug: bentley-systems-sources-api
- baseURL: https://api.bentley.com/clashdetection
  baseurl_source: declared
  description: Suppression Rules resources for the iTwin Clash Detection API.
  name: Bentley Systems Suppression Rules API
  phrasing_intents:
  - id: GetSuppressionRules
    intent: List clash suppression rules
    question: Which suppression rules are defined for my clash detection?
  - id: CreateSuppressionRule
    intent: Create a clash suppression rule
    question: How do I suppress clashes between two element types?
  phrasing_ops: 2
  slug: bentley-systems-suppression-rules-api
- baseURL: https://api.bentley.com/pnid
  baseurl_source: declared
  description: Symbols resources for the iTwin P&ID to iTwin API.
  name: Bentley Systems Symbols API
  phrasing_intents:
  - id: GetSymbols
    intent: List symbols in the symbol library
    question: What symbols are available in the symbol library?
  - id: CreateSymbol
    intent: Add a new symbol to the library
    question: How do I add a custom symbol to the symbol library?
  phrasing_ops: 2
  slug: bentley-systems-symbols-api
- baseURL: https://api.bentley.com/library
  baseurl_source: declared
  description: Tags resources for the iTwin Library API.
  name: Bentley Systems Tags API
  phrasing_intents:
  - id: GetTags
    intent: List tags in a catalog
    question: What tags are defined in a design catalog?
  - id: CreateTag
    intent: Create a tag in a catalog
    question: How do I add a new tag to a design catalog?
  - id: getBySavedViewIdTags
    intent: List tags on a saved view
    question: Which tags are applied to a saved view?
  - id: postBySavedViewIdTags
    intent: Tag a saved view
    question: How do I apply a tag to a saved view?
  phrasing_ops: 4
  slug: bentley-systems-tags-api
- baseURL: https://api.bentley.com/schedules
  baseurl_source: declared
  description: Tasks resources for the iTwin Schedules API.
  name: Bentley Systems Tasks API
  phrasing_intents:
  - id: GetTasks
    intent: List tasks in a schedule
    question: What tasks are in my 4D schedule?
  - id: CreateTask
    intent: Add a task to a schedule
    question: How do I add a new task to a schedule?
  - id: getByScheduleIdTasksByTaskId
    intent: Get one task in a schedule
    question: Can I fetch a single task by its ID?
  - id: UpdateTask
    intent: Update a task in a schedule
    question: Can I change a task's details in a schedule?
  - id: DeleteTask
    intent: Delete a task from a schedule
    question: How do I remove a task from a schedule?
  phrasing_ops: 5
  slug: bentley-systems-tasks-api
- baseURL: https://api.bentley.com/carboncalculation
  baseurl_source: declared
  description: Templates resources for the iTwin Carbon Calculation API.
  name: Bentley Systems Templates API
  phrasing_intents:
  - id: GetTemplates
    intent: List EC3 templates
    question: What templates are available in EC3?
  - id: CreateTemplate
    intent: Create an EC3 template
    question: How do I create a new template in EC3?
  - id: getFormDefinitions
    intent: List form templates
    question: Which form templates exist?
  - id: postFormDefinitions
    intent: Create a form template
    question: How do I create a form template?
  - id: getFormDefinitionsByDefinitionId
    intent: Get a form template
    question: How do I fetch one form template?
  - id: UpdateTemplate
    intent: Update a form template
    question: How do I edit a form template?
  - id: DeleteTemplate
    intent: Delete a form template
    question: How do I delete a form template?
  phrasing_ops: 7
  slug: bentley-systems-templates-api
- baseURL: https://api.bentley.com/clashdetection
  baseurl_source: declared
  description: Tests resources for the iTwin Clash Detection API.
  name: Bentley Systems Tests API
  phrasing_intents:
  - id: GetTests
    intent: List clash detection tests
    question: Which clash detection tests have I defined?
  - id: CreateTest
    intent: Create a clash detection test
    question: How do I define a new clash test?
  - id: getTestsByTestId
    intent: Get a clash detection test
    question: What are the settings of one clash test?
  - id: UpdateTest
    intent: Update a clash detection test
    question: Can I change the settings of an existing clash test?
  - id: DeleteTest
    intent: Delete a clash detection test
    question: How do I remove a clash test?
  phrasing_ops: 5
  slug: bentley-systems-tests-api
- baseURL: https://api.bentley.com/imodels
  baseurl_source: declared
  description: Retrieve iModel preview thumbnails.
  name: Bentley Systems Thumbnails API
  phrasing_intents:
  - id: GetThumbnail
    intent: Get an iModel's thumbnail
    question: Can I fetch the thumbnail image of an iModel?
  phrasing_ops: 1
  slug: bentley-systems-thumbnails-api
- baseURL: https://api.bentley.com/transformations
  baseurl_source: declared
  description: Transformations resources for the iTwin Transformations API.
  name: Bentley Systems Transformations API
  phrasing_intents:
  - id: GetTransformations
    intent: List transformation jobs
    question: What transformation jobs have I submitted?
  - id: CreateTransformation
    intent: Submit a transformation job
    question: How do I convert an iModel into another format?
  - id: getByTransformationId
    intent: Get a transformation job
    question: What is the status of one transformation job?
  - id: UpdateTransformation
    intent: Update a transformation job
    question: Can I change the settings of a transformation job after creating it?
  - id: DeleteTransformation
    intent: Delete a transformation job
    question: Can I cancel a transformation job I no longer need?
  phrasing_ops: 5
  slug: bentley-systems-transformations-api
- baseURL: https://api.bentley.com/storage
  baseurl_source: declared
  description: Trash resources for the iTwin Storage API.
  name: Bentley Systems Trash API
  phrasing_intents:
  - id: GetTrash
    intent: List items in the recycle bin
    question: What is in my iTwin's recycle bin?
  - id: CreateTrash
    intent: Move items to the recycle bin
    question: How do I delete a file or folder into the recycle bin?
  phrasing_ops: 2
  slug: bentley-systems-trash-api
- baseURL: https://api.bentley.com/imodels
  baseurl_source: declared
  description: Manage user access and statistics for iModels.
  name: Bentley Systems Users API
  phrasing_intents:
  - id: GetIModelUsers
    intent: List users of an iModel
    question: Who are the users of a specific iModel?
  - id: GetIModelUser
    intent: Get one user on an iModel
    question: How do I look up a single user on an iModel?
  - id: GetUsers
    intent: List all users
    question: How do I get the full list of users in the system?
  - id: CreateUser
    intent: Create a user
    question: How do I add a new user to the system?
  - id: getUsersByUserId
    intent: Get a user by ID
    question: How do I look up a user when I only have their user ID?
  - id: UpdateUser
    intent: Update a user
    question: How do I change a user's details?
  - id: DeleteUser
    intent: Delete a user
    question: How do I remove a user account?
  phrasing_ops: 7
  slug: bentley-systems-users-api
- baseURL: https://api.bentley.com/storage
  baseurl_source: declared
  description: Versions resources for the iTwin Storage API.
  name: Bentley Systems Versions API
  phrasing_intents:
  - id: GetVersions
    intent: List a file's versions
    question: What versions exist for a file in my storage?
  - id: CreateVersion
    intent: Create a new version of a file
    question: How do I add a new version to a stored file?
  phrasing_ops: 2
  slug: bentley-systems-versions-api
- baseURL: https://api.bentley.com/webhooks
  baseurl_source: declared
  description: Webhooks resources for the iTwin Webhooks API.
  name: Bentley Systems Webhooks API
  phrasing_intents:
  - id: GetWebhooks
    intent: List webhook subscriptions
    question: Which webhook subscriptions have I created?
  - id: CreateWebhook
    intent: Create a webhook subscription
    question: How do I get notified when an iTwin event happens?
  - id: getBySubscriptionId
    intent: Get one webhook subscription
    question: What URL and events does a specific webhook subscribe to?
  - id: UpdateWebhook
    intent: Update a webhook subscription
    question: Can I change the URL a webhook posts to?
  - id: DeleteWebhook
    intent: Delete a webhook subscription
    question: How do I stop a webhook from receiving events?
  phrasing_ops: 5
  slug: bentley-systems-webhooks-api
- baseURL: https://api.bentley.com/schedules
  baseurl_source: declared
  description: Work Breakdown resources for the iTwin Schedules API.
  name: Bentley Systems Work Breakdown API
  phrasing_intents:
  - id: GetWorkBreakdown
    intent: Get a schedule's work breakdown
    question: What tasks and subtasks make up a construction schedule?
  - id: CreateWorkBreakdown
    intent: Create a work breakdown for a schedule
    question: How do I define a work breakdown structure for a schedule?
  phrasing_ops: 2
  slug: bentley-systems-work-breakdown-api
- baseURL: https://api.bentley.com/issues
  baseurl_source: declared
  description: Workflow resources for the iTwin Issues API.
  name: Bentley Systems Workflow API
  phrasing_intents:
  - id: GetWorkflow
    intent: Get an issue's workflow
    question: What workflow steps has an issue gone through?
  - id: CreateWorkflow
    intent: Start an issue's workflow
    question: How do I kick off the workflow for an issue?
  phrasing_ops: 2
  slug: bentley-systems-workflow-api
- baseURL: https://api.bentley.com/contextcapture
  baseurl_source: declared
  description: Workspaces resources for the iTwin Reality Modeling API.
  name: Bentley Systems Workspaces API
  phrasing_intents:
  - id: GetWorkspaces
    intent: List reality modeling workspaces
    question: Which reality modeling workspaces do I have?
  - id: CreateWorkspace
    intent: Create a reality modeling workspace
    question: How do I start a new ContextCapture workspace?
  - id: getWorkspacesByWorkspaceId
    intent: Get a reality modeling workspace
    question: What are the details of one workspace?
  - id: UpdateWorkspace
    intent: Update a reality modeling workspace
    question: Can I change the settings of an existing workspace?
  - id: DeleteWorkspace
    intent: Delete a reality modeling workspace
    question: How do I delete a workspace I no longer need?
  phrasing_ops: 5
  slug: bentley-systems-workspaces-api
- baseURL: https://api.bentley.com/insights
  baseurl_source: declared
  description: ODATA resources for the iTwin Insights API.
  name: Bentley Systems ODATA API
  phrasing_intents:
  - id: GetODATA
    intent: Get an OData report
    question: How do I fetch the OData endpoint of a reporting report?
  - id: UpdateODATA
    intent: Update an OData report
    question: How do I update an existing OData report?
  - id: DeleteODATA
    intent: Delete an OData report
    question: How do I delete an OData report?
  phrasing_ops: 3
  slug: bentley-systems-odata-api
arazzos:
- description: Read an issue, update its status, record an audit-trail entry, and read back its workflow state.
  name: Bentley Advance an Issue Through Its Workflow
  slug: bentley-systems-advance-issue-workflow
- description: Acquire a briefcase, take element locks, and push a changeset to author an iModel.
  name: Bentley Start an iModel Authoring Session
  slug: bentley-systems-authoring-session-workflow
- description: Kick off an asynchronous iModel clone and poll the target iTwin until the clone is initialized.
  name: Bentley Clone an iModel and Wait for It
  slug: bentley-systems-clone-imodel-workflow
- description: Create an issue, attach supporting media, and post an initial comment.
  name: Bentley File an Issue With an Attachment and Comment
  slug: bentley-systems-file-issue-workflow
- description: Create an iTwin project container, provision an iModel inside it, and wait for initialization.
  name: Bentley Provision an iModel Inside a New iTwin
  slug: bentley-systems-provision-imodel-workflow
- description: Create a form template, submit a filled instance against it, and attach supporting media.
  name: Bentley Publish a Form Template and Submit an Instance
  slug: bentley-systems-publish-form-workflow
- description: Create a reality data record, confirm it, and obtain a write-access container URL for upload.
  name: Bentley Register Reality Data and Grant Write Access
  slug: bentley-systems-register-reality-data-workflow
- description: Resolve the most recent changeset on an iModel and pin a named version to it.
  name: Bentley Tag a Named Version From the Latest Changeset
  slug: bentley-systems-tag-named-version-workflow
artifact_total: 281
collections:
- collection_type: postman
  name: iTwin Access Control API
  slug: postman-itwin-access-control
- collection_type: postman
  name: iTwin Carbon Calculation API
  slug: postman-itwin-carbon-calculation
- collection_type: postman
  name: iTwin Cesium Curated Content API
  slug: postman-itwin-cesium-curated-content
- collection_type: postman
  name: iTwin Changed Elements API
  slug: postman-itwin-changed-elements
- collection_type: postman
  name: iTwin Clash Detection API
  slug: postman-itwin-clash-detection
- collection_type: postman
  name: Enterprise Data Federation Service (EDFS) API
  slug: postman-itwin-edfs
- collection_type: postman
  name: iTwin Export API
  slug: postman-itwin-export
- collection_type: postman
  name: iTwin Forms API
  slug: postman-itwin-forms
- collection_type: postman
  name: iTwin Geospatial Features API
  slug: postman-itwin-geospatial-features
- collection_type: postman
  name: iTwin Grouping and Mapping API
  slug: postman-itwin-grouping-mapping
- collection_type: postman
  name: iTwin iModels API
  slug: postman-itwin-imodels
- collection_type: postman
  name: iTwin Insights API
  slug: postman-itwin-insights
- collection_type: postman
  name: iTwin Issues API
  slug: postman-itwin-issues
- collection_type: postman
  name: iTwins API
  slug: postman-itwin-itwins
- collection_type: postman
  name: iTwin Library API
  slug: postman-itwin-library
- collection_type: postman
  name: iTwin Mesh Export API
  slug: postman-itwin-mesh-export
- collection_type: postman
  name: iTwin Named Groups API
  slug: postman-itwin-named-groups
- collection_type: postman
  name: iTwin P&ID to iTwin API
  slug: postman-itwin-pnid
- collection_type: postman
  name: iTwin Reality Analysis API
  slug: postman-itwin-reality-analysis
- collection_type: postman
  name: iTwin Reality Conversion API
  slug: postman-itwin-reality-conversion
- collection_type: postman
  name: iTwin Reality Management API
  slug: postman-itwin-reality-management
- collection_type: postman
  name: iTwin Reality Modeling API
  slug: postman-itwin-reality-modeling
- collection_type: postman
  name: iTwin Saved Views API
  slug: postman-itwin-saved-views
- collection_type: postman
  name: iTwin Scenes API
  slug: postman-itwin-scenes
- collection_type: postman
  name: iTwin Schedules API
  slug: postman-itwin-schedules
- collection_type: postman
  name: iTwin Sensor Data API
  slug: postman-itwin-sensor-data
- collection_type: postman
  name: iTwin Storage API
  slug: postman-itwin-storage
- collection_type: postman
  name: iTwin Synchronization API
  slug: postman-itwin-synchronization
- collection_type: postman
  name: iTwin Transformations API
  slug: postman-itwin-transformations
- collection_type: postman
  name: iTwin Users API
  slug: postman-itwin-users
- collection_type: postman
  name: iTwin Webhooks API
  slug: postman-itwin-webhooks
- collection_type: open
  name: iTwin Control Access API
  slug: open-bentley-systems-access-api
- collection_type: open
  name: iTwin Control Access Animations API
  slug: open-bentley-systems-animations-api
- collection_type: open
  name: iTwin Control Access Attachments API
  slug: open-bentley-systems-attachments-api
- collection_type: open
  name: iTwin Control Access Audit Trail API
  slug: open-bentley-systems-audit-trail-api
- collection_type: open
  name: iTwin Control Access Authorization API
  slug: open-bentley-systems-authorization-api
- collection_type: open
  name: iTwin Control Access Baselines API
  slug: open-bentley-systems-baselines-api
- collection_type: open
  name: iTwin Control Access Briefcases API
  slug: open-bentley-systems-briefcases-api
- collection_type: open
  name: iTwin Control Access Calendars API
  slug: open-bentley-systems-calendars-api
- collection_type: open
  name: iTwin Control Access Catalog API
  slug: open-bentley-systems-catalog-api
- collection_type: open
  name: iTwin Control Access Categories API
  slug: open-bentley-systems-categories-api
- collection_type: open
  name: iTwin Control Access Cesium API
  slug: open-bentley-systems-cesium-api
- collection_type: open
  name: iTwin Control Access Change Tracking API
  slug: open-bentley-systems-change-tracking-api
- collection_type: open
  name: iTwin Control Access Changesets API
  slug: open-bentley-systems-changesets-api
- collection_type: open
  name: iTwin Control Access Comments API
  slug: open-bentley-systems-comments-api
- collection_type: open
  name: iTwin Control Access Comparisons API
  slug: open-bentley-systems-comparisons-api
- collection_type: open
  name: iTwin Control Access Components API
  slug: open-bentley-systems-components-api
- collection_type: open
  name: iTwin Control Access Configurations API
  slug: open-bentley-systems-configurations-api
- collection_type: open
  name: iTwin Control Access Connections API
  slug: open-bentley-systems-connections-api
- collection_type: open
  name: iTwin Control Access Connectors API
  slug: open-bentley-systems-connectors-api
- collection_type: open
  name: iTwin Control Access Content API
  slug: open-bentley-systems-content-api
- collection_type: open
  name: iTwin Control Access Detectors API
  slug: open-bentley-systems-detectors-api
- collection_type: open
  name: iTwin Control Access Devices API
  slug: open-bentley-systems-devices-api
- collection_type: open
  name: iTwin Control Access Events API
  slug: open-bentley-systems-events-api
- collection_type: open
  name: iTwin Control Access Export API
  slug: open-bentley-systems-export-api
- collection_type: open
  name: iTwin Control Access Exports API
  slug: open-bentley-systems-exports-api
- collection_type: open
  name: iTwin Control Access Extensions API
  slug: open-bentley-systems-extensions-api
- collection_type: open
  name: iTwin Control Access Extractions API
  slug: open-bentley-systems-extractions-api
- collection_type: open
  name: iTwin Control Access Features API
  slug: open-bentley-systems-features-api
- collection_type: open
  name: iTwin Control Access Files API
  slug: open-bentley-systems-files-api
- collection_type: open
  name: iTwin Control Access Folders API
  slug: open-bentley-systems-folders-api
- collection_type: open
  name: iTwin Control Access Forms API
  slug: open-bentley-systems-forms-api
- collection_type: open
  name: iTwin Control Access Groups API
  slug: open-bentley-systems-groups-api
- collection_type: open
  name: iTwin Control Access Images API
  slug: open-bentley-systems-images-api
- collection_type: open
  name: iTwin Control Access iModels API
  slug: open-bentley-systems-imodels-api
- collection_type: open
  name: iTwin Control Access Instances API
  slug: open-bentley-systems-instances-api
- collection_type: open
  name: iTwin Control Access Invitations API
  slug: open-bentley-systems-invitations-api
- collection_type: open
  name: iTwin Control Access Issues API
  slug: open-bentley-systems-issues-api
- collection_type: open
  name: iTwin Control Access iTwins API
  slug: open-bentley-systems-itwins-api
- collection_type: open
  name: iTwin Control Access Jobs API
  slug: open-bentley-systems-jobs-api
- collection_type: open
  name: iTwin Control Access Layers API
  slug: open-bentley-systems-layers-api
- collection_type: open
  name: iTwin Control Access Locks API
  slug: open-bentley-systems-locks-api
- collection_type: open
  name: iTwin Control Access Mappings API
  slug: open-bentley-systems-mappings-api
- collection_type: open
  name: iTwin Control Access Materials API
  slug: open-bentley-systems-materials-api
- collection_type: open
  name: iTwin Control Access Me API
  slug: open-bentley-systems-me-api
- collection_type: open
  name: iTwin Control Access Members API
  slug: open-bentley-systems-members-api
- collection_type: open
  name: iTwin Control Access Mesh Export API
  slug: open-bentley-systems-mesh-export-api
- collection_type: open
  name: iTwin Control Access Models API
  slug: open-bentley-systems-models-api
- collection_type: open
  name: iTwin Control Access Named Groups API
  slug: open-bentley-systems-named-groups-api
- collection_type: open
  name: iTwin Control Access Named Versions API
  slug: open-bentley-systems-named-versions-api
- collection_type: open
  name: iTwin Control Access Observations API
  slug: open-bentley-systems-observations-api
- collection_type: open
  name: iTwin Control Access ODATA API
  slug: open-bentley-systems-odata-api
- collection_type: open
  name: iTwin Control Access Parameters API
  slug: open-bentley-systems-parameters-api
- collection_type: open
  name: iTwin Control Access Permissions API
  slug: open-bentley-systems-permissions-api
- collection_type: open
  name: iTwin Control Access Policies API
  slug: open-bentley-systems-policies-api
- collection_type: open
  name: iTwin Control Access Properties API
  slug: open-bentley-systems-properties-api
- collection_type: open
  name: iTwin Control Access Queries API
  slug: open-bentley-systems-queries-api
- collection_type: open
  name: iTwin Control Access Reality Data API
  slug: open-bentley-systems-reality-data-api
- collection_type: open
  name: iTwin Control Access Recents API
  slug: open-bentley-systems-recents-api
- collection_type: open
  name: iTwin Control Access Reports API
  slug: open-bentley-systems-reports-api
- collection_type: open
  name: iTwin Control Access Repositories API
  slug: open-bentley-systems-repositories-api
- collection_type: open
  name: iTwin Control Access Resources API
  slug: open-bentley-systems-resources-api
- collection_type: open
  name: iTwin Control Access Roles API
  slug: open-bentley-systems-roles-api
- collection_type: open
  name: iTwin Control Access Runs API
  slug: open-bentley-systems-runs-api
- collection_type: open
  name: iTwin Control Access Saved Views API
  slug: open-bentley-systems-saved-views-api
- collection_type: open
  name: iTwin Control Access Scenes API
  slug: open-bentley-systems-scenes-api
- collection_type: open
  name: iTwin Control Access Schedules API
  slug: open-bentley-systems-schedules-api
- collection_type: open
  name: iTwin Control Access Schemas API
  slug: open-bentley-systems-schemas-api
- collection_type: open
  name: iTwin Control Access Sensors API
  slug: open-bentley-systems-sensors-api
- collection_type: open
  name: iTwin Control Access Shares API
  slug: open-bentley-systems-shares-api
- collection_type: open
  name: iTwin Control Access Source Files API
  slug: open-bentley-systems-source-files-api
- collection_type: open
  name: iTwin Control Access Sources API
  slug: open-bentley-systems-sources-api
- collection_type: open
  name: iTwin Control Access Suppression Rules API
  slug: open-bentley-systems-suppression-rules-api
- collection_type: open
  name: iTwin Control Access Symbols API
  slug: open-bentley-systems-symbols-api
- collection_type: open
  name: iTwin Control Access Tags API
  slug: open-bentley-systems-tags-api
- collection_type: open
  name: iTwin Control Access Tasks API
  slug: open-bentley-systems-tasks-api
- collection_type: open
  name: iTwin Control Access Templates API
  slug: open-bentley-systems-templates-api
- collection_type: open
  name: iTwin Control Access Tests API
  slug: open-bentley-systems-tests-api
- collection_type: open
  name: iTwin Control Access Thumbnails API
  slug: open-bentley-systems-thumbnails-api
- collection_type: open
  name: iTwin Control Access Transformations API
  slug: open-bentley-systems-transformations-api
- collection_type: open
  name: iTwin Control Access Trash API
  slug: open-bentley-systems-trash-api
- collection_type: open
  name: iTwin Control Access Users API
  slug: open-bentley-systems-users-api
- collection_type: open
  name: iTwin Control Access Versions API
  slug: open-bentley-systems-versions-api
- collection_type: open
  name: iTwin Control Access Webhooks API
  slug: open-bentley-systems-webhooks-api
- collection_type: open
  name: iTwin Control Access Work Breakdown API
  slug: open-bentley-systems-work-breakdown-api
- collection_type: open
  name: iTwin Control Access Workflow API
  slug: open-bentley-systems-workflow-api
- collection_type: open
  name: iTwin Control Access Workspaces API
  slug: open-bentley-systems-workspaces-api
- collection_type: open
  name: iTwin Access Control API
  slug: open-itwin-access-control
- collection_type: open
  name: iTwin Carbon Calculation API
  slug: open-itwin-carbon-calculation
- collection_type: open
  name: iTwin Cesium Curated Content API
  slug: open-itwin-cesium-curated-content
- collection_type: open
  name: iTwin Changed Elements API
  slug: open-itwin-changed-elements
- collection_type: open
  name: iTwin Clash Detection API
  slug: open-itwin-clash-detection
- collection_type: open
  name: Enterprise Data Federation Service (EDFS) API
  slug: open-itwin-edfs
- collection_type: open
  name: iTwin Export API
  slug: open-itwin-export
- collection_type: open
  name: iTwin Forms API
  slug: open-itwin-forms
- collection_type: open
  name: iTwin Geospatial Features API
  slug: open-itwin-geospatial-features
- collection_type: open
  name: iTwin Grouping and Mapping API
  slug: open-itwin-grouping-mapping
- collection_type: open
  name: iTwin iModels API
  slug: open-itwin-imodels
- collection_type: open
  name: iTwin Insights API
  slug: open-itwin-insights
- collection_type: open
  name: iTwin Issues API
  slug: open-itwin-issues
- collection_type: open
  name: iTwins API
  slug: open-itwin-itwins
- collection_type: open
  name: iTwin Library API
  slug: open-itwin-library
- collection_type: open
  name: iTwin Mesh Export API
  slug: open-itwin-mesh-export
- collection_type: open
  name: iTwin Named Groups API
  slug: open-itwin-named-groups
- collection_type: open
  name: iTwin P&ID to iTwin API
  slug: open-itwin-pnid
- collection_type: open
  name: iTwin Reality Analysis API
  slug: open-itwin-reality-analysis
- collection_type: open
  name: iTwin Reality Conversion API
  slug: open-itwin-reality-conversion
- collection_type: open
  name: iTwin Reality Management API
  slug: open-itwin-reality-management
- collection_type: open
  name: iTwin Reality Modeling API
  slug: open-itwin-reality-modeling
- collection_type: open
  name: iTwin Saved Views API
  slug: open-itwin-saved-views
- collection_type: open
  name: iTwin Scenes API
  slug: open-itwin-scenes
- collection_type: open
  name: iTwin Schedules API
  slug: open-itwin-schedules
- collection_type: open
  name: iTwin Sensor Data API
  slug: open-itwin-sensor-data
- collection_type: open
  name: iTwin Storage API
  slug: open-itwin-storage
- collection_type: open
  name: iTwin Synchronization API
  slug: open-itwin-synchronization
- collection_type: open
  name: iTwin Transformations API
  slug: open-itwin-transformations
- collection_type: open
  name: iTwin Users API
  slug: open-itwin-users
- collection_type: open
  name: iTwin Webhooks API
  slug: open-itwin-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.bentley.com/
- group: other
  href: https://artifacts.apis.io/bentley-systems/capabilities/bentley-systems-capability-edges.yml
  title: Bentley Systems Business Capability Map
  type: CapabilityMap
  url: capabilities/bentley-systems-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bentley-systems/agentic-access/bentley-systems-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bentley-systems-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bentley-systems/security/bentley-systems-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bentley-systems-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bentley-systems/security/bentley-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bentley-systems-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bentley-systems/authentication/bentley-systems-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bentley-systems-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bentley-systems/scopes/bentley-systems-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bentley-systems-scopes.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/bentley-systems/overview
- group: design
  href: https://artifacts.apis.io/bentley-systems/arazzo/bentley-systems-advance-issue-workflow.yml
  title: Bentley Advance an Issue Through Its Workflow
  type: Arazzo
  url: arazzo/bentley-systems-advance-issue-workflow.yml
- group: design
  href: https://artifacts.apis.io/bentley-systems/arazzo/bentley-systems-authoring-session-workflow.yml
  title: Bentley Start an iModel Authoring Session
  type: Arazzo
  url: arazzo/bentley-systems-authoring-session-workflow.yml
- group: design
  href: https://artifacts.apis.io/bentley-systems/arazzo/bentley-systems-clone-imodel-workflow.yml
  title: Bentley Clone an iModel and Wait for It
  type: Arazzo
  url: arazzo/bentley-systems-clone-imodel-workflow.yml
- group: design
  href: https://artifacts.apis.io/bentley-systems/arazzo/bentley-systems-file-issue-workflow.yml
  title: Bentley File an Issue With an Attachment and Comment
  type: Arazzo
  url: arazzo/bentley-systems-file-issue-workflow.yml
- group: design
  href: https://artifacts.apis.io/bentley-systems/arazzo/bentley-systems-provision-imodel-workflow.yml
  title: Bentley Provision an iModel Inside a New iTwin
  type: Arazzo
  url: arazzo/bentley-systems-provision-imodel-workflow.yml
- group: design
  href: https://artifacts.apis.io/bentley-systems/arazzo/bentley-systems-publish-form-workflow.yml
  title: Bentley Publish a Form Template and Submit an Instance
  type: Arazzo
  url: arazzo/bentley-systems-publish-form-workflow.yml
- group: design
  href: https://artifacts.apis.io/bentley-systems/arazzo/bentley-systems-register-reality-data-workflow.yml
  title: Bentley Register Reality Data and Grant Write Access
  type: Arazzo
  url: arazzo/bentley-systems-register-reality-data-workflow.yml
- group: design
  href: https://artifacts.apis.io/bentley-systems/arazzo/bentley-systems-tag-named-version-workflow.yml
  title: Bentley Tag a Named Version From the Latest Changeset
  type: Arazzo
  url: arazzo/bentley-systems-tag-named-version-workflow.yml
- group: start
  title: iTwin Platform Developer Portal
  type: DeveloperPortal
  url: https://developer.bentley.com
- group: start
  title: iTwin Platform Developer Portal
  type: Portal
  url: https://developer.bentley.com
- group: docs
  title: iTwin Platform API Documentation
  type: Documentation
  url: https://developer.bentley.com/apis/
- group: docs
  title: iTwin Platform API Reference
  type: APIReference
  url: https://developer.bentley.com/apis/
- group: start
  title: Quickstart - Web and Service Apps
  type: GettingStarted
  url: https://developer.bentley.com/tutorials/quickstart-web-and-service-apps/
- group: start
  title: Quickstart - Web and Service Apps
  type: GettingStarted
  url: https://developer.bentley.com/tutorials/quickstart-web-and-service-apps/
- group: learn
  title: iTwin Platform Tutorials
  type: Tutorials
  url: https://developer.bentley.com/tutorials/
- group: auth
  title: iTwin Platform Authorization
  type: Authentication
  url: https://developer.bentley.com/apis/overview/authorization/
- group: start
  title: Bentley Account Registration
  type: Signup
  url: https://www.bentley.com/forms/register/
- group: commercial
  title: iTwin Platform Pricing
  type: Pricing
  url: https://developer.bentley.com/pricing/
- group: commercial
  href: https://artifacts.apis.io/bentley-systems/plans/bentley-systems-plans-pricing.yml
  title: API Commons Plans
  type: Plans
  url: plans/bentley-systems-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bentley-systems/rate-limits/bentley-systems-rate-limits.yml
  title: API Commons Rate Limits
  type: RateLimits
  url: rate-limits/bentley-systems-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bentley-systems/finops/bentley-systems-finops.yml
  title: FinOps Framework
  type: FinOps
  url: finops/bentley-systems-finops.yml
- group: operate
  title: Bentley Cloud Services Status
  type: StatusPage
  url: https://status.bentley.com
- group: operate
  title: iTwin Platform Community
  type: ChangeLog
  url: https://developer.bentley.com/community/
- group: auth
  title: Bentley Data Privacy and Compliance
  type: Compliance
  url: https://www.bentley.com/legal/data-privacy/
- group: commercial
  title: Developer Portal Legal Terms
  type: TermsOfService
  url: https://developer.bentley.com/legal/
- group: commercial
  title: Bentley Privacy Policy
  type: PrivacyPolicy
  url: https://www.bentley.com/legal/privacy-policy/
- group: build
  title: iTwin GitHub Organization
  type: GitHubOrganization
  url: https://github.com/iTwin
- group: build
  title: Bentley Systems GitHub Organization
  type: GitHubOrganization
  url: https://github.com/bentleysystems
- group: build
  title: iTwin.js Core SDK (TypeScript)
  type: SDKs
  url: https://github.com/iTwin/itwinjs-core
- group: build
  title: iTwinUI Design System
  type: SDKs
  url: https://github.com/iTwin/iTwinUI
- group: build
  title: iModels API Clients
  type: SDKs
  url: https://github.com/iTwin/imodels-clients
- group: build
  title: iTwin Mobile SDK for iOS (Swift)
  type: SDKs
  url: https://github.com/iTwin/mobile-sdk-ios
- group: build
  title: iTwin Mobile SDK for Android (Kotlin)
  type: SDKs
  url: https://github.com/iTwin/mobile-sdk-android
- group: build
  title: iTwin Viewer SDK
  type: SDKs
  url: https://github.com/iTwin/viewer
- group: build
  title: iTwin Unreal Engine Plugin
  type: SDKs
  url: https://github.com/iTwin/itwin-unreal-plugin
- group: build
  title: iTwin Presentation Library
  type: SDKs
  url: https://github.com/iTwin/presentation
- group: build
  title: iTwin AppUI Framework
  type: SDKs
  url: https://github.com/iTwin/appui
- group: build
  title: MicroStation Python SDK
  type: SDKs
  url: https://github.com/bentleysystems/MicroStationPython
- group: build
  title: OpenSTAAD Python SDK
  type: SDKs
  url: https://github.com/bentleysystems/openstaadpy
- group: build
  title: OpenSTAAD MCP Server for AI Agents
  type: SDKs
  url: https://github.com/bentleysystems/openstaad-mcp
- group: start
  title: iTwin Web Application Quickstart
  type: Sandbox
  url: https://developer.bentley.com/tutorials/web-application-quick-start/
- group: start
  title: My Apps Console (App Registration)
  type: Console
  url: https://developer.bentley.com/my-apps/
- group: company
  title: Bentley Systems on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/bentley-systems
- group: learn
  title: Bentley Systems YouTube Channel
  type: YouTube
  url: https://www.youtube.com/user/BentleySystems
- group: other
  title: Bentley Systems on X
  type: X
  url: https://twitter.com/BentleySystems
- group: company
  title: Bentley Blog
  type: Blog
  url: https://blog.bentley.com
- group: operate
  title: Bentley Support Portal
  type: Support
  url: https://www.bentley.com/support/
- group: operate
  title: iTwin Platform Community
  type: Community
  url: https://developer.bentley.com/community/
- group: design
  href: https://artifacts.apis.io/bentley-systems/vocabulary/bentley-systems-vocabulary.yml
  title: Bentley iTwin Vocabulary
  type: VocabularyOfTerms
  url: vocabulary/bentley-systems-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bentley-systems/json-ld/bentley-systems-context.jsonld
  title: Bentley iTwin JSON-LD Context
  type: JSONLD
  url: json-ld/bentley-systems-context.jsonld
- group: agent
  title: ''
  type: LlmsText
  url: https://bentley.com/llms.txt
- group: other
  href: https://artifacts.apis.io/bentley-systems/privacy/bentley-systems-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bentley-systems-privacy-policy.yml
created: '2026-05-23'
description: 'Bentley Systems (NASDAQ: BSY) is an infrastructure engineering software company providing comprehensive applications and cloud services for the design, construction, and operations of infrastructure across roads, bridges, rail, water, energy, and the built environment. Bentley exposes its developer platform through iTwin — a digital twin platform with 30+ REST APIs covering iModel data management, reality capture, project scheduling, reporting, visualization, clash detection, and webhooks. The company reports $1.3 billion in annual revenue, ~5,500 colleagues across 42 countries, and serves 42,000 accounts in 189 countries.'
examples:
- key_count: 5
  name: Bentley Carbon Calculation Example
  slug: bentley-carbon-calculation-example
- key_count: 11
  name: Bentley Changeset Example
  slug: bentley-changeset-example
- key_count: 6
  name: Bentley Clash Test Example
  slug: bentley-clash-test-example
- key_count: 4
  name: Bentley Imodel Create Example
  slug: bentley-imodel-create-example
- key_count: 8
  name: Bentley Imodel Example
  slug: bentley-imodel-example
- key_count: 10
  name: Bentley Issue Example
  slug: bentley-issue-example
- key_count: 10
  name: Bentley Itwin Example
  slug: bentley-itwin-example
- key_count: 8
  name: Bentley Named Version Example
  slug: bentley-named-version-example
- key_count: 7
  name: Bentley Reality Data Example
  slug: bentley-reality-data-example
- key_count: 5
  name: Bentley Saved View Example
  slug: bentley-saved-view-example
- key_count: 9
  name: Bentley Schedule Task Example
  slug: bentley-schedule-task-example
- key_count: 7
  name: Bentley Synchronization Run Example
  slug: bentley-synchronization-run-example
- key_count: 6
  name: Bentley Webhook Subscription Example
  slug: bentley-webhook-subscription-example
finops:
- has_sources: true
  method: derived
  name: Bentley Systems Finops
  primary_unit: subscription
  service_category: ''
  slug: bentley-systems-finops
  template: false
image: https://developer.bentley.com/images/logos/bentley.svg
json_schemas:
- name: Changeset
  property_count: 12
  slug: bentley-changeset
- name: iModel
  property_count: 11
  slug: bentley-imodel
- name: Issue
  property_count: 12
  slug: bentley-issue
- name: iTwin
  property_count: 16
  slug: bentley-itwin
- name: NamedVersion
  property_count: 8
  slug: bentley-named-version
- name: RealityData
  property_count: 11
  slug: bentley-reality-data
- name: ScheduleTask
  property_count: 11
  slug: bentley-schedule-task
- name: WebhookSubscription
  property_count: 7
  slug: bentley-webhook-subscription
json_structures:
- name: Bentley Changeset Structure
  property_count: 0
  slug: bentley-changeset-structure
- name: Bentley Imodel Structure
  property_count: 0
  slug: bentley-imodel-structure
- name: Bentley Itwin Structure
  property_count: 0
  slug: bentley-itwin-structure
- name: Bentley Named Version Structure
  property_count: 0
  slug: bentley-named-version-structure
- name: Bentley Reality Data Structure
  property_count: 0
  slug: bentley-reality-data-structure
jsonld:
- class_count: 0
  name: Bentley Systems Context
  property_count: 7
  slug: bentley-systems-context
layout: provider
modified: '2026-05-23'
name: Bentley Systems
nav: Providers
network: true
overview: 'Bentley Systems publishes 31 API contracts, indexed on the [APIs.io](https://apis.io/) network as 87 APIs, including Access API, Animations API, Attachments API, and 84 more. Tagged areas include Infrastructure Engineering, Digital Twin, BIM, CAD, and Reality Capture.


  The Bentley Systems catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Bentley Systems'' developer surface includes authentication, developer portal, documentation, API reference, getting-started guide, signup flow, pricing, and 53 more developer resources.'
plans:
- name: Bentley Systems Plans Pricing
  plan_count: 4
  slug: bentley-systems-plans-pricing
- name: Bentley Systems Price Estimates
  plan_count: 0
  slug: bentley-systems-price-estimates
random_paper: 32
rate_limits:
- limit_count: 5
  name: Bentley Systems Rate Limits
  slug: bentley-systems-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Bentley Systems — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: bentley-systems-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Bentley Systems API Rules
  rule_count: 12
  severity_counts:
    error: 4
    hint: 0
    info: 2
    warn: 6
  slug: bentley-systems-rules
scopes:
- name: Bentley Systems Scopes
  scope_count: 1
  slug: bentley-systems-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 65.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.55
      facet: regulatory
      mean: 15.1
      score: 38.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.69
  coverage:
    artifact_dirs: 31
    catalog_earned: 76.5
    catalog_earned_first_party: 24.0
    catalog_gap: 38.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 67.0
    contract_governance: 13.6
    contract_quality: 58.5
    developer_ergonomics: 80.2
    discoverability: 78.6
    operational_transparency: 71.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 65.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 86
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bentley-systems/bentley-systems-2026-06-20T173147.png
security:
- kind: authentication
  name: Bentley Systems Authentication
  slug: bentley-systems-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Bentley Systems Domain Security
  slug: bentley-systems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bentley Systems Vulnerability Disclosure
  slug: bentley-systems-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bentley-systems
tags:
- Infrastructure Engineering
- Digital Twin
- BIM
- CAD
- Reality Capture
- Construction
- Asset Management
- Geospatial
- I Twin
- I Model
website: https://www.bentley.com/
---
