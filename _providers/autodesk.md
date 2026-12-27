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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 46.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 64
  human_in_the_loop: 1
  name: Autodesk Agentic Access
  operation_count: 155
  slug: autodesk-agentic-access
  summary_line: 155 operations · 64 acting · 1 human-in-the-loop
api_count: 21
apis:
- description: Provides a single, unified place to view and manage photos and videos in Autodesk Build. This is useful for documenting progress photos on construction projects.
  name: Autodesk Build Photos API
  slug: autodesk-build-photos
- description: The Viewer SDK is a JavaScript library for building interactive web applications that display 2D and 3D design models. It supports various file formats, offers customizable toolbars, and provides a fl
  name: Autodesk Viewer SDK
  slug: viewer-sdk
- description: The AEC Data Model API provides direct cloud access to granular design data via GraphQL, enabling navigation through data structures from hubs and projects to individual elements and parameters withou
  name: Autodesk AEC Data Model API
  slug: aec-data-model-api
- description: 'The Data Exchange API enables seamless sharing of complete or selective 3D model data across BIM, CAD, and other business applications through Autodesk Docs. It supports both GraphQL API and .NET SDK '
  name: Autodesk Data Exchange API
  slug: data-exchange-api
- description: The ACC RFIs API enables creation and lifecycle tracking of Requests for Information with automated routing, support for assigning members, transitioning between states, and adding comments within Aut
  name: Autodesk ACC RFIs API
  slug: acc-rfis-api
- description: The ACC Cost Management API provides access to cost management data including budgets, contracts, and change orders, enabling integration with ERP systems within Autodesk Construction Cloud.
  name: Autodesk ACC Cost Management API
  slug: acc-cost-management-api
- description: The ACC Data Connector API retrieves data from ACC services such as Admin, Issues, Locations, Submittals, Cost, and RFIs for local data analysis, reporting, and business intelligence purposes.
  name: Autodesk ACC Data Connector API
  slug: acc-data-connector-api
- description: The ACC Model Coordination API manages model sets and clash detection test results throughout the coordination process within Autodesk Construction Cloud projects.
  name: Autodesk ACC Model Coordination API
  slug: acc-model-coordination-api
- description: The ACC Assets API enables creating, searching, and managing construction assets with custom categories and attributes within Autodesk Construction Cloud.
  name: Autodesk ACC Assets API
  slug: acc-assets-api
- description: The ACC Locations API enables configuration of project location hierarchies for organizing assets, filtering issues, and structuring building areas within Autodesk Construction Cloud.
  name: Autodesk ACC Locations API
  slug: acc-locations-api
- description: The ACC Photos API enables retrieval of project photos and videos, with querying and filtering capabilities for visual data, progress report export, and integration with external systems.
  name: Autodesk ACC Photos API
  slug: acc-photos-api
- description: The ACC Submittals API manages submittal packages and tracks their approval status throughout the project lifecycle within Autodesk Construction Cloud.
  name: Autodesk ACC Submittals API
  slug: acc-submittals-api
- description: The ACC Sheets API handles construction sheet set management, versioning, and distribution across project teams within Autodesk Construction Cloud.
  name: Autodesk ACC Sheets API
  slug: acc-sheets-api
- description: The ACC Reviews API manages approval workflows and file reviews, enabling tracking of review status, automation of approval processes, and integration with document control systems.
  name: Autodesk ACC Reviews API
  slug: acc-reviews-api
- description: The ACC Relationships API creates connections between entities across ACC domains, enabling linking of issues to files, RFIs to assets, and other cross-domain relationships.
  name: Autodesk ACC Relationships API
  slug: acc-relationships-api
- description: The ACC Model Properties API queries and compares model data across versions for element tracking and analysis within Autodesk Construction Cloud.
  name: Autodesk ACC Model Properties API
  slug: acc-model-properties-api
- description: The ACC Transmittals API provides access to transmittal data, recipients, documents, and folders, enabling retrieval of transmittal lists and querying by ID within Autodesk Construction Cloud.
  name: Autodesk ACC Transmittals API
  slug: acc-transmittals-api
- description: The ACC AutoSpecs API retrieves Smart Register data from specification PDFs and submittal requirements within Autodesk Construction Cloud.
  name: Autodesk ACC AutoSpecs API
  slug: acc-autospecs-api
- description: The ACC Takeoff API provides access to takeoff items, types, and classification systems, enabling extraction of quantity data, management of packages, and integration of takeoff data with estimating t
  name: Autodesk ACC Takeoff API
  slug: acc-takeoff-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Activities API from Autodesk — 5 operation(s) for activities.
  name: Autodesk Activities API
  phrasing_intents:
  - id: getActivities
    intent: List my Design Automation activities
    question: Which Design Automation activities have I created?
  - id: createActivity
    intent: Create a Design Automation activity
    question: How do I define a script and parameters that runs on an engine?
  - id: getActivity
    intent: Get a Design Automation activity
    question: What engine and parameters does a given activity use?
  - id: deleteActivity
    intent: Delete a Design Automation activity
    question: Does deleting an activity also remove its versions and aliases?
  - id: getActivityVersions
    intent: List versions of an activity
    question: What versions exist for a given activity?
  - id: createActivityVersion
    intent: Create a version of an activity
    question: How do I add a new version of an existing activity?
  - id: getActivityAliases
    intent: List aliases of an activity
    question: Which aliases point to my activity?
  - id: createActivityAlias
    intent: Create an alias for an activity version
    question: How do I point an alias at a specific activity version?
  phrasing_ops: 11
  slug: autodesk-activities-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Admin API from Autodesk — 2 operation(s) for admin.
  name: Autodesk Admin API
  phrasing_intents:
  - id: getBim360ProjectUsers
    intent: List users on a BIM 360 project
    question: Who are the users assigned to my BIM 360 project?
  - id: addBim360ProjectUser
    intent: Add a user to a BIM 360 project
    question: How do I invite a new user to a BIM 360 project?
  - id: importBim360ProjectUsers
    intent: Bulk import users into a BIM 360 project
    question: Can I add many users to a BIM 360 project at once?
  phrasing_ops: 3
  slug: autodesk-admin-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Authorization API from Autodesk — 2 operation(s) for authorization.
  name: Autodesk Authorization API
  phrasing_intents:
  - id: authorize
    intent: Start the three-legged OAuth flow
    question: How do I send a user to the Autodesk login page to grant my app access?
  - id: logout
    intent: End the user's Autodesk session
    question: How do I sign a user out of Autodesk?
  phrasing_ops: 2
  slug: autodesk-authorization-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Calculations API from Autodesk — 1 operation(s) for calculations.
  name: Autodesk Calculations API
  phrasing_intents:
  - id: calculateEmissions
    intent: Calculate carbon emissions for a dataset record
    question: How do I calculate carbon emissions for a quantity of material?
  phrasing_ops: 1
  slug: autodesk-calculations-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Collections API from Autodesk — 2 operation(s) for collections.
  name: Autodesk Collections API
  phrasing_intents:
  - id: getCollections
    intent: List parameter collections
    question: Which parameter collections exist in my account?
  - id: createCollection
    intent: Create a parameter collection
    question: How do I group related parameters into a collection?
  - id: getCollection
    intent: Get a parameter collection
    question: What parameters are in a particular collection?
  - id: updateCollection
    intent: Update a parameter collection
    question: Can I rename a parameter collection?
  - id: deleteCollection
    intent: Delete a parameter collection
    question: How do I remove a parameter collection?
  phrasing_ops: 5
  slug: autodesk-collections-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Datasets API from Autodesk — 2 operation(s) for datasets.
  name: Autodesk Datasets API
  phrasing_intents:
  - id: getDatasets
    intent: List sustainability datasets
    question: Which sustainability datasets are available for carbon calculations?
  - id: getDataset
    intent: Get a sustainability dataset
    question: What does a specific sustainability dataset contain?
  phrasing_ops: 2
  slug: autodesk-datasets-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Elements API from Autodesk — 3 operation(s) for elements.
  name: Autodesk Elements API
  phrasing_intents:
  - id: scanElements
    intent: Scan elements in a model
    question: How do I pull elements out of a Tandem model by category or family?
  - id: getElementProperties
    intent: Get properties of elements
    question: How do I read the properties of specific elements in a model?
  - id: mutateElements
    intent: Create, update or delete element properties
    question: How do I set custom property values on elements in a model?
  phrasing_ops: 3
  slug: autodesk-elements-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Engines API from Autodesk — 2 operation(s) for engines.
  name: Autodesk Engines API
  phrasing_intents:
  - id: getEngines
    intent: List engines available for design automation
    question: Which Autodesk products can run my design scripts in the cloud?
  - id: getEngine
    intent: Get details of one design automation engine
    question: What does a specific engine support, like AutoCAD or Inventor?
  phrasing_ops: 2
  slug: autodesk-engines-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Files API from Autodesk — 1 operation(s) for files.
  name: Autodesk Files API
  phrasing_intents:
  - id: uploadFiles
    intent: Upload photos to a photoscene
    question: How do I upload photos so they can be turned into a 3D scene?
  phrasing_ops: 1
  slug: autodesk-files-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Forge Apps API from Autodesk — 1 operation(s) for forge apps.
  name: Autodesk Forge Apps API
  phrasing_intents:
  - id: getNickname
    intent: Get my Forge app's nickname
    question: What nickname is my Forge app registered under?
  - id: deleteNickname
    intent: Remove my Forge app's nickname
    question: How do I delete the nickname of my Forge app?
  - id: createNickname
    intent: Set or update my Forge app's nickname
    question: How do I give my Forge app a nickname?
  phrasing_ops: 3
  slug: autodesk-forge-apps-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Graphs API from Autodesk — 2 operation(s) for graphs.
  name: Autodesk Graphs API
  phrasing_intents:
  - id: getGraphs
    intent: List Bifrost graphs uploaded for evaluation
    question: Which Bifrost graphs have I uploaded for cloud evaluation?
  - id: uploadGraph
    intent: Upload a Bifrost graph for cloud evaluation
    question: How do I upload a .bif graph file so it can be evaluated in the cloud?
  - id: getGraph
    intent: Get details of one uploaded graph
    question: What are the details of a specific Bifrost graph I uploaded?
  - id: deleteGraph
    intent: Delete an uploaded Bifrost graph
    question: How do I delete a Bifrost graph I no longer need?
  phrasing_ops: 4
  slug: autodesk-graphs-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Hooks API from Autodesk — 3 operation(s) for hooks.
  name: Autodesk Hooks API
  phrasing_intents:
  - id: getHooks
    intent: List webhooks for an event
    question: Which webhook subscriptions exist for a particular event type?
  - id: createHook
    intent: Subscribe a URL to an event
    question: How do I get notified when a file is modified in a bucket?
  - id: getHook
    intent: Get a webhook subscription
    question: What URL and filter does a specific webhook use?
  - id: updateHook
    intent: Update a webhook subscription
    question: How do I rotate the notification URL of an existing webhook?
  - id: deleteHook
    intent: Delete a webhook subscription
    question: How do I stop receiving notifications for an event?
  - id: getAllHooks
    intent: List all webhook subscriptions
    question: Which webhooks has my application subscribed to across all systems?
  phrasing_ops: 6
  slug: autodesk-hooks-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Industry Roles API from Autodesk — 1 operation(s) for industry roles.
  name: Autodesk Industry Roles API
  phrasing_intents:
  - id: getIndustryRoles
    intent: List industry roles on a project
    question: Which industry roles can be assigned to users on a project?
  phrasing_ops: 1
  slug: autodesk-industry-roles-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Keys API from Autodesk — 1 operation(s) for keys.
  name: Autodesk Keys API
  phrasing_intents:
  - id: getKeys
    intent: Get the JWKS for JWT verification
    question: Where do I get the public keys to verify JWTs issued by Autodesk?
  phrasing_ops: 1
  slug: autodesk-keys-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Models API from Autodesk — 1 operation(s) for models.
  name: Autodesk Models API
  phrasing_intents:
  - id: getModels
    intent: List BIM models of a digital twin
    question: Which BIM models are attached to my facility's digital twin?
  phrasing_ops: 1
  slug: autodesk-models-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Object Storage Service API from Autodesk — 6 operation(s) for object storage service.
  name: Autodesk Object Storage Service API
  phrasing_intents:
  - id: getBuckets
    intent: List object storage buckets
    question: Which OSS buckets does my application own?
  - id: createBucket
    intent: Create an object storage bucket
    question: How do I create a new OSS bucket for my project?
  - id: getBucketDetails
    intent: Get an object storage bucket's details
    question: What are the details of a specific OSS bucket?
  - id: deleteBucket
    intent: Delete an empty object storage bucket
    question: How do I delete an OSS bucket I no longer need?
  - id: getObjects
    intent: List objects in an object storage bucket
    question: What files are stored in my OSS bucket?
  - id: getObject
    intent: Download an object from an object storage bucket
    question: How do I download a file from my OSS bucket?
  - id: uploadObject
    intent: Upload an object to an object storage bucket
    question: How do I upload a file into an OSS bucket?
  - id: deleteObject
    intent: Delete an object from an object storage bucket
    question: How do I delete a file from my OSS bucket?
  phrasing_ops: 10
  slug: autodesk-object-storage-service-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Parameters API from Autodesk — 2 operation(s) for parameters.
  name: Autodesk Parameters API
  phrasing_intents:
  - id: getParameters
    intent: List parameters in a collection
    question: What parameters are defined in my parameter collection?
  - id: createParameter
    intent: Create a parameter in a collection
    question: How do I add a new parameter to a parameter collection?
  - id: getParameter
    intent: Get a parameter definition
    question: What is the definition of one parameter in a collection?
  - id: updateParameter
    intent: Update a parameter definition
    question: How do I rename or re-group an existing parameter?
  - id: deleteParameter
    intent: Delete a parameter from a collection
    question: How do I remove a parameter from a collection?
  phrasing_ops: 5
  slug: autodesk-parameters-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Photoscenes API from Autodesk — 3 operation(s) for photoscenes.
  name: Autodesk Photoscenes API
  phrasing_intents:
  - id: createPhotoscene
    intent: Create a photoscene for 3D reconstruction
    question: How do I start a 3D reconstruction from my photos?
  - id: getPhotoscene
    intent: Get a photoscene's status and properties
    question: Has my photoscene finished processing?
  - id: deletePhotoscene
    intent: Delete a photoscene and its data
    question: Can I delete a photoscene and all its uploaded images?
  - id: getPhotosceneProgress
    intent: Check a photoscene's processing progress
    question: How far along is my photoscene's processing?
  phrasing_ops: 4
  slug: autodesk-photoscenes-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Processing API from Autodesk — 1 operation(s) for processing.
  name: Autodesk Processing API
  phrasing_intents:
  - id: processPhotoscene
    intent: Start photogrammetry processing for a photoscene
    question: How do I turn a set of photos into a 3D model?
  phrasing_ops: 1
  slug: autodesk-processing-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Records API from Autodesk — 2 operation(s) for records.
  name: Autodesk Records API
  phrasing_intents:
  - id: getRecords
    intent: List environmental impact records from a dataset
    question: What carbon intensity values does a sustainability dataset hold for a given region?
  - id: getRecord
    intent: Get one environmental impact record
    question: What emission factor does a specific sustainability record hold?
  phrasing_ops: 2
  slug: autodesk-records-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Results API from Autodesk — 1 operation(s) for results.
  name: Autodesk Results API
  slug: autodesk-results-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The RFIs API from Autodesk — 1 operation(s) for rfis.
  name: Autodesk RFIs API
  phrasing_intents:
  - id: getRfis
    intent: List RFIs in a BIM 360 container
    question: What RFIs are open in a BIM 360 project container?
  phrasing_ops: 1
  slug: autodesk-rfis-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Schema API from Autodesk — 1 operation(s) for schema.
  name: Autodesk Schema API
  phrasing_intents:
  - id: getSchema
    intent: Get a digital twin's schema
    question: What built-in and custom properties does a digital twin have?
  phrasing_ops: 1
  slug: autodesk-schema-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Service Limits API from Autodesk — 1 operation(s) for service limits.
  name: Autodesk Service Limits API
  phrasing_intents:
  - id: getServiceLimits
    intent: Get my Design Automation service limits
    question: What are my Design Automation service limits?
  phrasing_ops: 1
  slug: autodesk-service-limits-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Streams API from Autodesk — 2 operation(s) for streams.
  name: Autodesk Streams API
  phrasing_intents:
  - id: getStreams
    intent: List time-series streams of a digital twin
    question: Which IoT data streams feed time-series sensor data into a digital twin?
  - id: getTimeseriesData
    intent: Read time-series data from a stream
    question: How do I pull sensor readings from a digital twin stream over a time range?
  - id: pushTimeseriesData
    intent: Push new time-series data to a stream
    question: How do I send new sensor readings into a digital twin stream?
  phrasing_ops: 3
  slug: autodesk-streams-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Systems API from Autodesk — 2 operation(s) for systems.
  name: Autodesk Systems API
  phrasing_intents:
  - id: getSystems
    intent: List webhook event systems
    question: Which event systems support webhook subscriptions?
  - id: getSystemEvents
    intent: List events available for a system
    question: What events can I subscribe to for a given system?
  phrasing_ops: 2
  slug: autodesk-systems-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Twins API from Autodesk — 2 operation(s) for twins.
  name: Autodesk Twins API
  phrasing_intents:
  - id: getTwins
    intent: List digital twin facilities
    question: Which digital twin facilities can I access?
  - id: getTwin
    intent: Get a digital twin facility
    question: How do I see the details of one facility twin?
  phrasing_ops: 2
  slug: autodesk-twins-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Account Management API from Autodesk — 2 operation(s) for account management.
  name: Autodesk Account Management API
  phrasing_intents:
  - id: create-service-account
    intent: Create a service account
    question: How do I create a service account for my server-to-server app?
  - id: get-all-service-accounts
    intent: List service accounts
    question: Which service accounts does my application own?
  - id: get-service-account
    intent: Get a service account
    question: What are the details of a service account?
  - id: enable-disable-service-account
    intent: Enable or disable a service account
    question: How do I disable a service account so its keys stop working?
  - id: delete-service-account
    intent: Delete a service account
    question: What happens to a service account's keys when I delete it?
  phrasing_ops: 5
  slug: autodesk-account-management-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: Operations for downloading a set of objects directly from S3 using signed URLs.
  name: Autodesk Batch Download Workflow API
  phrasing_intents:
  - id: batchSignedS3Download
    intent: Generate signed URLs to download objects in bulk
    question: How do I get temporary signed URLs to download many objects from an OSS bucket at once?
  phrasing_ops: 1
  slug: autodesk-batch-download-workflow-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: Operations for uploading a set of objects directly to S3 using signed URLs.
  name: Autodesk Batch Upload Workflow API
  phrasing_intents:
  - id: batchSignedS3Upload
    intent: Generate signed URLs for a batch upload
    question: How do I get signed URLs to upload many objects to OSS in one batch?
  - id: batchCompleteUpload
    intent: Complete a batch upload of chunks
    question: How do I reassemble chunks into objects after a batch upload?
  phrasing_ops: 2
  slug: autodesk-batch-upload-workflow-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: Bucket related operations
  name: Autodesk Buckets API
  phrasing_intents:
  - id: getBuckets
    intent: List buckets in object storage
    question: Which buckets does my application own in OSS?
  - id: createBucket
    intent: Create an OSS bucket
    question: How do I create a bucket to store files in object storage?
  - id: deleteBucket
    intent: Delete an OSS bucket
    question: How do I permanently delete a bucket?
  - id: getBucketDetails
    intent: Get details of an OSS bucket
    question: What are the details of a particular bucket?
  - id: transferBucketOwnership
    intent: Transfer bucket ownership
    question: How do I hand over ownership of a bucket to another app?
  - id: protectBucket
    intent: Protect a bucket from deletion
    question: How do I prevent a bucket from being deleted by mistake?
  phrasing_ops: 6
  slug: autodesk-buckets-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Business Units API from Autodesk — 1 operation(s) for business units.
  name: Autodesk Business Units API
  phrasing_intents:
  - id: getBusinessUnits
    intent: Get a BIM 360 account's business unit structure
    question: What business units exist in my BIM 360 account?
  - id: createBusinessUnits
    intent: Create business units for a BIM 360 account
    question: How do I map business units into a BIM 360 account?
  phrasing_ops: 2
  slug: autodesk-business-units-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Commands API from Autodesk — 1 operation(s) for commands.
  name: Autodesk Commands API
  phrasing_intents:
  - id: executeCommand
    intent: Run a command on project resources
    question: How do I check whether a user can delete a batch of versions, items and folders?
  phrasing_ops: 1
  slug: autodesk-commands-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: Operations for downloading an object directly from S3 using signed URLs.
  name: Autodesk Download Workflow API
  phrasing_intents:
  - id: signedS3Download
    intent: Get a signed URL to download an OSS object
    question: How do I download a file from an OSS bucket without going through the OSS servers?
  phrasing_ops: 1
  slug: autodesk-download-workflow-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Exchange Token API from Autodesk — 1 operation(s) for exchange token.
  name: Autodesk Exchange Token API
  phrasing_intents:
  - id: exchange-jwt-assertion
    intent: Exchange a JWT assertion for a token
    question: How do I get an access token from a JWT assertion?
  phrasing_ops: 1
  slug: autodesk-exchange-token-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: Create, retrieve, and update forms and their field values.
  name: Autodesk Forms API
  phrasing_intents:
  - id: getFormsV2
    intent: List forms in a project
    question: Which forms have been submitted on a project?
  - id: createForm
    intent: Create a form from a template
    question: How do I create a new form from a template?
  - id: patchForm
    intent: Update a form's details
    question: How do I change the status of a form?
  - id: batchUpdateFormValuesV2
    intent: Set many form values at once
    question: How do I fill in several form fields in one request?
  - id: batchDeleteFormValues
    intent: Delete tabular values from a form
    question: How do I clear the entries in a form table?
  - id: getFormValues
    intent: Get non-tabular form values
    question: What answers were filled in on a form?
  - id: getFormPdfValues
    intent: Get values extracted from a PDF form
    question: How do I read the answers typed into a PDF form?
  - id: getTableValues
    intent: Get rows from a form table
    question: How do I read the entries in a work log or materials table?
  phrasing_ops: 8
  slug: autodesk-forms-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Issue Attachments API from Autodesk — 3 operation(s) for issue attachments.
  name: Autodesk Issue Attachments API
  phrasing_intents:
  - id: add-attachments
    intent: Attach files to a construction issue
    question: How do I attach photos or PDFs to a construction issue?
  - id: delete-attachment
    intent: Remove an attachment from an issue
    question: Can I remove a photo from a construction issue?
  - id: get-attachments
    intent: List attachments on a construction issue
    question: Which files are attached to a construction issue?
  phrasing_ops: 3
  slug: autodesk-issue-attachments-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Issue Attribute Definitions API from Autodesk — 1 operation(s) for issue attribute definitions.
  name: Autodesk Issue Attribute Definitions API
  phrasing_intents:
  - id: getAttributeDefinitions
    intent: List issue custom attributes
    question: What custom fields are defined on a project's issues?
  phrasing_ops: 1
  slug: autodesk-issue-attribute-definitions-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Issue Attribute Mappings API from Autodesk — 1 operation(s) for issue attribute mappings.
  name: Autodesk Issue Attribute Mappings API
  phrasing_intents:
  - id: getAttributeMappings
    intent: List issue custom attribute mappings
    question: Which custom fields are mapped to issue categories and types?
  phrasing_ops: 1
  slug: autodesk-issue-attribute-mappings-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Issue Comments API from Autodesk — 1 operation(s) for issue comments.
  name: Autodesk Issue Comments API
  phrasing_intents:
  - id: getComments
    intent: List comments on a construction issue
    question: What has been said on a construction issue so far?
  - id: CreateComments
    intent: Comment on a construction issue
    question: How do I add a comment to a construction issue?
  phrasing_ops: 2
  slug: autodesk-issue-comments-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Issue Root Cause Categories API from Autodesk — 1 operation(s) for issue root cause categories.
  name: Autodesk Issue Root Cause Categories API
  phrasing_intents:
  - id: getRootCauseCategories
    intent: List issue root cause categories
    question: What root cause categories can I assign to issues on a project?
  phrasing_ops: 1
  slug: autodesk-issue-root-cause-categories-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Issue Types API from Autodesk — 1 operation(s) for issue types.
  name: Autodesk Issue Types API
  phrasing_intents:
  - id: getIssuesTypes
    intent: List issue categories and types
    question: What issue categories and types exist on a construction project?
  phrasing_ops: 1
  slug: autodesk-issue-types-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Issues Profile API from Autodesk — 1 operation(s) for issues profile.
  name: Autodesk Issues Profile API
  phrasing_intents:
  - id: getUserProfile
    intent: Get my permissions on an issues project
    question: What permissions do I have on an ACC issues project?
  phrasing_ops: 1
  slug: autodesk-issues-profile-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Key Management API from Autodesk — 2 operation(s) for key management.
  name: Autodesk Key Management API
  phrasing_intents:
  - id: create-service-account-key
    intent: Create a service account key
    question: How do I generate a new private key for a service account?
  - id: get-all-service-account-keys
    intent: List a service account's keys
    question: Which keys are associated with a service account?
  - id: enable-disable-service-account-key
    intent: Enable or disable a service account key
    question: How do I temporarily disable a service account key?
  - id: delete-service-account-key
    intent: Delete a service account key
    question: How do I revoke a service account key?
  phrasing_ops: 4
  slug: autodesk-key-management-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: Object related operations
  name: Autodesk Objects API
  phrasing_intents:
  - id: deleteObject
    intent: Delete an object from an OSS bucket
    question: How do I permanently remove a file from an OSS bucket?
  - id: getObjects
    intent: List objects in an OSS bucket
    question: Which files are stored in an OSS bucket?
  - id: getObjectDetails
    intent: Get details of an OSS object
    question: How do I get the size and last-modified date of an OSS object?
  - id: copyTo
    intent: Copy an object within an OSS bucket
    question: How do I duplicate a file inside the same bucket?
  phrasing_ops: 4
  slug: autodesk-objects-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: Operations for generating and using OSS signed URLs to share objects across applications.
  name: Autodesk Public Links API
  phrasing_intents:
  - id: createSignedResource
    intent: Generate a signed URL for an OSS object
    question: How do I generate a download or upload URL for an OSS object that expires after a set time?
  - id: getSignedResource
    intent: Download an object using a signed URL
    question: How do I download an object from OSS when I already have a signed URL?
  - id: uploadSignedResource
    intent: Replace an existing object with a signed URL
    question: How do I overwrite an object on OSS using a signed URL?
  - id: deleteSignedResource
    intent: Delete an object using a signed URL
    question: How do I delete an object from OSS using a signed URL?
  - id: uploadSignedResourcesChunk
    intent: Upload an object in chunks with a signed URL
    question: How do I upload a large file to OSS in chunks using a signed URL?
  phrasing_ops: 5
  slug: autodesk-public-links-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: Retrieve form templates and their layouts and sections.
  name: Autodesk Templates API
  phrasing_intents:
  - id: getFormTemplates
    intent: List form templates in a project
    question: What form templates exist for a project?
  - id: getLayout
    intent: Get a form template's layout
    question: How do I see the structure of a form template?
  - id: getLayoutSection
    intent: Get one section of a form layout
    question: How do I read the fields inside a single section of a form?
  phrasing_ops: 3
  slug: autodesk-templates-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: Operations for uploading an object directly to S3 using signed URLs.
  name: Autodesk Upload Workflow API
  phrasing_intents:
  - id: signedS3Upload
    intent: Generate a signed URL to upload to S3
    question: How do I upload a large file directly to S3 without going through OSS servers?
  - id: completeSignedS3Upload
    intent: Complete an upload to a signed S3 URL
    question: How do I finish an upload made with a signed S3 URL?
  phrasing_ops: 2
  slug: autodesk-upload-workflow-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The User Projects API from Autodesk — 1 operation(s) for user projects.
  name: Autodesk User Projects API
  phrasing_intents:
  - id: getUserProjects
    intent: List projects a user participates in
    question: Which projects is a given user a member of in Construction Cloud?
  phrasing_ops: 1
  slug: autodesk-user-projects-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: Retrieve weather data associated with a form.
  name: Autodesk Weather API
  phrasing_intents:
  - id: getWeather
    intent: Get weather data from a form
    question: What temperature and wind were recorded on a weather form?
  phrasing_ops: 1
  slug: autodesk-weather-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Webhooks API from Autodesk — 5 operation(s) for webhooks.
  name: Autodesk Webhooks API
  phrasing_intents:
  - id: getHookDetails
    intent: Get a webhook's details
    question: What URL and filter does a specific webhook subscribe to?
  - id: patchSystemEventHook
    intent: Update a webhook subscription
    question: How do I change the filter on a webhook I already created?
  - id: deleteSystemEventHook
    intent: Delete a webhook for an event
    question: How do I stop receiving notifications for one event type?
  - id: getSystemEventHooks
    intent: List webhooks for one event type
    question: Which webhooks are subscribed to a particular event?
  - id: createSystemEventHook
    intent: Subscribe to one event type
    question: How do I get notified when a specific event happens?
  - id: getSystemHooks
    intent: List all webhooks for a system
    question: What webhooks exist for a given system?
  - id: createSystemHook
    intent: Subscribe to all events in a system
    question: Can I get notified about every event in a system?
  - id: getHooks
    intent: List all webhooks
    question: Which webhooks exist across all systems?
  phrasing_ops: 9
  slug: autodesk-webhooks-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Account Users API from Autodesk, for account users.
  name: Autodesk Account Users API
  phrasing_intents:
  - id: getAccountUsers
    intent: List users in an account directory
    question: Who are the users in my account directory?
  - id: getUsers
    intent: List users in a BIM 360 account
    question: Who are the users in my BIM 360 account?
  - id: createUser
    intent: Add a user to a BIM 360 account
    question: How do I add a new user to a BIM 360 account?
  - id: importUsers
    intent: Bulk import users into a BIM 360 account
    question: Can I import many users into a BIM 360 account at once?
  - id: getUser
    intent: Get a BIM 360 user's details
    question: What are the details of one user in my BIM 360 account?
  - id: patchUserDetails
    intent: Update a BIM 360 user's status or company
    question: How do I deactivate a user in my BIM 360 account?
  - id: searchUsers
    intent: Search BIM 360 users by name, email or company
    question: How do I find a BIM 360 user by email address?
  - id: getUserProducts
    intent: List products a user has access to
    question: Which ACC products is a user assigned to in their projects?
  phrasing_ops: 9
  slug: autodesk-account-users-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The App Bundles API from Autodesk, for app bundles.
  name: Autodesk App Bundles API
  phrasing_intents:
  - id: getAppBundles
    intent: List my app bundles
    question: Which app bundles have I uploaded to Design Automation?
  - id: createAppBundle
    intent: Create an app bundle
    question: How do I upload a new app bundle for my scripts?
  - id: getAppBundle
    intent: Get an app bundle
    question: What engines and versions does one app bundle support?
  - id: deleteAppBundle
    intent: Delete an app bundle and all its versions
    question: Can I delete an app bundle along with every version and alias?
  - id: getAppBundleVersions
    intent: List the versions of an app bundle
    question: Which versions exist for one app bundle?
  - id: createAppBundleVersion
    intent: Create a version of an app bundle
    question: How do I publish a new version of an existing app bundle?
  - id: getAppBundleAliases
    intent: List the aliases of an app bundle
    question: What aliases point to my app bundle?
  - id: createAppBundleAlias
    intent: Create an alias for an app bundle version
    question: How do I create an alias that points to a specific app bundle version?
  phrasing_ops: 11
  slug: autodesk-app-bundles-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Companies API from Autodesk, for companies.
  name: Autodesk Companies API
  phrasing_intents:
  - id: getCompanies
    intent: List account companies with filtering
    question: How do I filter my account's companies by trade?
  - id: createCompany
    intent: Create a company via the construction admin endpoint
    question: Is there a construction admin endpoint for creating a company?
  - id: getCompanies
    intent: List all partner companies in an account
    question: Which partner companies are in my BIM 360 account?
  - id: createCompany
    intent: Create a partner company
    question: How do I add a new subcontractor company to my account?
  - id: importCompanies
    intent: Bulk import partner companies
    question: Can I import a batch of subcontractor companies at once?
  - id: getCompany
    intent: Get a partner company's details
    question: What trade and address does a specific company have?
  - id: patchCompanyDetails
    intent: Update a partner company's details
    question: How do I change a company's phone number?
  - id: patchCompanyImage
    intent: Upload a company's logo
    question: How do I upload a company's logo image?
  phrasing_ops: 10
  slug: autodesk-companies-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Derivatives API from Autodesk, for derivatives.
  name: Autodesk Derivatives API
  phrasing_intents:
  - id: getDerivativeDownload
    intent: Download a derivative file
    question: Can I download a model derivative file directly?
  - id: headCheckDerivative
    intent: Check a derivative's size before downloading
    question: How big is a model derivative before I download it?
  - id: getDerivativeUrl
    intent: Get a signed download URL for a derivative
    question: How do I download a model derivative with a signed URL and cookies?
  phrasing_ops: 3
  slug: autodesk-derivatives-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Folders API from Autodesk, for folders.
  name: Autodesk Folders API
  phrasing_intents:
  - id: getFolder
    intent: Get a folder in a project
    question: How do I look up a folder's details in a BIM 360 or Forma project?
  - id: patchFolder
    intent: Rename, move, hide or unhide a folder
    question: How do I rename a folder in a project?
  - id: getFolderContents
    intent: List items and folders inside a folder
    question: What is inside a folder in a BIM 360 or Forma project?
  - id: searchFolder
    intent: Search a folder and its subfolders for items
    question: How do I search a folder and all its subfolders for files I can access?
  - id: createFolder
    intent: Create a folder in a project
    question: How do I create a new folder inside a project?
  - id: getFolderParent
    intent: Get a folder's parent folder
    question: Which folder contains a given folder?
  - id: getFolderRefs
    intent: List resources with custom relationships to a folder
    question: Which items, folders or versions are custom-related to a folder?
  - id: getFolderRelationshipsRefs
    intent: List custom relationships on a folder
    question: What custom relationships point to or from a folder?
  phrasing_ops: 10
  slug: autodesk-folders-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Groups API from Autodesk, for groups.
  name: Autodesk Groups API
  phrasing_intents:
  - id: getGroups
    intent: List parameter groups in a collection
    question: What parameter groups exist in a collection in the parameters API?
  - id: createGroup
    intent: Create a parameter group
    question: How do I create a new parameter group in a collection?
  - id: getGroups
    intent: List facility groups (teams)
    question: Which facility groups or teams can I access?
  - id: getGroup
    intent: Get a facility group
    question: What are the details of one facility group?
  phrasing_ops: 4
  slug: autodesk-groups-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Hubs API from Autodesk, for hubs.
  name: Autodesk Hubs API
  phrasing_intents:
  - id: getHubs
    intent: List hubs I can access
    question: Which BIM 360, Fusion Team, A360 Personal or Forma hubs can my app access?
  - id: getHub
    intent: Get a hub
    question: How do I look up one hub by its ID?
  phrasing_ops: 2
  slug: autodesk-hubs-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Informational API from Autodesk, for informational.
  name: Autodesk Informational API
  phrasing_intents:
  - id: getFormats
    intent: List supported design file formats
    question: Which file types can I translate with the Model Derivative API?
  phrasing_ops: 1
  slug: autodesk-informational-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Issues API from Autodesk, for issues.
  name: Autodesk Issues API
  phrasing_intents:
  - id: getIssues
    intent: List quality issues in a BIM 360 container
    question: How do I list quality issues in a BIM 360 project container?
  - id: createIssue
    intent: Record a quality issue in a project
    question: How do I log a quality issue on a BIM model?
  - id: getIssue
    intent: Get a quality issue in a BIM 360 container
    question: How do I view one quality issue in a BIM 360 container?
  - id: updateIssue
    intent: Update a quality issue in a BIM 360 container
    question: How do I update an existing quality issue in a BIM 360 container?
  - id: getIssueTypes
    intent: List issue types and subtypes for a container
    question: What issue types and subtypes can I use in a BIM 360 container?
  - id: getIssueComments
    intent: List comments on a quality issue
    question: How do I see the comments on a quality issue?
  - id: createIssueComment
    intent: Comment on a quality issue
    question: How do I add a comment to a quality issue?
  - id: getIssues
    intent: List issues in a BIM 360 project
    question: How do I list all issues in a BIM 360 project?
  phrasing_ops: 11
  slug: autodesk-issues-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Items API from Autodesk, for items.
  name: Autodesk Items API
  phrasing_intents:
  - id: createItem
    intent: Create an item from a file
    question: How do I upload a file and create its first version as an item?
  - id: getItem
    intent: Get an item in a project
    question: How do I look up a document or design file in a BIM 360 or Forma project?
  - id: patchItem
    intent: Rename an item
    question: How do I rename a document or design file in a project?
  - id: getItemParentFolder
    intent: Get an item's parent folder
    question: Which folder contains a given item?
  - id: getItemRelationshipsRefs
    intent: List custom relationships on an item
    question: What custom relationships point to an item?
  - id: createItemRelationshipsRef
    intent: Create a custom relationship on an item
    question: How do I link an item to another resource with a custom relationship?
  - id: getItemRefs
    intent: List resources related to an item
    question: Which items, folders or versions reference a given item?
  - id: getItemRelationshipsLinks
    intent: List external links on an item
    question: What external links are attached to an item?
  phrasing_ops: 10
  slug: autodesk-items-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Jobs API from Autodesk, for jobs.
  name: Autodesk Jobs API
  phrasing_intents:
  - id: getJobs
    intent: List graph evaluation jobs
    question: Which graph evaluation jobs have I queued or running?
  - id: createJob
    intent: Queue a graph evaluation job
    question: How do I queue a graph evaluation job for a Flow Graph Engine graph?
  - id: getJob
    intent: Get a graph evaluation job's status
    question: Has my graph evaluation job finished yet?
  - id: cancelJob
    intent: Cancel a graph evaluation job
    question: How do I cancel a queued or running graph evaluation job?
  - id: getJobResult
    intent: Get a completed graph job's output
    question: Where do I get the output of a graph evaluation job that has finished?
  - id: startJob
    intent: Translate a design to another format
    question: How do I convert a design file into another format with Model Derivative?
  - id: specifyReferences
    intent: Specify files a design references
    question: How do I tell Model Derivative where the files a design references are located?
  phrasing_ops: 7
  slug: autodesk-jobs-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Manifest API from Autodesk, for manifest.
  name: Autodesk Manifest API
  phrasing_intents:
  - id: getManifest
    intent: Get a design's translation manifest
    question: What does the manifest of a translated design contain?
  - id: deleteManifest
    intent: Delete a design's manifest and derivatives
    question: Does deleting a design's manifest also remove its translated derivatives?
  phrasing_ops: 2
  slug: autodesk-manifest-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Metadata API from Autodesk, for metadata.
  name: Autodesk Metadata API
  phrasing_intents:
  - id: getMetadata
    intent: List viewable Model Views in a design
    question: Which Model Views exist in my translated design?
  - id: getObjectTree
    intent: Get the object tree of a viewable
    question: How do I get the object hierarchy for a specific viewable GUID?
  - id: getProperties
    intent: List all properties of a viewable
    question: What properties do all objects in a viewable have?
  - id: queryProperties
    intent: Query properties of a viewable's objects
    question: How do I query a viewable's objects for specific properties?
  - id: getObjectTree
    intent: Get the object hierarchy of a viewable
    question: How do I get the object tree for one Model View?
  - id: getAllProperties
    intent: List properties of all objects in a viewable
    question: What properties exist for every object in a Model View?
  - id: fetchSpecificProperties
    intent: Query specific properties of objects in a viewable
    question: How do I query only certain properties of objects in a viewable?
  - id: getSpecs
    intent: List parameter data types
    question: What data types can I use for parameter definitions?
  phrasing_ops: 11
  slug: autodesk-metadata-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Project Users API from Autodesk, for project users.
  name: Autodesk Project Users API
  phrasing_intents:
  - id: getProjectUsers
    intent: List project users via the v1 accounts path
    question: Is there a v1 path that lists project users by account and project?
  - id: addProjectUser
    intent: Add a user to a project via the v1 accounts path
    question: Can I add a user to a project through the v1 accounts endpoint?
  - id: updateProjectUser
    intent: Update a user on a project via the v1 accounts path
    question: Can I change a user's roles or products on a project through the v1 accounts path?
  - id: removeProjectUser
    intent: Remove a user from a project via the v1 accounts path
    question: Is there a v1 path to remove a user from a project by account and project?
  - id: getProjectUsers
    intent: List users on a project
    question: Who are the members of a project and what roles do they hold?
  - id: assignProjectUser
    intent: Add a user to a project
    question: How do I invite a new person to a project?
  - id: importProjectUsers
    intent: Bulk add users to a project
    question: Can I add many users to a project in one request?
  - id: getProjectUser
    intent: Get a user on a project
    question: Is a specific person a member of a project?
  phrasing_ops: 10
  slug: autodesk-project-users-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Projects API from Autodesk, for projects.
  name: Autodesk Projects API
  phrasing_intents:
  - id: getProjects
    intent: List projects in an account
    question: Which projects exist in an account?
  - id: createProject
    intent: Create a project in an account
    question: How do I create a new project in an account?
  - id: getProject
    intent: Get a project by account and project ID
    question: How do I fetch a project using both the account ID and project ID?
  - id: updateProject
    intent: Update a project's details
    question: How do I change a project's name or status?
  - id: getProject
    intent: Get a project by ID
    question: How do I fetch a project by its project ID?
  - id: createProjectImage
    intent: Set or update a project's image
    question: How do I upload a logo or image for a project?
  - id: getHubProjects
    intent: List active projects in a hub
    question: Which active projects exist in a BIM 360 or Forma hub?
  - id: getProject
    intent: Get a project in a hub
    question: How do I look up one project by its ID in a hub?
  phrasing_ops: 14
  slug: autodesk-projects-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Thumbnails API from Autodesk, for thumbnails.
  name: Autodesk Thumbnails API
  phrasing_intents:
  - id: getThumbnail
    intent: Get a thumbnail of a design
    question: How do I get a thumbnail image of a 3D model or design?
  phrasing_ops: 1
  slug: autodesk-thumbnails-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Token API from Autodesk, for token.
  name: Autodesk Token API
  phrasing_intents:
  - id: getToken
    intent: Exchange a code or refresh token for an access token
    question: How do I turn an authorization code into an access token?
  - id: revokeToken
    intent: Revoke an access or refresh token
    question: Can I revoke a refresh token that was issued to my app?
  - id: introspectToken
    intent: Inspect an access or reference token
    question: Can I check whether an access token is still valid?
  - id: authorize
    intent: Start the user authorization flow
    question: How do I get a user's consent to access their resources?
  - id: get-keys
    intent: Get the public keys for JWT validation
    question: Where do I get the public keys to validate JWT signatures?
  - id: get-oidc-spec
    intent: Get the OpenID Connect discovery document
    question: Which OpenID Connect endpoints does the authorization server support?
  - id: logout
    intent: Sign the user out of the authorization server
    question: How do I sign a user out of the authorization server?
  phrasing_ops: 7
  slug: autodesk-token-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Tokens API from Autodesk, for tokens.
  name: Autodesk Tokens API
  phrasing_intents:
  - id: createToken
    intent: Rotate a webhook secret token
    question: How do I rotate my webhook secret token?
  - id: deleteToken
    intent: Remove a webhook secret token
    question: How do I remove the secret token from my webhooks?
  - id: createToken
    intent: Set a webhook secret token
    question: How do I verify webhook payloads by setting a secret token?
  phrasing_ops: 3
  slug: autodesk-tokens-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Users API from Autodesk, for users.
  name: Autodesk Users API
  phrasing_intents:
  - id: getUserProfile
    intent: Get the authenticated user's profile
    question: What does the authenticated user's profile contain?
  - id: get-user-info
    intent: Get the user profile from the OIDC userinfo endpoint
    question: How do I get the profile of the user who just signed in through the OIDC userinfo endpoint?
  phrasing_ops: 2
  slug: autodesk-users-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Versions API from Autodesk, for versions.
  name: Autodesk Versions API
  phrasing_intents:
  - id: getItemVersions
    intent: List all versions of an item
    question: How do I see every version of an item in a project?
  - id: createVersion
    intent: Create a new version of an item
    question: How do I create a new version of an item after uploading its file?
  - id: getVersion
    intent: Get a version of an item
    question: How do I look up the details of one version of an item in a project?
  - id: patchVersion
    intent: Rename an item version
    question: Can I change the name of an existing item version?
  - id: getVersionItem
    intent: Get the item behind a version
    question: Which item does a given version belong to?
  - id: getVersionRefs
    intent: List resources a version points to
    question: Which folders, items or versions point to a given version?
  - id: getVersionRelationshipsRefs
    intent: List custom relationships on a version
    question: What custom relationships exist on a version, like dependencies or xrefs?
  - id: createVersionRelationshipsRef
    intent: Link a version to another resource
    question: How do I create a custom relationship between a version and another folder, item or version?
  phrasing_ops: 11
  slug: autodesk-versions-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Work Items API from Autodesk, for work items.
  name: Autodesk Work Items API
  phrasing_intents:
  - id: createWorkItem
    intent: Create and run a Design Automation work item
    question: How do I run a script on a design file in the cloud without installing AutoCAD?
  - id: getWorkItemStatus
    intent: Check the status of a work item
    question: Has my design automation work item finished yet?
  - id: deleteWorkItem
    intent: Cancel a pending or running work item
    question: How do I stop a design automation job that's still running?
  phrasing_ops: 3
  slug: autodesk-work-items-api
arazzos:
- description: Create an ACC project, resolve industry roles and the member's company, add the user, and confirm the roster.
  name: Autodesk Onboard a Project and Its First Member
  slug: autodesk-acc-project-onboarding-workflow
- description: Resolve issue types, open an issue against a model, add a comment, close it with an answer, and read it back.
  name: Autodesk Open, Comment On, and Close a BIM 360 Issue
  slug: autodesk-bim360-issue-triage-workflow
- description: Pick an engine, publish an AppBundle and Activity with aliases, then run and poll a WorkItem.
  name: Autodesk Run a Design Automation WorkItem
  slug: autodesk-design-automation-workitem-workflow
- description: Upload a Bifrost graph, queue an evaluation job with inputs, poll it, and collect the outputs.
  name: Autodesk Evaluate a Bifrost Graph in the Cloud
  slug: autodesk-flow-graph-evaluation-workflow
- description: Search a folder for a file, read its current tip, create a new version, and list the version history.
  name: Autodesk Add a New Version to an Existing File
  slug: autodesk-item-new-version-workflow
- description: Confirm a translation, resolve a viewable, walk its object tree, and query filtered properties.
  name: Autodesk Extract Model Properties
  slug: autodesk-model-properties-extraction-workflow
- description: Create an OSS bucket, upload a design file, translate it to SVF2, and poll the manifest until it is viewable.
  name: Autodesk Upload and Translate a Model for the Viewer
  slug: autodesk-model-translation-workflow
- description: Confirm a bucket, locate an object, read its details, and mint a time-limited signed download URL.
  name: Autodesk Distribute an OSS Object via Signed URL
  slug: autodesk-oss-signed-url-distribution-workflow
- description: Resolve valid specs, create a collection and group, define a parameter, and read it back.
  name: Autodesk Define a Shared Parameter in a Collection
  slug: autodesk-parameters-collection-setup-workflow
- description: Navigate hub to project to top folders, create a subfolder, and publish a file item into it.
  name: Autodesk Publish a File into a Project Folder
  slug: autodesk-project-file-upload-workflow
- description: Create a photoscene, upload photos, start processing, poll until done, and fetch the 3D result.
  name: Autodesk Photogrammetry Reconstruction
  slug: autodesk-reality-capture-photoscene-workflow
- description: Find a sustainability dataset, locate a regional emission record, read its factor, and calculate emissions.
  name: Autodesk Calculate Embodied Carbon from a Regional Dataset
  slug: autodesk-sustainability-carbon-calculation-workflow
- description: Resolve a twin and model, read its schema, scan elements, read their properties, and mutate custom values.
  name: Autodesk Write Facility Data Back to a Tandem Twin
  slug: autodesk-tandem-element-properties-workflow
- description: Resolve a twin's IoT streams, push time-series datapoints, and read the series back.
  name: Autodesk Push Sensor Readings into a Tandem Stream
  slug: autodesk-tandem-iot-stream-workflow
- description: Send a user through Autodesk consent, exchange the code for tokens, and read their profile.
  name: Autodesk Three-Legged User Login
  slug: autodesk-three-legged-user-login-workflow
- description: Mint a client-credentials access token, verify its scopes, and revoke it.
  name: Autodesk Two-Legged Token Lifecycle
  slug: autodesk-two-legged-token-lifecycle-workflow
- description: Discover event systems and events, set a signing secret, create a scoped hook, and confirm it is active.
  name: Autodesk Subscribe to Events with a Signed Webhook
  slug: autodesk-webhook-subscription-workflow
artifact_total: 563
asyncapis:
- description: Event-driven API for receiving real-time notifications from Autodesk Platform Services. When subscribed via the Webhooks REST API, Autodesk sends HTTP POST callbacks to your registered URL when events
  name: Autodesk Webhooks Events
  slug: autodesk-webhooks-asyncapi
collections:
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users API
  slug: postman-autodesk-account-users-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users Activities API
  slug: postman-autodesk-activities-api
- collection_type: postman
  name: Autodesk ACC Account Account Users Admin API
  slug: postman-autodesk-admin-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users AppBundles API
  slug: postman-autodesk-appbundles-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users Authorization API
  slug: postman-autodesk-authorization-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users Calculations API
  slug: postman-autodesk-calculations-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users Collections API
  slug: postman-autodesk-collections-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users Companies API
  slug: postman-autodesk-companies-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users Datasets API
  slug: postman-autodesk-datasets-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users Derivatives API
  slug: postman-autodesk-derivatives-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users Elements API
  slug: postman-autodesk-elements-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users Engines API
  slug: postman-autodesk-engines-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users Files API
  slug: postman-autodesk-files-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users Folders API
  slug: postman-autodesk-folders-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users Forge Apps API
  slug: postman-autodesk-forge-apps-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users Graphs API
  slug: postman-autodesk-graphs-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users Groups API
  slug: postman-autodesk-groups-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users Hooks API
  slug: postman-autodesk-hooks-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users Hubs API
  slug: postman-autodesk-hubs-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users Industry Roles API
  slug: postman-autodesk-industry-roles-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users Informational API
  slug: postman-autodesk-informational-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users Issues API
  slug: postman-autodesk-issues-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users Items API
  slug: postman-autodesk-items-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users Jobs API
  slug: postman-autodesk-jobs-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users Keys API
  slug: postman-autodesk-keys-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users Manifest API
  slug: postman-autodesk-manifest-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users Metadata API
  slug: postman-autodesk-metadata-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users Models API
  slug: postman-autodesk-models-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users Object Storage Service API
  slug: postman-autodesk-object-storage-service-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users Parameters API
  slug: postman-autodesk-parameters-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users Photoscenes API
  slug: postman-autodesk-photoscenes-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users Processing API
  slug: postman-autodesk-processing-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users Project Users API
  slug: postman-autodesk-project-users-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users Projects API
  slug: postman-autodesk-projects-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users Records API
  slug: postman-autodesk-records-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users Results API
  slug: postman-autodesk-results-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users RFIs API
  slug: postman-autodesk-rfis-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users Schema API
  slug: postman-autodesk-schema-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users Service Limits API
  slug: postman-autodesk-service-limits-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users Streams API
  slug: postman-autodesk-streams-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users Systems API
  slug: postman-autodesk-systems-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users Thumbnails API
  slug: postman-autodesk-thumbnails-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users Token API
  slug: postman-autodesk-token-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users Tokens API
  slug: postman-autodesk-tokens-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users Twins API
  slug: postman-autodesk-twins-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users API
  slug: postman-autodesk-users-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users Versions API
  slug: postman-autodesk-versions-api
- collection_type: postman
  name: Autodesk ACC Account Admin Account Users WorkItems API
  slug: postman-autodesk-workitems-api
- collection_type: open
  name: Autodesk ACC Account Admin API
  slug: open-autodesk-acc-account-admin
- collection_type: open
  name: Autodesk ACC Account Admin Account Users API
  slug: open-autodesk-account-users-api
- collection_type: open
  name: Autodesk ACC Account Admin Account Users Activities API
  slug: open-autodesk-activities-api
- collection_type: open
  name: Autodesk ACC Account Account Users Admin API
  slug: open-autodesk-admin-api
- collection_type: open
  name: Autodesk ACC Account Admin Account Users AppBundles API
  slug: open-autodesk-appbundles-api
- collection_type: open
  name: Autodesk Authentication API
  slug: open-autodesk-authentication
- collection_type: open
  name: Autodesk ACC Account Admin Account Users Authorization API
  slug: open-autodesk-authorization-api
- collection_type: open
  name: Autodesk BIM 360 API
  slug: open-autodesk-bim360
- collection_type: open
  name: Autodesk ACC Account Admin Account Users Calculations API
  slug: open-autodesk-calculations-api
- collection_type: open
  name: Autodesk ACC Account Admin Account Users Collections API
  slug: open-autodesk-collections-api
- collection_type: open
  name: Autodesk ACC Account Admin Account Users Companies API
  slug: open-autodesk-companies-api
- collection_type: open
  name: Autodesk Data Management API
  slug: open-autodesk-data-management
- collection_type: open
  name: Autodesk ACC Account Admin Account Users Datasets API
  slug: open-autodesk-datasets-api
- collection_type: open
  name: Autodesk ACC Account Admin Account Users Derivatives API
  slug: open-autodesk-derivatives-api
- collection_type: open
  name: Autodesk Design Automation API
  slug: open-autodesk-design-automation
- collection_type: open
  name: Autodesk ACC Account Admin Account Users Elements API
  slug: open-autodesk-elements-api
- collection_type: open
  name: Autodesk ACC Account Admin Account Users Engines API
  slug: open-autodesk-engines-api
- collection_type: open
  name: Autodesk ACC Account Admin Account Users Files API
  slug: open-autodesk-files-api
- collection_type: open
  name: Autodesk Flow Graph Engine API
  slug: open-autodesk-flow-graph-engine
- collection_type: open
  name: Autodesk ACC Account Admin Account Users Folders API
  slug: open-autodesk-folders-api
- collection_type: open
  name: Autodesk ACC Account Admin Account Users Forge Apps API
  slug: open-autodesk-forge-apps-api
- collection_type: open
  name: Autodesk ACC Account Admin Account Users Graphs API
  slug: open-autodesk-graphs-api
- collection_type: open
  name: Autodesk ACC Account Admin Account Users Groups API
  slug: open-autodesk-groups-api
- collection_type: open
  name: Autodesk ACC Account Admin Account Users Hooks API
  slug: open-autodesk-hooks-api
- collection_type: open
  name: Autodesk ACC Account Admin Account Users Hubs API
  slug: open-autodesk-hubs-api
- collection_type: open
  name: Autodesk ACC Account Admin Account Users Industry Roles API
  slug: open-autodesk-industry-roles-api
- collection_type: open
  name: Autodesk ACC Account Admin Account Users Informational API
  slug: open-autodesk-informational-api
- collection_type: open
  name: Autodesk ACC Account Admin Account Users Issues API
  slug: open-autodesk-issues-api
- collection_type: open
  name: Autodesk ACC Account Admin Account Users Items API
  slug: open-autodesk-items-api
- collection_type: open
  name: Autodesk ACC Account Admin Account Users Jobs API
  slug: open-autodesk-jobs-api
- collection_type: open
  name: Autodesk ACC Account Admin Account Users Keys API
  slug: open-autodesk-keys-api
- collection_type: open
  name: Autodesk ACC Account Admin Account Users Manifest API
  slug: open-autodesk-manifest-api
- collection_type: open
  name: Autodesk ACC Account Admin Account Users Metadata API
  slug: open-autodesk-metadata-api
- collection_type: open
  name: Autodesk Model Derivative API
  slug: open-autodesk-model-derivative
- collection_type: open
  name: Autodesk ACC Account Admin Account Users Models API
  slug: open-autodesk-models-api
- collection_type: open
  name: Autodesk ACC Account Admin Account Users Object Storage Service API
  slug: open-autodesk-object-storage-service-api
- collection_type: open
  name: Autodesk ACC Account Admin Account Users Parameters API
  slug: open-autodesk-parameters-api
- collection_type: open
  name: Autodesk Parameters API
  slug: open-autodesk-parameters
- collection_type: open
  name: Autodesk ACC Account Admin Account Users Photoscenes API
  slug: open-autodesk-photoscenes-api
- collection_type: open
  name: Autodesk ACC Account Admin Account Users Processing API
  slug: open-autodesk-processing-api
- collection_type: open
  name: Autodesk ACC Account Admin Account Users Project Users API
  slug: open-autodesk-project-users-api
- collection_type: open
  name: Autodesk ACC Account Admin Account Users Projects API
  slug: open-autodesk-projects-api
- collection_type: open
  name: Autodesk ACC Account Admin Account Users Records API
  slug: open-autodesk-records-api
- collection_type: open
  name: Autodesk ACC Account Admin Account Users Results API
  slug: open-autodesk-results-api
- collection_type: open
  name: Autodesk ACC Account Admin Account Users RFIs API
  slug: open-autodesk-rfis-api
- collection_type: open
  name: Autodesk ACC Account Admin Account Users Schema API
  slug: open-autodesk-schema-api
- collection_type: open
  name: Autodesk ACC Account Admin Account Users Service Limits API
  slug: open-autodesk-service-limits-api
- collection_type: open
  name: Autodesk ACC Account Admin Account Users Streams API
  slug: open-autodesk-streams-api
- collection_type: open
  name: Autodesk Sustainability Data API
  slug: open-autodesk-sustainability-data
- collection_type: open
  name: Autodesk ACC Account Admin Account Users Systems API
  slug: open-autodesk-systems-api
- collection_type: open
  name: Autodesk Tandem Data API
  slug: open-autodesk-tandem-data
- collection_type: open
  name: Autodesk ACC Account Admin Account Users Thumbnails API
  slug: open-autodesk-thumbnails-api
- collection_type: open
  name: Autodesk ACC Account Admin Account Users Token API
  slug: open-autodesk-token-api
- collection_type: open
  name: Autodesk ACC Account Admin Account Users Tokens API
  slug: open-autodesk-tokens-api
- collection_type: open
  name: Autodesk ACC Account Admin Account Users Twins API
  slug: open-autodesk-twins-api
- collection_type: open
  name: Autodesk ACC Account Admin Account Users API
  slug: open-autodesk-users-api
- collection_type: open
  name: Autodesk ACC Account Admin Account Users Versions API
  slug: open-autodesk-versions-api
- collection_type: open
  name: Autodesk Webhooks API
  slug: open-autodesk-webhooks
- collection_type: open
  name: Autodesk ACC Account Admin Account Users WorkItems API
  slug: open-autodesk-workitems-api
common:
- group: operate
  href: https://artifacts.apis.io/autodesk/rate-limits/autodesk-webhooks-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/autodesk-webhooks-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/autodesk/rate-limits/autodesk-model-derivative-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/autodesk-model-derivative-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/autodesk/rate-limits/autodesk-automation-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/autodesk-automation-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/autodesk/rate-limits/autodesk-authentication-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/autodesk-authentication-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/autodesk/rules/autodesk-rules.yml
  title: ''
  type: Spectral
  url: rules/autodesk-rules.yml
- group: design
  href: https://artifacts.apis.io/autodesk/rules/autodesk-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/autodesk-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/autodesk/rules/autodesk-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/autodesk-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/autodesk/json-ld/autodesk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/autodesk-context.jsonld
- group: design
  href: https://artifacts.apis.io/autodesk/vocabulary/autodesk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/autodesk-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/autodesk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/autodesk/asyncapi/autodesk-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/autodesk-webhooks-asyncapi.yml
- group: docs
  href: https://artifacts.apis.io/autodesk/asyncapi/autodesk-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/autodesk-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/autodesk/conventions/autodesk-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/autodesk-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.autodesk.com/trust/overview
- group: auth
  title: ''
  type: Security
  url: https://www.autodesk.com/trust/security/vulnerability-disclosure-policy
- group: operate
  title: ''
  type: Deprecation
  url: https://aps.autodesk.com/topics/breaking-changes
- group: design
  href: https://artifacts.apis.io/autodesk/errors/autodesk-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/autodesk-error-codes.yml
- group: build
  href: https://artifacts.apis.io/autodesk/mcp/autodesk-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/autodesk-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/autodesk/hosts/autodesk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/autodesk-hosts.yml
- group: build
  href: https://artifacts.apis.io/autodesk/integrations/autodesk-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/autodesk-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/autodesk/vendors/autodesk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/autodesk-vendors.yml
- group: build
  href: https://artifacts.apis.io/autodesk/packages/autodesk-packages.yml
  title: ''
  type: SDKs
  url: packages/autodesk-packages.yml
- group: commercial
  href: https://artifacts.apis.io/autodesk/plans/autodesk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/autodesk-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/autodesk/rate-limits/autodesk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/autodesk-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/autodesk/finops/autodesk-finops.yml
  title: ''
  type: FinOps
  url: finops/autodesk-finops.yml
- group: other
  href: https://artifacts.apis.io/autodesk/capabilities/autodesk-capability-edges.yml
  title: Autodesk Business Capability Map
  type: CapabilityMap
  url: capabilities/autodesk-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/autodesk/overview
- group: agent
  href: https://artifacts.apis.io/autodesk/agentic-access/autodesk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/autodesk-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/autodesk/security/autodesk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autodesk-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/autodesk/authentication/autodesk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/autodesk-authentication.yml
- group: auth
  href: https://artifacts.apis.io/autodesk/scopes/autodesk-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/autodesk-scopes.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/autodesk-platform-services/skills
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/autodesk
- group: start
  title: ''
  type: Portal
  url: https://aps.autodesk.com/
- group: company
  title: ''
  type: Blog
  url: https://aps.autodesk.com/blog
- group: operate
  title: ''
  type: Support
  url: https://aps.autodesk.com/en/support/get-help
- group: start
  title: ''
  type: GettingStarted
  url: https://aps.autodesk.com/en/docs/oauth/v2/tutorials/get-started-with-aps/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.autodesk.com/company/legal-notices-trademarks/terms-of-service-autodesk360-web-services/forge-platform-web-services-api-terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.autodesk.com/company/legal-notices-trademarks/privacy-statement
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/autodesk-platform-services
- group: docs
  title: ''
  type: Documentation
  url: https://aps.autodesk.com/developer/documentation
- group: commercial
  title: ''
  type: Pricing
  url: https://aps.autodesk.com/pricing
- group: build
  title: ''
  type: CodeExamples
  url: https://aps.autodesk.com/code-samples
- group: start
  title: ''
  type: GettingStarted
  url: https://get-started.aps.autodesk.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.autodesk.com/
- group: operate
  title: ''
  type: Roadmap
  url: https://aps.autodesk.com/aps-roadmap
- group: start
  title: ''
  type: Console
  url: https://aps.autodesk.com/myapps/
- group: start
  title: ''
  type: Login
  url: https://accounts.autodesk.com
- group: auth
  title: ''
  type: Authentication
  url: https://aps.autodesk.com/en/docs/oauth/v2
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@autodesk
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/autodesk-forge+or+autodesk-aps
- group: company
  title: ''
  type: Website
  url: https://www.autodesk.com
- group: build
  href: https://artifacts.apis.io/autodesk/packages/autodesk-packages.yml
  title: ''
  type: Packages
  url: packages/autodesk-packages.yml
- group: agent
  href: https://artifacts.apis.io/autodesk/well-known/autodesk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/autodesk-well-known.yml
- group: agent
  href: https://artifacts.apis.io/autodesk/mcp/autodesk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/autodesk-mcp.yml
- group: agent
  href: https://artifacts.apis.io/autodesk/llms/autodesk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/autodesk-llms.txt
- group: design
  href: https://artifacts.apis.io/autodesk/conformance/autodesk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/autodesk-conformance.yml
- group: design
  href: https://artifacts.apis.io/autodesk/errors/autodesk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/autodesk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/autodesk/lifecycle/autodesk-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/autodesk-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/autodesk/conventions/autodesk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/autodesk-conventions.yml
- group: operate
  href: https://artifacts.apis.io/autodesk/changelog/autodesk-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/autodesk-changelog.yml
- group: design
  href: https://artifacts.apis.io/autodesk/components/autodesk-components.yml
  title: ''
  type: Components
  url: components/autodesk-components.yml
- group: design
  href: https://artifacts.apis.io/autodesk/data-model/autodesk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/autodesk-data-model.yml
- group: auth
  href: https://artifacts.apis.io/autodesk/security/autodesk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/autodesk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/autodesk/security/autodesk-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/autodesk-trust-center.yml
- group: other
  href: https://artifacts.apis.io/autodesk/overlays/autodesk-acc-account-admin-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/autodesk-acc-account-admin-overlay.yaml
- group: other
  href: https://artifacts.apis.io/autodesk/overlays/autodesk-authentication-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/autodesk-authentication-overlay.yaml
- group: other
  href: https://artifacts.apis.io/autodesk/overlays/autodesk-bim360-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/autodesk-bim360-overlay.yaml
- group: other
  href: https://artifacts.apis.io/autodesk/overlays/autodesk-data-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/autodesk-data-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/autodesk/overlays/autodesk-design-automation-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/autodesk-design-automation-overlay.yaml
- group: other
  href: https://artifacts.apis.io/autodesk/overlays/autodesk-flow-graph-engine-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/autodesk-flow-graph-engine-overlay.yaml
- group: other
  href: https://artifacts.apis.io/autodesk/overlays/autodesk-model-derivative-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/autodesk-model-derivative-overlay.yaml
- group: other
  href: https://artifacts.apis.io/autodesk/overlays/autodesk-parameters-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/autodesk-parameters-overlay.yaml
- group: other
  href: https://artifacts.apis.io/autodesk/overlays/autodesk-reality-capture-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/autodesk-reality-capture-overlay.yaml
- group: other
  href: https://artifacts.apis.io/autodesk/overlays/autodesk-sustainability-data-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/autodesk-sustainability-data-overlay.yaml
- group: other
  href: https://artifacts.apis.io/autodesk/overlays/autodesk-tandem-data-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/autodesk-tandem-data-overlay.yaml
- group: other
  href: https://artifacts.apis.io/autodesk/overlays/autodesk-webhooks-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/autodesk-webhooks-overlay.yaml
- group: design
  href: https://artifacts.apis.io/autodesk/arazzo/autodesk-two-legged-token-lifecycle-workflow.yml
  title: Autodesk Two-Legged Token Lifecycle
  type: Arazzo
  url: arazzo/autodesk-two-legged-token-lifecycle-workflow.yml
- group: design
  href: https://artifacts.apis.io/autodesk/arazzo/autodesk-three-legged-user-login-workflow.yml
  title: Autodesk Three-Legged User Login
  type: Arazzo
  url: arazzo/autodesk-three-legged-user-login-workflow.yml
- group: design
  href: https://artifacts.apis.io/autodesk/arazzo/autodesk-model-translation-workflow.yml
  title: Autodesk Upload and Translate a Model for the Viewer
  type: Arazzo
  url: arazzo/autodesk-model-translation-workflow.yml
- group: design
  href: https://artifacts.apis.io/autodesk/arazzo/autodesk-model-properties-extraction-workflow.yml
  title: Autodesk Extract Model Properties
  type: Arazzo
  url: arazzo/autodesk-model-properties-extraction-workflow.yml
- group: design
  href: https://artifacts.apis.io/autodesk/arazzo/autodesk-oss-signed-url-distribution-workflow.yml
  title: Autodesk Distribute an OSS Object via Signed URL
  type: Arazzo
  url: arazzo/autodesk-oss-signed-url-distribution-workflow.yml
- group: design
  href: https://artifacts.apis.io/autodesk/arazzo/autodesk-project-file-upload-workflow.yml
  title: Autodesk Publish a File into a Project Folder
  type: Arazzo
  url: arazzo/autodesk-project-file-upload-workflow.yml
- group: design
  href: https://artifacts.apis.io/autodesk/arazzo/autodesk-item-new-version-workflow.yml
  title: Autodesk Add a New Version to an Existing File
  type: Arazzo
  url: arazzo/autodesk-item-new-version-workflow.yml
- group: design
  href: https://artifacts.apis.io/autodesk/arazzo/autodesk-design-automation-workitem-workflow.yml
  title: Autodesk Run a Design Automation WorkItem
  type: Arazzo
  url: arazzo/autodesk-design-automation-workitem-workflow.yml
- group: design
  href: https://artifacts.apis.io/autodesk/arazzo/autodesk-reality-capture-photoscene-workflow.yml
  title: Autodesk Photogrammetry Reconstruction
  type: Arazzo
  url: arazzo/autodesk-reality-capture-photoscene-workflow.yml
- group: design
  href: https://artifacts.apis.io/autodesk/arazzo/autodesk-webhook-subscription-workflow.yml
  title: Autodesk Subscribe to Events with a Signed Webhook
  type: Arazzo
  url: arazzo/autodesk-webhook-subscription-workflow.yml
- group: design
  href: https://artifacts.apis.io/autodesk/arazzo/autodesk-acc-project-onboarding-workflow.yml
  title: Autodesk Onboard a Project and Its First Member
  type: Arazzo
  url: arazzo/autodesk-acc-project-onboarding-workflow.yml
- group: design
  href: https://artifacts.apis.io/autodesk/arazzo/autodesk-bim360-issue-triage-workflow.yml
  title: Autodesk Open, Comment On, and Close a BIM 360 Issue
  type: Arazzo
  url: arazzo/autodesk-bim360-issue-triage-workflow.yml
- group: design
  href: https://artifacts.apis.io/autodesk/arazzo/autodesk-flow-graph-evaluation-workflow.yml
  title: Autodesk Evaluate a Bifrost Graph in the Cloud
  type: Arazzo
  url: arazzo/autodesk-flow-graph-evaluation-workflow.yml
- group: design
  href: https://artifacts.apis.io/autodesk/arazzo/autodesk-tandem-element-properties-workflow.yml
  title: Autodesk Write Facility Data Back to a Tandem Twin
  type: Arazzo
  url: arazzo/autodesk-tandem-element-properties-workflow.yml
- group: design
  href: https://artifacts.apis.io/autodesk/arazzo/autodesk-tandem-iot-stream-workflow.yml
  title: Autodesk Push Sensor Readings into a Tandem Stream
  type: Arazzo
  url: arazzo/autodesk-tandem-iot-stream-workflow.yml
- group: design
  href: https://artifacts.apis.io/autodesk/arazzo/autodesk-sustainability-carbon-calculation-workflow.yml
  title: Autodesk Calculate Embodied Carbon from a Regional Dataset
  type: Arazzo
  url: arazzo/autodesk-sustainability-carbon-calculation-workflow.yml
- group: design
  href: https://artifacts.apis.io/autodesk/arazzo/autodesk-parameters-collection-setup-workflow.yml
  title: Autodesk Define a Shared Parameter in a Collection
  type: Arazzo
  url: arazzo/autodesk-parameters-collection-setup-workflow.yml
created: '2024-11-13'
description: Autodesk is a global leader in design, engineering, and entertainment software, providing cloud-connected platform APIs through Autodesk Platform Services (APS). APS APIs enable developers to build applications that access design data, automate workflows, visualize 3D models, manage construction projects, create digital twins, and integrate sustainability data across Autodesk's product ecosystem including AutoCAD, Revit, Inventor, Maya, BIM 360, and Autodesk Construction Cloud.
features:
- description: Industry-standard OAuth 2.0 authentication enabling secure access to Autodesk platform services and user data across all APS APIs.
  name: OAuth 2.0 Authentication
- description: Model Derivative API translates over 60 CAD file formats to web-viewable SVF and SVF2 formats, enabling browser-based 3D visualization.
  name: Design File Translation
- description: Design Automation API enables batch processing of CAD operations at scale using cloud engines for AutoCAD, Revit, Inventor, and Fusion.
  name: Cloud Design Automation
- description: Tandem Data API enables building digital twin applications by connecting BIM model data with IoT sensors, asset management, and facility systems.
  name: Digital Twins
- description: ACC APIs provide programmatic access to construction project management, issues, RFIs, submittals, cost, and coordination data.
  name: Construction Cloud Integration
- description: Access to regional environmental and carbon emissions data for integrating sustainability calculations into design workflows.
  name: Sustainability Data
- description: Photogrammetry-based 3D model generation from photographs using cloud-scale structure-from-motion algorithms.
  name: Reality Capture
finops:
- has_sources: true
  method: derived
  name: Autodesk Finops
  primary_unit: ''
  service_category: ''
  slug: autodesk-finops
  template: true
graphqls:
- description: The AEC Data Model API provides direct cloud access to granular design data via GraphQL, enabling navigation through data structures from hubs and projects to individual elements and parameters withou
  name: Autodesk GraphQL API
  slug: autodesk-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/autodesk.png
integrations:
- description: Deep integration with Autodesk Revit for BIM data access, parameter management, and design automation via APS APIs.
  name: Revit
- description: Integration with AutoCAD for cloud-based drawing generation and data extraction via the Design Automation API.
  name: AutoCAD
- description: CRM and project management integration connecting Autodesk construction data with Salesforce customer and project records.
  name: Salesforce
- description: ERP integration connecting ACC cost management and project data with SAP for enterprise financial reporting and project accounting.
  name: SAP
json_schemas:
- name: AccountUsersResponse
  property_count: 2
  slug: autodesk-account-users-response
- name: AccountUsersResponse
  property_count: 2
  slug: autodesk-accountusersresponse
- name: ActivityPayload
  property_count: 7
  slug: autodesk-activity-payload
- name: Activity
  property_count: 7
  slug: autodesk-activity
- name: ActivityPayload
  property_count: 7
  slug: autodesk-activitypayload
- name: AddBim360UserRequest
  property_count: 4
  slug: autodesk-add-bim360-user-request
- name: AddProjectUserRequest
  property_count: 4
  slug: autodesk-add-project-user-request
- name: AddBim360UserRequest
  property_count: 4
  slug: autodesk-addbim360userrequest
- name: AddProjectUserRequest
  property_count: 4
  slug: autodesk-addprojectuserrequest
- name: AliasPayload
  property_count: 3
  slug: autodesk-alias-payload
- name: Alias
  property_count: 3
  slug: autodesk-alias
- name: AliasPatch
  property_count: 2
  slug: autodesk-aliaspatch
- name: AliasPayload
  property_count: 3
  slug: autodesk-aliaspayload
- name: AppBundlePayload
  property_count: 4
  slug: autodesk-app-bundle-payload
- name: AppBundle
  property_count: 5
  slug: autodesk-app-bundle
- name: AppBundle
  property_count: 5
  slug: autodesk-appbundle
- name: AppBundlePayload
  property_count: 4
  slug: autodesk-appbundlepayload
- name: attachmentspayload
  property_count: 2
  slug: autodesk-attachments-payload
- name: attr_definition
  property_count: 2
  slug: autodesk-attr-definition-page
- name: attr_mapping
  property_count: 2
  slug: autodesk-attr-mapping-page
- name: BatchCompleteUploadPayload
  property_count: 1
  slug: autodesk-batch-complete-upload-payload
- name: BatchSignedS3DownloadPayload
  property_count: 1
  slug: autodesk-batch-signed-s3-download-payload
- name: BatchSignedS3Upload
  property_count: 1
  slug: autodesk-batch-signed-s3-upload
- name: Bim360User
  property_count: 13
  slug: autodesk-bim360-user
- name: Bim360UsersResponse
  property_count: 2
  slug: autodesk-bim360-users-response
- name: Bim360User
  property_count: 13
  slug: autodesk-bim360user
- name: Bim360UsersResponse
  property_count: 2
  slug: autodesk-bim360usersresponse
- name: Bucket
  property_count: 5
  slug: autodesk-bucket
- name: BucketsResponse
  property_count: 2
  slug: autodesk-buckets-response
- name: BucketsResponse
  property_count: 2
  slug: autodesk-bucketsresponse
- name: BusinessUnitsPayload
  property_count: 1
  slug: autodesk-business-units-payload
- name: BusinessUnitsResponse
  property_count: 1
  slug: autodesk-business-units
- name: CalculationRequest
  property_count: 4
  slug: autodesk-calculation-request
- name: CalculationResponse
  property_count: 5
  slug: autodesk-calculation-response
- name: CalculationRequest
  property_count: 4
  slug: autodesk-calculationrequest
- name: CalculationResponse
  property_count: 5
  slug: autodesk-calculationresponse
- name: CategoriesResponse
  property_count: 1
  slug: autodesk-categoriesresponse
- name: Collection
  property_count: 7
  slug: autodesk-collection
- name: CollectionsResponse
  property_count: 2
  slug: autodesk-collections-response
- name: CollectionsResponse
  property_count: 2
  slug: autodesk-collectionsresponse
- name: CommandPayload
  property_count: 2
  slug: autodesk-command-payload
- name: Command
  property_count: 2
  slug: autodesk-command
- name: comment
  property_count: 10
  slug: autodesk-comment
- name: CommentsResponse
  property_count: 1
  slug: autodesk-commentsresponse
- name: CompaniesResponse
  property_count: 2
  slug: autodesk-companies-response
- name: CompaniesResponse
  property_count: 2
  slug: autodesk-companiesresponse
- name: Company
  property_count: 14
  slug: autodesk-company
- name: CreateBucketRequest
  property_count: 3
  slug: autodesk-create-bucket-request
- name: CreateCollectionRequest
  property_count: 2
  slug: autodesk-create-collection-request
- name: CreateCompanyRequest
  property_count: 10
  slug: autodesk-create-company-request
- name: CreateFolderRequest
  property_count: 2
  slug: autodesk-create-folder-request
- name: CreateGroupRequest
  property_count: 2
  slug: autodesk-create-group-request
- name: CreateHookPayload
  property_count: 6
  slug: autodesk-create-hook-payload
- name: CreateIssueRequest
  property_count: 1
  slug: autodesk-create-issue-request
- name: CreateItemRequest
  property_count: 3
  slug: autodesk-create-item-request
- name: CreateJobRequest
  property_count: 3
  slug: autodesk-create-job-request
- name: CreateParameterRequest
  property_count: 7
  slug: autodesk-create-parameter-request
- name: CreatePhotosceneRequest
  property_count: 5
  slug: autodesk-create-photoscene-request
- name: CreateProjectRequest
  property_count: 16
  slug: autodesk-create-project-request
- name: Create Service Account Payload
  property_count: 3
  slug: autodesk-create-service-account-payload
- name: CreateSignedResourcePayload
  property_count: 2
  slug: autodesk-create-signed-resource-payload
- name: CreateVersionRequest
  property_count: 2
  slug: autodesk-create-version-request
- name: CreateBucketRequest
  property_count: 3
  slug: autodesk-createbucketrequest
- name: CreateCollectionRequest
  property_count: 2
  slug: autodesk-createcollectionrequest
- name: CreateCommentRequest
  property_count: 1
  slug: autodesk-createcommentrequest
- name: CreateCompanyRequest
  property_count: 10
  slug: autodesk-createcompanyrequest
- name: CreatedHooks
  property_count: 1
  slug: autodesk-created-hooks
- name: CreatedVersion
  property_count: 4
  slug: autodesk-created-version
- name: CreateFolderRequest
  property_count: 2
  slug: autodesk-createfolderrequest
- name: CreateGroupRequest
  property_count: 2
  slug: autodesk-creategrouprequest
- name: CreateHookPayload
  property_count: 6
  slug: autodesk-createhookpayload
- name: CreateIssueRequest
  property_count: 1
  slug: autodesk-createissuerequest
- name: CreateItemRequest
  property_count: 3
  slug: autodesk-createitemrequest
- name: CreateJobRequest
  property_count: 3
  slug: autodesk-createjobrequest
- name: CreateParameterRequest
  property_count: 7
  slug: autodesk-createparameterrequest
- name: CreatePhotosceneRequest
  property_count: 5
  slug: autodesk-createphotoscenerequest
- name: CreateProjectRequest
  property_count: 16
  slug: autodesk-createprojectrequest
- name: CreateVersionRequest
  property_count: 2
  slug: autodesk-createversionrequest
- name: Dataset
  property_count: 8
  slug: autodesk-dataset
- name: DatasetsResponse
  property_count: 2
  slug: autodesk-datasets-response
- name: DatasetsResponse
  property_count: 2
  slug: autodesk-datasetsresponse
- name: DerivativeDownload
  property_count: 5
  slug: autodesk-derivative-download
- name: Derivative
  property_count: 6
  slug: autodesk-derivative
- name: DerivativeChild
  property_count: 9
  slug: autodesk-derivativechild
- name: DisciplinesResponse
  property_count: 1
  slug: autodesk-disciplinesresponse
- name: DownloadPayload
  property_count: 2
  slug: autodesk-download-payload
- name: Enable or Disable Service Account key Request
  property_count: 1
  slug: autodesk-enable-disable-service-account-key-payload
- name: Engine
  property_count: 4
  slug: autodesk-engine
- name: ErrorResponse
  property_count: 4
  slug: autodesk-errorresponse
- name: EventsResponse
  property_count: 1
  slug: autodesk-events-response
- name: EventsResponse
  property_count: 1
  slug: autodesk-eventsresponse
- name: Exchange JWT Token
  property_count: 3
  slug: autodesk-exchange-jwt-token
- name: Extension
  property_count: 3
  slug: autodesk-extension
- name: FileUploadResponse
  property_count: 2
  slug: autodesk-file-upload-response
- name: FileUploadResponse
  property_count: 2
  slug: autodesk-fileuploadresponse
- name: FolderContentsResponse
  property_count: 3
  slug: autodesk-folder-contents-response
- name: FolderPayload
  property_count: 2
  slug: autodesk-folder-payload
- name: FolderResponse
  property_count: 2
  slug: autodesk-folder-response
- name: Folder
  property_count: 3
  slug: autodesk-folder
- name: FolderContentsResponse
  property_count: 3
  slug: autodesk-foldercontentsresponse
- name: FolderResponse
  property_count: 2
  slug: autodesk-folderresponse
- name: FoldersResponse
  property_count: 2
  slug: autodesk-folders-response
- name: FoldersResponse
  property_count: 2
  slug: autodesk-foldersresponse
- name: FormPatchPayload
  property_count: 9
  slug: autodesk-form-patch-payload
- name: FormPayload
  property_count: 9
  slug: autodesk-form-payload
- name: Form
  property_count: 23
  slug: autodesk-form
- name: FormV2
  property_count: 26
  slug: autodesk-form-v2
- name: FormatsResponse
  property_count: 1
  slug: autodesk-formats-response
- name: FormatsResponse
  property_count: 1
  slug: autodesk-formatsresponse
- name: Graph
  property_count: 8
  slug: autodesk-graph
- name: GraphsResponse
  property_count: 2
  slug: autodesk-graphs-response
- name: GraphsResponse
  property_count: 2
  slug: autodesk-graphsresponse
- name: Group_2
  property_count: 3
  slug: autodesk-group-2
- name: Group
  property_count: 3
  slug: autodesk-group
- name: GroupsResponse_2
  property_count: 1
  slug: autodesk-groups-response-2
- name: GroupsResponse
  property_count: 1
  slug: autodesk-groups-response
- name: GroupsResponse
  property_count: 1
  slug: autodesk-groupsresponse
- name: HookDetails
  property_count: 19
  slug: autodesk-hook-details
- name: HookPayload
  property_count: 10
  slug: autodesk-hook-payload
- name: Hook
  property_count: 14
  slug: autodesk-hook
- name: HooksPage
  property_count: 2
  slug: autodesk-hooks-page
- name: HooksResponse
  property_count: 2
  slug: autodesk-hooks-response
- name: HooksResponse
  property_count: 2
  slug: autodesk-hooksresponse
- name: HubResponse
  property_count: 2
  slug: autodesk-hub-response
- name: Hub
  property_count: 5
  slug: autodesk-hub
- name: Autodesk Hub
  property_count: 5
  slug: autodesk-hub
- name: HubResponse
  property_count: 2
  slug: autodesk-hubresponse
- name: HubsResponse
  property_count: 2
  slug: autodesk-hubs-response
- name: HubsResponse
  property_count: 2
  slug: autodesk-hubsresponse
- name: IndustryRolesResponse
  property_count: 1
  slug: autodesk-industry-roles-response
- name: IndustryRolesResponse
  property_count: 1
  slug: autodesk-industryrolesresponse
- name: Introspect Token Response
  property_count: 5
  slug: autodesk-introspect-token
- name: IntrospectionResponse
  property_count: 5
  slug: autodesk-introspection-response
- name: IntrospectionResponse
  property_count: 5
  slug: autodesk-introspectionresponse
- name: issue_payload
  property_count: 18
  slug: autodesk-issue-payload
- name: Issue
  property_count: 3
  slug: autodesk-issue
- name: types_page
  property_count: 2
  slug: autodesk-issue-types-page
- name: Autodesk Construction Issue
  property_count: 3
  slug: autodesk-issue
- name: IssueResponse
  property_count: 1
  slug: autodesk-issueresponse
- name: IssuesResponse
  property_count: 2
  slug: autodesk-issuesresponse
- name: IssueTypesResponse
  property_count: 1
  slug: autodesk-issuetypesresponse
- name: ItemPayload
  property_count: 4
  slug: autodesk-item-payload
- name: ItemResponse
  property_count: 2
  slug: autodesk-item-response
- name: Item
  property_count: 4
  slug: autodesk-item
- name: Autodesk Item
  property_count: 4
  slug: autodesk-item
- name: ItemResponse
  property_count: 2
  slug: autodesk-itemresponse
- name: JobPayload
  property_count: 2
  slug: autodesk-job-payload
- name: JobResponse
  property_count: 3
  slug: autodesk-job-response
- name: JobResult
  property_count: 3
  slug: autodesk-job-result
- name: Job
  property_count: 9
  slug: autodesk-job
- name: JobPayload
  property_count: 2
  slug: autodesk-jobpayload
- name: JobResponse
  property_count: 3
  slug: autodesk-jobresponse
- name: JobResult
  property_count: 3
  slug: autodesk-jobresult
- name: JobsResponse
  property_count: 2
  slug: autodesk-jobs-response
- name: JobsResponse
  property_count: 2
  slug: autodesk-jobsresponse
- name: JsonApiVersion
  property_count: 1
  slug: autodesk-jsonapiversion
- name: JWKSResponse
  property_count: 1
  slug: autodesk-jwksresponse
- name: Manifest
  property_count: 8
  slug: autodesk-manifest
- name: MetadataResponse
  property_count: 1
  slug: autodesk-metadata-response
- name: MetadataResponse
  property_count: 1
  slug: autodesk-metadataresponse
- name: ModelViews
  property_count: 1
  slug: autodesk-model-views
- name: ModelsResponse
  property_count: 1
  slug: autodesk-models-response
- name: ModelsResponse
  property_count: 1
  slug: autodesk-modelsresponse
- name: ModifyFolderPayload
  property_count: 2
  slug: autodesk-modify-folder-payload
- name: ModifyHookPayload
  property_count: 6
  slug: autodesk-modify-hook-payload
- name: MutateRequest
  property_count: 1
  slug: autodesk-mutate-request
- name: MutateRequest
  property_count: 1
  slug: autodesk-mutaterequest
- name: ObjectDetail
  property_count: 7
  slug: autodesk-object-detail
- name: ObjectDetails
  property_count: 7
  slug: autodesk-object-details
- name: ObjectFullDetails
  property_count: 12
  slug: autodesk-object-full-details
- name: ObjectTreeResponse
  property_count: 1
  slug: autodesk-object-tree-response
- name: ObjectTree
  property_count: 1
  slug: autodesk-object-tree
- name: ObjectDetail
  property_count: 7
  slug: autodesk-objectdetail
- name: ObjectNode
  property_count: 3
  slug: autodesk-objectnode
- name: ObjectsResponse
  property_count: 2
  slug: autodesk-objects-response
- name: ObjectsResponse
  property_count: 2
  slug: autodesk-objectsresponse
- name: ObjectTreeResponse
  property_count: 1
  slug: autodesk-objecttreeresponse
- name: OIDC Specification Response
  property_count: 13
  slug: autodesk-oidc-spec
- name: PagedActivities
  property_count: 2
  slug: autodesk-paged-activities
- name: PagedAliases
  property_count: 2
  slug: autodesk-paged-aliases
- name: PagedAppBundles
  property_count: 2
  slug: autodesk-paged-app-bundles
- name: PagedEngines
  property_count: 2
  slug: autodesk-paged-engines
- name: PagedVersions
  property_count: 2
  slug: autodesk-paged-versions
- name: PagedActivities
  property_count: 2
  slug: autodesk-pagedactivities
- name: PagedAliases
  property_count: 2
  slug: autodesk-pagedaliases
- name: PagedAppBundles
  property_count: 2
  slug: autodesk-pagedappbundles
- name: PagedEngines
  property_count: 2
  slug: autodesk-pagedengines
- name: PagedVersions
  property_count: 2
  slug: autodesk-pagedversions
- name: Pagination
  property_count: 3
  slug: autodesk-pagination
- name: PaginationLinks
  property_count: 4
  slug: autodesk-paginationlinks
- name: ParameterDefinition
  property_count: 13
  slug: autodesk-parameter-definition
- name: Parameter
  property_count: 6
  slug: autodesk-parameter
- name: ParameterDefinition
  property_count: 13
  slug: autodesk-parameterdefinition
- name: ParametersResponse
  property_count: 2
  slug: autodesk-parameters-response
- name: ParametersResponse
  property_count: 2
  slug: autodesk-parametersresponse
- name: PatchItemRequest
  property_count: 2
  slug: autodesk-patch-item-request
- name: PatchItemRequest
  property_count: 2
  slug: autodesk-patchitemrequest
- name: PhotoscenePropertiesResponse
  property_count: 1
  slug: autodesk-photoscene-properties-response
- name: PhotosceneResponse
  property_count: 1
  slug: autodesk-photoscene-response
- name: PhotoscenePropertiesResponse
  property_count: 1
  slug: autodesk-photoscenepropertiesresponse
- name: PhotosceneResponse
  property_count: 1
  slug: autodesk-photosceneresponse
- name: ProgressResponse
  property_count: 1
  slug: autodesk-progress-response
- name: ProgressResponse
  property_count: 1
  slug: autodesk-progressresponse
- name: ProjectPatch
  property_count: 22
  slug: autodesk-project-patch
- name: ProjectPayload
  property_count: 27
  slug: autodesk-project-payload
- name: Project
  property_count: 23
  slug: autodesk-project
- name: ProjectUserResponse
  property_count: 28
  slug: autodesk-project-user-details
- name: ProjectUser
  property_count: 13
  slug: autodesk-project-user
- name: ProjectUsersResponse
  property_count: 2
  slug: autodesk-project-users-response
- name: Autodesk Project
  property_count: 4
  slug: autodesk-project
- name: ProjectResponse
  property_count: 2
  slug: autodesk-projectresponse
- name: ProjectsResponse_2
  property_count: 3
  slug: autodesk-projects-response-2
- name: ProjectsResponse
  property_count: 2
  slug: autodesk-projects-response
- name: ProjectsResponse
  property_count: 2
  slug: autodesk-projectsresponse
- name: ProjectUser
  property_count: 13
  slug: autodesk-projectuser
- name: ProjectUsersResponse
  property_count: 2
  slug: autodesk-projectusersresponse
- name: PropertiesQuery
  property_count: 3
  slug: autodesk-properties-query
- name: PropertiesResponse
  property_count: 1
  slug: autodesk-properties-response
- name: PropertiesQuery
  property_count: 3
  slug: autodesk-propertiesquery
- name: PropertiesResponse
  property_count: 1
  slug: autodesk-propertiesresponse
- name: PropsRequest
  property_count: 2
  slug: autodesk-props-request
- name: PropsResponse
  property_count: 1
  slug: autodesk-props-response
- name: PropsRequest
  property_count: 2
  slug: autodesk-propsrequest
- name: PropsResponse
  property_count: 1
  slug: autodesk-propsresponse
- name: PushTimeseriesRequest
  property_count: 1
  slug: autodesk-push-timeseries-request
- name: PushTimeseriesRequest
  property_count: 1
  slug: autodesk-pushtimeseriesrequest
- name: Record
  property_count: 11
  slug: autodesk-record
- name: RecordsResponse
  property_count: 2
  slug: autodesk-records-response
- name: RecordsResponse
  property_count: 2
  slug: autodesk-recordsresponse
- name: ResultResponse
  property_count: 1
  slug: autodesk-result-response
- name: Result
  property_count: 1
  slug: autodesk-result
- name: ResultResponse
  property_count: 1
  slug: autodesk-resultresponse
- name: RfisResponse
  property_count: 2
  slug: autodesk-rfis-response
- name: RfisResponse
  property_count: 2
  slug: autodesk-rfisresponse
- name: root-cause-categories-page
  property_count: 2
  slug: autodesk-root-cause-categories-page
- name: ScanRequest
  property_count: 4
  slug: autodesk-scan-request
- name: ScanResponse
  property_count: 2
  slug: autodesk-scan-response
- name: ScanRequest
  property_count: 4
  slug: autodesk-scanrequest
- name: ScanResponse
  property_count: 2
  slug: autodesk-scanresponse
- name: SchemaResponse
  property_count: 1
  slug: autodesk-schema-response
- name: SchemaResponse
  property_count: 1
  slug: autodesk-schemaresponse
- name: Scope
  property_count: 0
  slug: autodesk-scope
- name: Scopes
  property_count: 0
  slug: autodesk-scopes
- name: SectionDetail
  property_count: 4
  slug: autodesk-section-detail
- name: Service Account Details
  property_count: 7
  slug: autodesk-service-account-details
- name: Service Account
  property_count: 2
  slug: autodesk-service-account
- name: ServiceLimits
  property_count: 2
  slug: autodesk-service-limits
- name: ServiceLimits
  property_count: 2
  slug: autodesk-servicelimits
- name: SignedResource
  property_count: 4
  slug: autodesk-signed-resource
- name: SignedS3Download
  property_count: 6
  slug: autodesk-signed-s3-download
- name: SignedS3Upload
  property_count: 4
  slug: autodesk-signed-s3-upload
- name: SignedUrlResponse
  property_count: 2
  slug: autodesk-signed-url-response
- name: SignedUrlResponse
  property_count: 2
  slug: autodesk-signedurlresponse
- name: SpecificPropertiesPayload
  property_count: 4
  slug: autodesk-specific-properties-payload
- name: SpecifyReferencesPayload
  property_count: 4
  slug: autodesk-specify-references-payload
- name: SpecsResponse
  property_count: 1
  slug: autodesk-specs-response
- name: SpecsResponse
  property_count: 1
  slug: autodesk-specsresponse
- name: StreamsResponse
  property_count: 1
  slug: autodesk-streams-response
- name: StreamsResponse
  property_count: 1
  slug: autodesk-streamsresponse
- name: SystemsResponse
  property_count: 1
  slug: autodesk-systems-response
- name: SystemsResponse
  property_count: 1
  slug: autodesk-systemsresponse
- name: Authorization Code Grant Response
  property_count: 6
  slug: autodesk-three-legged-token
- name: TimeseriesResponse
  property_count: 3
  slug: autodesk-timeseries-response
- name: TimeseriesResponse
  property_count: 3
  slug: autodesk-timeseriesresponse
- name: TokenPayload
  property_count: 1
  slug: autodesk-token-payload
- name: TokenResponse
  property_count: 5
  slug: autodesk-token-response
- name: Token
  property_count: 2
  slug: autodesk-token
- name: TokenResponse
  property_count: 5
  slug: autodesk-tokenresponse
- name: TransferBucketOwnershipPayload
  property_count: 2
  slug: autodesk-transfer-bucket-ownership-payload
- name: Twin
  property_count: 4
  slug: autodesk-twin
- name: TwinsResponse
  property_count: 1
  slug: autodesk-twins-response
- name: TwinsResponse
  property_count: 1
  slug: autodesk-twinsresponse
- name: Client Credentials Grant Response
  property_count: 4
  slug: autodesk-two-legged-token
- name: UnitsResponse
  property_count: 1
  slug: autodesk-units-response
- name: UnitsResponse
  property_count: 1
  slug: autodesk-unitsresponse
- name: UpdateCollectionRequest
  property_count: 2
  slug: autodesk-update-collection-request
- name: UpdateHookPayload
  property_count: 5
  slug: autodesk-update-hook-payload
- name: UpdateParameterRequest
  property_count: 4
  slug: autodesk-update-parameter-request
- name: UpdateProjectRequest
  property_count: 10
  slug: autodesk-update-project-request
- name: UpdateProjectUserRequest
  property_count: 3
  slug: autodesk-update-project-user-request
- name: UpdateCollectionRequest
  property_count: 2
  slug: autodesk-updatecollectionrequest
- name: UpdateHookPayload
  property_count: 5
  slug: autodesk-updatehookpayload
- name: UpdateIssueRequest
  property_count: 1
  slug: autodesk-updateissuerequest
- name: UpdateParameterRequest
  property_count: 4
  slug: autodesk-updateparameterrequest
- name: UpdateProjectRequest
  property_count: 10
  slug: autodesk-updateprojectrequest
- name: UpdateProjectUserRequest
  property_count: 3
  slug: autodesk-updateprojectuserrequest
- name: UserInfo Response
  property_count: 33
  slug: autodesk-user-info
- name: UserProfile
  property_count: 8
  slug: autodesk-user-profile
- name: UserProjectsPage
  property_count: 2
  slug: autodesk-user-projects-page
- name: User
  property_count: 5
  slug: autodesk-user
- name: UserProfile
  property_count: 8
  slug: autodesk-userprofile
- name: VersionPayload
  property_count: 3
  slug: autodesk-version-payload
- name: Version
  property_count: 3
  slug: autodesk-version
- name: Autodesk Version
  property_count: 4
  slug: autodesk-version
- name: VersionResponse
  property_count: 2
  slug: autodesk-versionresponse
- name: VersionsResponse
  property_count: 3
  slug: autodesk-versions-response
- name: VersionsResponse
  property_count: 3
  slug: autodesk-versionsresponse
- name: Weather
  property_count: 7
  slug: autodesk-weather
- name: Autodesk Webhook Event
  property_count: 4
  slug: autodesk-webhook-event
- name: WorkItemPayload
  property_count: 3
  slug: autodesk-work-item-payload
- name: WorkItemStatus
  property_count: 5
  slug: autodesk-work-item-status
- name: WorkItemArgument
  property_count: 6
  slug: autodesk-workitemargument
- name: WorkItemPayload
  property_count: 3
  slug: autodesk-workitempayload
- name: WorkItemStatus
  property_count: 5
  slug: autodesk-workitemstatus
- name: XAdsJobStatus
  property_count: 0
  slug: autodesk-xads-job-status
- name: XAdsRole
  property_count: 0
  slug: autodesk-xads-role
json_structures:
- name: Autodesk Structure
  property_count: 0
  slug: autodesk-structure
jsonld:
- class_count: 26
  name: Autodesk Context
  property_count: 34
  slug: autodesk-context
layout: provider
mcp_servers:
- description: 'Autodesk documents a family of official MCP servers in its Autodesk MCP Server Help (help.autodesk.com/view/ADSKMCP). Two are Autodesk-hosted remote endpoints with documented URLs: Autodesk Product He'
  name: Autodesk MCP servers
  slug: autodesk-mcp-servers
modified: '2026-11-11'
name: Autodesk
nav: Providers
network: true
overview: 'Autodesk publishes 21 API contracts, indexed on the [APIs.io](https://apis.io/) network as 91 APIs, including Activities API, Admin API, Authorization API, and 88 more. Tagged areas include Digital Twin, Autodesk, Fortune 1000, 3D Modeling, and Architecture.


  The Autodesk catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Autodesk''s developer surface includes authentication, developer portal, engineering blog, support, getting-started guide, documentation, pricing, and 87 more developer resources.'
plans:
- name: Autodesk Plans Pricing
  plan_count: 3
  slug: autodesk-plans-pricing
press:
- date: ''
  title: AI and the Design and Make Platform take the main stage ...
  url: https://www.prnewswire.com/news-releases/ai-and-the-design-and-make-platform-take-the-main-stage-at-autodesk-university-301985696.html
- date: ''
  title: Introducing Autodesk AI for Design and Make - ADSK News
  url: https://adsknews.autodesk.com/en/pressrelease/introducing-autodesk-ai/
- date: ''
  title: Autodesk AI Keynote | Autodesk University
  url: https://www.autodesk.com/autodesk-university/class/Autodesk-AI-Keynote-2025
- date: ''
  title: Autodesk acquires Wonder Dynamics, offering cloud-based AI ...
  url: https://investors.autodesk.com/news-releases/news-release-details/autodesk-acquires-wonder-dynamics-offering-cloud-based-ai
- date: ''
  title: Home - ADSK News - Autodesk
  url: https://adsknews.autodesk.com/en/?newsfeed_page=14
random_paper: 24
rate_limits:
- limit_count: 5
  name: Autodesk Authentication Rate Limits
  slug: autodesk-authentication-rate-limits
- limit_count: 1
  name: Autodesk Automation Rate Limits
  slug: autodesk-automation-rate-limits
- limit_count: 6
  name: Autodesk Model Derivative Rate Limits
  slug: autodesk-model-derivative-rate-limits
- limit_count: 44
  name: Autodesk Rate Limits
  slug: autodesk-rate-limits
- limit_count: 11
  name: Autodesk Webhooks Rate Limits
  slug: autodesk-webhooks-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Autodesk — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 4
  slug: autodesk-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Autodesk — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: autodesk-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Autodesk API Rules
  rule_count: 61
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 19
  slug: autodesk-rules
scopes:
- name: Autodesk Scopes
  scope_count: 15
  slug: autodesk-scopes
  summary_line: 15 scopes · authorizationCode/clientCredentials
score:
  band: exemplar
  composite: 79.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 71.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 79.14
  coverage:
    artifact_dirs: 50
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 80.2
    developer_ergonomics: 72.7
    discoverability: 80.0
    operational_transparency: 90.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 79.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 50.0
      total: 72
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/autodesk/autodesk-2026-07-25T201825.png
security:
- kind: authentication
  name: Autodesk Authentication
  slug: autodesk-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Autodesk Domain Security
  slug: autodesk-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Autodesk Vulnerability Disclosure
  slug: autodesk-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Autodesk Trust Center
  slug: autodesk-trust-center
  summary_line: SOC 2, SOC 3, ISO 27001, ISO 27701, ISO 27017, ISO 27018, ISO 42001
skill_count: 5
skills:
- name: acad-arx-wizard
  slug: acad-arx-wizard
- name: acad-cuix-builder
  slug: acad-cuix-builder
- name: acad-dotnet
  slug: acad-dotnet
- name: aps-docs-portal
  slug: aps-docs-portal
- name: aps-mcp-server-gen
  slug: aps-mcp-server-gen
slug: autodesk
tags:
- Digital Twin
- Autodesk
- Fortune 1000
- 3D Modeling
- Architecture
- BIM
- CAD
- Construction
- Design
- Engineering
- Manufacturing
- Media and Entertainment
- Sustainability
use_cases:
- description: Building web applications that display BIM and CAD models using the Viewer SDK with custom extensions, toolbars, and interactive features.
  name: Custom Viewer Applications
- description: Automating construction project workflows through ACC APIs for issues, RFIs, submittals, and cost management with ERP and MES integrations.
  name: Construction Project Automation
- description: Building facility digital twin applications connecting BIM data with live IoT sensor streams, maintenance systems, and energy monitoring.
  name: Digital Twin Development
- description: Automating batch generation of drawings, BOMs, and reports from design models using Design Automation API cloud engines at enterprise scale.
  name: Design Batch Processing
- description: Extracting and analyzing design element data, model properties, and project metrics using AEC Data Model GraphQL API for reporting.
  name: AEC Data Analytics
website: https://www.autodesk.com
---
