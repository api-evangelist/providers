---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    dry_run_mode: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 76
  human_in_the_loop: 3
  name: Cancer.gov Agentic Access
  operation_count: 231
  slug: cancer-gov-agentic-access
  summary_line: 231 operations · 76 acting · 3 human-in-the-loop
api_count: 17
apis:
- description: RESTful API that lets developers build applications, search tools, and digital platforms over NCI-supported cancer clinical trials data sourced from NCI's Clinical Trials Reporting Program (CTRP). The
  name: NCI Clinical Trials Search API
  slug: clinical-trials-api
- description: 'The external-facing REST interface for the NCI Genomic Data Commons. Drives the GDC Data Portal and GDC Submission Portal and is open for programmatic access. Provides query, download, and submission '
  name: NCI Genomic Data Commons (GDC) API
  slug: gdc-api
- description: A suite of syndicated content channels — RSS feeds, the NCI Dictionary Widget, and syndicated publication content — that partner sites and health platforms can embed to deliver authoritative cancer co
  name: NCI Content Syndication Services
  slug: syndication-services
- baseURL: https://clinicaltrialsapi.cancer.gov/api/v2
  baseurl_source: declared
  description: The Diseases API from Cancer.gov — 1 operation(s) for diseases.
  name: Cancer.gov Diseases API
  phrasing_intents:
  - id: getDiseases
    intent: Search cancer diseases
    question: Can I search cancer diseases by name?
  phrasing_ops: 1
  slug: cancer-gov-diseases-api
- baseURL: https://clinicaltrialsapi.cancer.gov/api/v2
  baseurl_source: declared
  description: The Interventions API from Cancer.gov — 1 operation(s) for interventions.
  name: Cancer.gov Interventions API
  phrasing_intents:
  - id: getInterventions
    intent: Search cancer interventions
    question: What cancer treatments are being studied in clinical trials?
  phrasing_ops: 1
  slug: cancer-gov-interventions-api
- baseURL: https://clinicaltrialsapi.cancer.gov/api/v2
  baseurl_source: declared
  description: The Terms API from Cancer.gov — 1 operation(s) for terms.
  name: Cancer.gov Terms API
  phrasing_intents:
  - id: Terms_GetById
    intent: Look up a glossary term by ID
    question: How do I get the definition of a cancer term when I know its ID?
  - id: Terms_GetByName
    intent: Look up a glossary term by its URL name
    question: How do I find a genetics term when I have its pretty URL name?
  - id: Terms_GetAll
    intent: List glossary terms for an audience and language
    question: What terms are in the cancer glossary for patients in Spanish?
  - id: Terms_Search
    intent: Search glossary terms by keyword
    question: How do I find cancer terms that mention a word like 'mutation'?
  - id: Terms_Expand
    intent: List glossary terms starting with a letter
    question: Which cancer terms start with the letter C?
  - id: Terms_GetCount
    intent: Count glossary terms for an audience and language
    question: How many terms are in the patient glossary?
  - id: getTerms
    intent: Search controlled vocabulary terms
    question: How do I search the controlled vocabulary for a term like 'tumor'?
  phrasing_ops: 7
  slug: cancer-gov-terms-api
- baseURL: https://clinicaltrialsapi.cancer.gov/api/v2
  baseurl_source: declared
  description: The Trials API from Cancer.gov — 2 operation(s) for trials.
  name: Cancer.gov Trials API
  phrasing_intents:
  - id: getTrials
    intent: Search clinical trials by keyword
    question: How do I find cancer trials that match a keyword?
  - id: postTrials
    intent: Search trials with a full query body
    question: How do I search trials with eligibility filters in a JSON body?
  - id: getTrialsById
    intent: Get a single clinical trial
    question: How do I look up one trial by its NCI ID?
  phrasing_ops: 3
  slug: cancer-gov-trials-api
- baseURL: https://clinicaltrialsapi.cancer.gov/api/v2
  baseurl_source: declared
  description: The Application version endpoint API from Cancer.gov — 1 operation(s) for application version endpoint.
  name: Cancer.gov Application version endpoint API
  phrasing_intents:
  - id: getApplicationVersion
    intent: Get the application version
    question: Which version of the EVS application is running?
  phrasing_ops: 1
  slug: cancer-gov-application-version-endpoint-api
- baseURL: https://clinicaltrialsapi.cancer.gov/api/v2
  baseurl_source: declared
  description: The asset-details-controller API from Cancer.gov — 1 operation(s) for asset-details-controller.
  name: Cancer.gov Asset Details Controller API
  phrasing_intents:
  - id: savePredictionAccessGroups
    intent: Save access groups for a prediction collection
    question: How do I save which groups can access a prediction collection?
  phrasing_ops: 1
  slug: cancer-gov-asset-details-controller-api
- baseURL: https://clinicaltrialsapi.cancer.gov/api/v2
  baseurl_source: declared
  description: The Autosuggest API from Cancer.gov — 4 operation(s) for autosuggest.
  name: Cancer.gov Autosuggest API
  phrasing_intents:
  - id: Autosuggest_GetSuggestions
    intent: Suggest drug dictionary terms
    question: What drug terms match a partial name in the cancer drug dictionary?
  - id: Autosuggest_GetStatus
    intent: Check the autosuggest service status
    question: Is the autosuggest service up and responding?
  - id: getAutosuggestByDictionaryByAudienceByLanguageBySearchText
    intent: Suggest terms from a dictionary for an audience
    question: Can I get Spanish drug term suggestions for a patient audience?
  - id: Autosuggest_Get
    intent: Suggest search terms for a site collection
    question: What search terms would help a user find pages on the cancer.gov site?
  phrasing_ops: 4
  slug: cancer-gov-autosuggest-api
- baseURL: https://clinicaltrialsapi.cancer.gov/api/v2
  baseurl_source: declared
  description: The Concept endpoints API from Cancer.gov — 21 operation(s) for concept endpoints.
  name: Cancer.gov Concept endpoints API
  phrasing_intents:
  - id: getConcepts
    intent: Get several concepts from a terminology
    question: How do I fetch a batch of concepts by code list in a terminology?
  - id: getConcept
    intent: Get one concept by code
    question: What does a single concept code mean in a terminology?
  - id: getSubtree
    intent: Get the full path from root to a concept
    question: How do I see the whole hierarchy path from the root to a concept?
  - id: getSubtreeChildren
    intent: Get a concept's children
    question: Which child concepts sit directly under a concept?
  - id: getRoles_1
    intent: Get roles for a concept
    question: What roles are defined for a concept in a terminology?
  - id: getPathsToRoot
    intent: Get paths from a concept to its root
    question: How do I trace a concept back up to the root of its hierarchy?
  - id: getPathsToAncestor
    intent: Get paths from a concept to an ancestor
    question: How do I find the path between a concept and one of its ancestors?
  - id: getPathsFromRoot
    intent: Get the path from a concept's root
    question: How do I see the hierarchy path from the root to a concept in NCIT?
  phrasing_ops: 21
  slug: cancer-gov-concept-endpoints-api
- baseURL: https://clinicaltrialsapi.cancer.gov/api/v2
  baseurl_source: declared
  description: The delete-collection-controller API from Cancer.gov — 1 operation(s) for delete-collection-controller.
  name: Cancer.gov Delete Collection Controller API
  phrasing_intents:
  - id: deletCollection
    intent: Delete a collection
    question: How do I delete a collection from MoDaC?
  phrasing_ops: 1
  slug: cancer-gov-delete-collection-controller-api
- baseURL: https://clinicaltrialsapi.cancer.gov/api/v2
  baseurl_source: declared
  description: The delete-data-file-controller API from Cancer.gov — 1 operation(s) for delete-data-file-controller.
  name: Cancer.gov Delete Data File Controller API
  phrasing_intents:
  - id: deleteObject
    intent: Delete a data file
    question: How do I permanently delete a data file from the repository?
  phrasing_ops: 1
  slug: cancer-gov-delete-data-file-controller-api
- baseURL: https://clinicaltrialsapi.cancer.gov/api/v2
  baseurl_source: declared
  description: The delete-predictions-controller API from Cancer.gov — 1 operation(s) for delete-predictions-controller.
  name: Cancer.gov Delete Predictions Controller API
  phrasing_intents:
  - id: deletePredictions
    intent: Delete predictions
    question: How do I delete predictions from a collection?
  phrasing_ops: 1
  slug: cancer-gov-delete-predictions-controller-api
- baseURL: https://api.seer.cancer.gov
  baseurl_source: contract
  description: Hematopoietic, lymphoid neoplasms and solid tumor diseases
  name: Cancer.gov Disease API
  phrasing_intents:
  - id: updateDisease
    intent: Update a disease entry
    question: How do I change the definition or treatment text of a disease?
  - id: resetDisease
    intent: Reset a disease entry to its original state
    question: How do I revert a disease entry to its original state?
  - id: unhideDisease
    intent: Unhide a hidden disease item
    question: How do I bring back a disease item I hid?
  - id: publishDisease
    intent: Publish disease changes to production
    question: How do I publish my disease changes into production?
  - id: hideDisease
    intent: Hide a disease item
    question: How do I hide a disease item from production?
  - id: createDisease
    intent: Create a new disease entry
    question: How do I add a new cancer disease to the database?
  - id: createBetaVersion_2
    intent: Create a new beta disease database
    question: How do I create a beta copy of the disease database?
  - id: getReportability
    intent: Find when a disease is reportable
    question: When is a given disease reportable?
  phrasing_ops: 21
  slug: cancer-gov-disease-api
- baseURL: https://clinicaltrialsapi.cancer.gov/api/v2
  baseurl_source: declared
  description: The doe-collection-controller API from Cancer.gov — 1 operation(s) for doe-collection-controller.
  name: Cancer.gov Doe Collection Controller API
  phrasing_intents:
  - id: updateCollection
    intent: Update a data collection
    question: How do I change the metadata of a data collection?
  phrasing_ops: 1
  slug: cancer-gov-doe-collection-controller-api
- baseURL: https://clinicaltrialsapi.cancer.gov/api/v2
  baseurl_source: declared
  description: The doe-create-bulk-datafile-controller API from Cancer.gov — 1 operation(s) for doe-create-bulk-datafile-controller.
  name: Cancer.gov Doe Create Bulk Datafile Controller API
  phrasing_intents:
  - id: createDatafile
    intent: Create a bulk datafile upload
    question: How do I upload a large batch of datafiles to MoDaC?
  phrasing_ops: 1
  slug: cancer-gov-doe-create-bulk-datafile-controller-api
- baseURL: https://clinicaltrialsapi.cancer.gov/api/v2
  baseurl_source: declared
  description: The doe-create-collection-controller API from Cancer.gov — 1 operation(s) for doe-create-collection-controller.
  name: Cancer.gov Doe Create Collection Controller API
  phrasing_intents:
  - id: createCollection
    intent: Create a collection
    question: How do I create a new collection in MoDaC?
  phrasing_ops: 1
  slug: cancer-gov-doe-create-collection-controller-api
- baseURL: https://clinicaltrialsapi.cancer.gov/api/v2
  baseurl_source: declared
  description: The doe-create-datafile-controller API from Cancer.gov — 1 operation(s) for doe-create-datafile-controller.
  name: Cancer.gov Doe Create Datafile Controller API
  phrasing_intents:
  - id: createDatafile_1
    intent: Add a data file to the repository
    question: How do I add a new data file to the MoDaC repository?
  phrasing_ops: 1
  slug: cancer-gov-doe-create-datafile-controller-api
- baseURL: https://clinicaltrialsapi.cancer.gov/api/v2
  baseurl_source: declared
  description: The doe-download-controller API from Cancer.gov — 1 operation(s) for doe-download-controller.
  name: Cancer.gov Doe Download Controller API
  phrasing_intents:
  - id: download_2
    intent: Download files from a data endpoint
    question: How do I download files from a MoDaC data endpoint?
  phrasing_ops: 1
  slug: cancer-gov-doe-download-controller-api
- baseURL: https://clinicaltrialsapi.cancer.gov/api/v2
  baseurl_source: declared
  description: The doe-download-files-controller API from Cancer.gov — 1 operation(s) for doe-download-files-controller.
  name: Cancer.gov Doe Download Files Controller API
  phrasing_intents:
  - id: download_1
    intent: Download files from a storage endpoint
    question: How do I download files from a S3 bucket using MoDaC?
  phrasing_ops: 1
  slug: cancer-gov-doe-download-files-controller-api
- baseURL: https://clinicaltrialsapi.cancer.gov/api/v2
  baseurl_source: declared
  description: The doe-retry-download-task-controller API from Cancer.gov — 1 operation(s) for doe-retry-download-task-controller.
  name: Cancer.gov Doe Retry Download Task Controller API
  phrasing_intents:
  - id: retryDownload
    intent: Retry a failed download task
    question: How do I restart a download task that failed?
  phrasing_ops: 1
  slug: cancer-gov-doe-retry-download-task-controller-api
- baseURL: https://clinicaltrialsapi.cancer.gov/api/v2
  baseurl_source: declared
  description: The doe-retry-uploadtask-controller API from Cancer.gov — 1 operation(s) for doe-retry-uploadtask-controller.
  name: Cancer.gov Doe Retry Uploadtask Controller API
  phrasing_intents:
  - id: retryUpload
    intent: Retry a failed upload task
    question: How do I retry an upload task that failed?
  phrasing_ops: 1
  slug: cancer-gov-doe-retry-uploadtask-controller-api
- baseURL: https://clinicaltrialsapi.cancer.gov/api/v2
  baseurl_source: declared
  description: The doe-sync-download-controller API from Cancer.gov — 1 operation(s) for doe-sync-download-controller.
  name: Cancer.gov Doe Sync Download Controller API
  phrasing_intents:
  - id: download
    intent: Download data from a data endpoint
    question: How do I download data from a MoDaC data endpoint?
  phrasing_ops: 1
  slug: cancer-gov-doe-sync-download-controller-api
- baseURL: https://clinicaltrialsapi.cancer.gov/api/v2
  baseurl_source: declared
  description: The Drugs API from Cancer.gov — 6 operation(s) for drugs.
  name: Cancer.gov Drugs API
  phrasing_intents:
  - id: Drugs_Expand
    intent: List drug dictionary entries by first letter
    question: Which drug dictionary entries start with a given letter?
  - id: Drugs_GetAll
    intent: List all drug dictionary entries
    question: What drugs are in the dictionary with no search?
  - id: Drugs_GetById
    intent: Get a drug definition by ID
    question: What does the dictionary say about a drug when I have its ID?
  - id: Drugs_GetByName
    intent: Get a drug dictionary entry by URL name
    question: Can I look up a drug by its pretty URL name?
  - id: Drugs_Search
    intent: Search drug dictionary entries
    question: Which drugs match a search term in the dictionary?
  - id: Drugs_GetStatus
    intent: Check the drug dictionary system status
    question: Is the drug dictionary service up?
  phrasing_ops: 6
  slug: cancer-gov-drugs-api
- baseURL: https://api.seer.cancer.gov
  baseurl_source: contract
  description: A glossary of cancer-related terms
  name: Cancer.gov Glossary API
  phrasing_intents:
  - id: updateGlossaryItem
    intent: Update a glossary entry
    question: How do I change the definition of an existing glossary term?
  - id: resetGlossaryItem
    intent: Reset a glossary entry to its production state
    question: How do I wipe a glossary entry back to its production version?
  - id: unhideGlossaryItem
    intent: Unhide a glossary item
    question: How do I make a hidden glossary term visible again?
  - id: publishGlossaryItems
    intent: Publish glossary changes to production
    question: How do I publish glossary changes from development into production?
  - id: hideGlossaryItem
    intent: Hide a glossary item
    question: How do I hide a glossary term so it's no longer in production?
  - id: createGlossaryItem
    intent: Add a new glossary entry
    question: How do I add a new term to the glossary?
  - id: createBetaVersion_1
    intent: Create a new beta glossary version
    question: How do I create a beta copy of the glossary for testing?
  - id: match
    intent: Match text against the SEER glossary
    question: Which glossary definitions apply to a block of text I paste in?
  phrasing_ops: 16
  slug: cancer-gov-glossary-api
- baseURL: https://api.seer.cancer.gov
  baseurl_source: contract
  description: Healthcare Common Procedure Coding Systems (HCPCS) nomenclatures
  name: Cancer.gov Hcpcs API
  phrasing_intents:
  - id: getById
    intent: Look up a HCPCS procedure
    question: What does a given HCPCS code describe?
  - id: updateProcedure
    intent: Update a HCPCS procedure
    question: How do I correct the description of an existing HCPCS code?
  - id: deleteProcedure
    intent: Delete a HCPCS procedure
    question: How do I remove a discontinued procedure from the HCPCS list?
  - id: saveProcedure
    intent: Add a new HCPCS procedure
    question: How do I add a new drug or procedure to the HCPCS list?
  - id: getProcedures
    intent: Search HCPCS procedures
    question: Which HCPCS codes are in a particular category?
  phrasing_ops: 5
  slug: cancer-gov-hcpcs-api
- baseURL: https://clinicaltrialsapi.cancer.gov/api/v2
  baseurl_source: declared
  description: The History endpoints API from Cancer.gov — 2 operation(s) for history endpoints.
  name: Cancer.gov History endpoints API
  phrasing_intents:
  - id: getReplacements
    intent: Get suggested replacements for a retired code
    question: What should replace a retired code in a terminology?
  - id: getReplacementsFromList
    intent: Get suggested replacements for several retired codes
    question: Can I get replacement suggestions for a list of retired codes at once?
  phrasing_ops: 2
  slug: cancer-gov-history-endpoints-api
- baseURL: https://clinicaltrialsapi.cancer.gov/api/v2
  baseurl_source: declared
  description: The home-controller API from Cancer.gov — 1 operation(s) for home-controller.
  name: Cancer.gov Home Controller API
  phrasing_intents:
  - id: savePermissionsList
    intent: Save a permissions list for a collection
    question: How do I save a list of permissions for a collection?
  phrasing_ops: 1
  slug: cancer-gov-home-controller-api
- baseURL: https://clinicaltrialsapi.cancer.gov/api/v2
  baseurl_source: declared
  description: The Mapset endpoints API from Cancer.gov — 3 operation(s) for mapset endpoints.
  name: Cancer.gov Mapset endpoints API
  phrasing_intents:
  - id: getMapsets
    intent: List mapsets
    question: What mapsets are available for code mapping?
  - id: getMapsetByCode
    intent: Get a mapset by code
    question: How do I look up a mapset by its code?
  - id: getMapsetMappingsByCode
    intent: List mappings in a mapset
    question: Which codes map to a given term in a mapset?
  phrasing_ops: 3
  slug: cancer-gov-mapset-endpoints-api
- baseURL: https://clinicaltrialsapi.cancer.gov/api/v2
  baseurl_source: declared
  description: The Metadata endpoints API from Cancer.gov — 24 operation(s) for metadata endpoints.
  name: Cancer.gov Metadata endpoints API
  phrasing_intents:
  - id: getOverviewMetadata
    intent: Get a terminology's metadata overview
    question: What associations, properties and qualifiers does a terminology have?
  - id: getWelcomeText
    intent: Get a terminology's welcome text
    question: What welcome text is shown for a terminology?
  - id: getTermTypes
    intent: List a terminology's term types
    question: What types of terms exist in a terminology?
  - id: getSynonymTypes
    intent: List a terminology's synonym types
    question: What synonym types does a terminology support?
  - id: getSynonymType
    intent: Get one synonym type in a terminology
    question: What does a specific synonym type code mean in a terminology?
  - id: getSynonymSources
    intent: List a terminology's synonym sources
    question: Which sources provide synonyms in a terminology?
  - id: getSubsets_1
    intent: List a terminology's subsets (deprecated)
    question: What subsets exist in a terminology, like in the older subset endpoint?
  - id: getSubset_1
    intent: Get one subset in a terminology (deprecated)
    question: What does a specific subset code mean in a terminology, via the older endpoint?
  phrasing_ops: 24
  slug: cancer-gov-metadata-endpoints-api
- baseURL: https://api.seer.cancer.gov
  baseurl_source: contract
  description: Multiple Primary and Histology Coding Rules
  name: Cancer.gov Mph API
  phrasing_intents:
  - id: getMph
    intent: Compare two tumors for multiple primaries
    question: Are two tumors from different primaries or the same primary cancer?
  - id: getMphGroups
    intent: List MPH groups
    question: What MPH groups are available for multiple primary coding?
  - id: getMphGroupInfo
    intent: Get MPH group information
    question: What does a particular MPH group cover?
  phrasing_ops: 3
  slug: cancer-gov-mph-api
- baseURL: https://api.seer.cancer.gov
  baseurl_source: contract
  description: NAACCR Documentation
  name: Cancer.gov Naaccr API
  phrasing_intents:
  - id: getAllFieldNames
    intent: List NAACCR field names for a version
    question: What NAACCR item numbers and names exist for a record layout version?
  - id: getNaaccrFieldById
    intent: Get one NAACCR field by ID
    question: How do I look up a single NAACCR item by its XML ID or item number?
  - id: getVersions_1
    intent: List supported NAACCR record layout versions
    question: Which NAACCR record layout versions does the API support?
  phrasing_ops: 3
  slug: cancer-gov-naaccr-api
- baseURL: https://api.seer.cancer.gov
  baseurl_source: contract
  description: A searchable mirror of National Drug Codes (NDC)
  name: Cancer.gov Ndc API
  phrasing_intents:
  - id: getByNdcId
    intent: Look up a drug by NDC code
    question: What does a single NDC code return?
  - id: updateNdc
    intent: Update SEER drug information
    question: How do I add SEER-specific information to a drug?
  - id: getNdcProducts
    intent: Search drugs by name or category
    question: Which drugs match a name search?
  phrasing_ops: 3
  slug: cancer-gov-ndc-api
- baseURL: https://clinicaltrialsapi.cancer.gov/api/v2
  baseurl_source: declared
  description: The perform-inferencing-controller API from Cancer.gov — 2 operation(s) for perform-inferencing-controller.
  name: Cancer.gov Perform Inferencing Controller API
  phrasing_intents:
  - id: performInfer
    intent: Run inferencing on uploaded test files
    question: How do I run inferencing on my uploaded test files?
  - id: performModelAnalysis
    intent: Run model analysis on a model and dataset
    question: How do I run a model analysis on a model and its reference datasets?
  phrasing_ops: 2
  slug: cancer-gov-perform-inferencing-controller-api
- baseURL: https://api.seer.cancer.gov
  baseurl_source: contract
  description: Recode algorithms
  name: Cancer.gov Recode API
  phrasing_intents:
  - id: getSiteGroup
    intent: Get a site group recode for a cancer case
    question: What site group does a primary site, histology and behavior recode to under SEER?
  - id: getSiteRecodeAlgorithms
    intent: List supported site group recode algorithms
    question: Which site group recode algorithms are available?
  phrasing_ops: 2
  slug: cancer-gov-recode-api
- baseURL: https://clinicaltrialsapi.cancer.gov/api/v2
  baseurl_source: declared
  description: The release-notes-notifications-controller API from Cancer.gov — 1 operation(s) for release-notes-notifications-controller.
  name: Cancer.gov Release Notes Notifications Controller API
  phrasing_intents:
  - id: sendEmailUpdates
    intent: Subscribe an email to release notes
    question: How do I get email notifications when MoDaC release notes are published?
  phrasing_ops: 1
  slug: cancer-gov-release-notes-notifications-controller-api
- baseURL: https://clinicaltrialsapi.cancer.gov/api/v2
  baseurl_source: declared
  description: The Resource API from Cancer.gov — 1 operation(s) for resource.
  name: Cancer.gov Resource API
  phrasing_intents:
  - id: Resource_GetById
    intent: Get a research resource
    question: How do I look up a resource by its identifier?
  phrasing_ops: 1
  slug: cancer-gov-resource-api
- baseURL: https://clinicaltrialsapi.cancer.gov/api/v2
  baseurl_source: declared
  description: The Resources API from Cancer.gov — 1 operation(s) for resources.
  name: Cancer.gov Resources API
  phrasing_intents:
  - id: Resources_GetAll
    intent: Search the research tools and resources database
    question: What tools and resources are available to cancer researchers?
  phrasing_ops: 1
  slug: cancer-gov-resources-api
- baseURL: https://clinicaltrialsapi.cancer.gov/api/v2
  baseurl_source: declared
  description: The rest-api-common-controller API from Cancer.gov — 17 operation(s) for rest-api-common-controller.
  name: Cancer.gov Rest API Common Controller API
  phrasing_intents:
  - id: bulkRegistration
    intent: Register many data objects or directories in bulk
    question: How do I register a whole directory of data objects at once?
  - id: getDataObject
    intent: Get a data object
    question: How do I fetch a single data object from MoDaC?
  - id: registerDataObject
    intent: Register a single data object
    question: How do I register one data object with its metadata?
  - id: getCollection
    intent: Get a data collection
    question: How do I look up a single collection of data objects?
  - id: registerCollection
    intent: Register a collection
    question: How do I register a new collection of data objects?
  - id: downloadDataObjectsOrCollections
    intent: Download registered data objects or collections
    question: How do I download several registered data objects or collections at once?
  - id: syncAndasynchronousDownload
    intent: Download a single data object to a destination
    question: How do I send a single data object to Globus, Google Drive or Amazon S3?
  - id: collectionDownload
    intent: Download a whole collection to a destination
    question: Can I download an entire collection to S3 or Box?
  phrasing_ops: 20
  slug: cancer-gov-rest-api-common-controller-api
- baseURL: https://api.seer.cancer.gov
  baseurl_source: contract
  description: Antineoplastic drugs database
  name: Cancer.gov Rx API
  phrasing_intents:
  - id: updateRx
    intent: Update an Rx entry
    question: How do I change the histology or category of an Rx drug?
  - id: resetRx
    intent: Reset an Rx entry to its original state
    question: How do I undo all changes to an Rx entry and restore it?
  - id: unhideRx
    intent: Unhide a hidden Rx item
    question: How do I bring back a hidden Rx drug into production?
  - id: publishRx
    intent: Publish Rx changes to production
    question: How do I publish my development Rx changes into production?
  - id: hideRx
    intent: Hide an Rx item from production
    question: How do I take an Rx drug out of production?
  - id: createRx
    intent: Save a new Rx entry
    question: How do I add a new chemotherapy drug to Rx?
  - id: createBetaVersion
    intent: Create a new BETA Rx database
    question: How do I create a new BETA database for Rx development?
  - id: searchRx
    intent: Search Rx entries
    question: Which Rx drugs match a search term?
  phrasing_ops: 16
  slug: cancer-gov-rx-api
- baseURL: https://clinicaltrialsapi.cancer.gov/api/v2
  baseurl_source: declared
  description: The Search API from Cancer.gov — 2 operation(s) for search.
  name: Cancer.gov Search API
  phrasing_intents:
  - id: Search_Get
    intent: Search the site
    question: How do I search the cancer.gov site for a term in English?
  - id: Search_GetStatus
    intent: Check the search service status
    question: Is the site-wide search service up?
  phrasing_ops: 2
  slug: cancer-gov-search-api
- baseURL: https://clinicaltrialsapi.cancer.gov/api/v2
  baseurl_source: declared
  description: The Search endpoint API from Cancer.gov — 4 operation(s) for search endpoint.
  name: Cancer.gov Search endpoint API
  phrasing_intents:
  - id: getSparqlBindings
    intent: Run a SPARQL query on a terminology
    question: How do I run a SPARQL query against a terminology like NCIT?
  - id: searchSingleTerminology
    intent: Search a single terminology by term
    question: How do I search a single terminology like NCIT for a term?
  - id: searchSingleTerminologySparql
    intent: Run a SPARQL search on a single terminology
    question: Can I run a SPARQL search on one terminology instead of a term search?
  - id: getSparqlPrefixes
    intent: Get the default SPARQL prefixes for a terminology
    question: What SPARQL prefixes are used by default for a terminology?
  - id: search
    intent: Search concepts across EVS terminologies
    question: Can I search several terminologies at once for a word or code, like melanoma?
  phrasing_ops: 5
  slug: cancer-gov-search-endpoint-api
- baseURL: https://api.seer.cancer.gov
  baseurl_source: contract
  description: Staging Algorithms
  name: Cancer.gov Staging API
  phrasing_intents:
  - id: getVersion
    intent: Get a staging algorithm version
    question: What NAACCR version and roles does a staging algorithm version have?
  - id: updateVersion
    intent: Update a staging algorithm version
    question: How do I change the NAACCR version on a staging algorithm version?
  - id: createVersion
    intent: Create a staging algorithm version
    question: How do I add a new version to a staging algorithm?
  - id: deleteVersion
    intent: Delete a staging algorithm version
    question: How do I remove a version from a staging algorithm?
  - id: getTable
    intent: Get a table in a staging algorithm version
    question: What does a particular table in a staging algorithm version contain?
  - id: updateTable
    intent: Update a table in a staging algorithm version
    question: How do I change the definition of a table in a staging algorithm version?
  - id: deleteTable
    intent: Delete a table in a staging algorithm version
    question: How do I remove a table from a staging algorithm version?
  - id: getSchema
    intent: Get a schema in a staging algorithm version
    question: What inputs and outputs does a schema in a staging algorithm version define?
  phrasing_ops: 35
  slug: cancer-gov-staging-api
- baseURL: https://clinicaltrialsapi.cancer.gov/api/v2
  baseurl_source: declared
  description: The Subset endpoints API from Cancer.gov — 3 operation(s) for subset endpoints.
  name: Cancer.gov Subset endpoints API
  phrasing_intents:
  - id: getSubsets
    intent: List subsets of a terminology
    question: What subsets exist in the NCIT terminology?
  - id: getSubset
    intent: Get one subset by code
    question: What does a single NCIT subset contain?
  - id: getSubsetMembers
    intent: List members of a subset
    question: Which concepts belong to an NCIT subset?
  phrasing_ops: 3
  slug: cancer-gov-subset-endpoints-api
- baseURL: https://api.seer.cancer.gov
  baseurl_source: contract
  description: SEER Site-Specific Surgery Codes
  name: Cancer.gov Surgery API
  phrasing_intents:
  - id: getTableTitles
    intent: List surgery table titles for a year
    question: What surgery tables are available for a given year?
  - id: getTable_1
    intent: Get a single surgery table
    question: How do I pull one surgery table by title?
  phrasing_ops: 2
  slug: cancer-gov-surgery-api
- baseURL: https://clinicaltrialsapi.cancer.gov/api/v2
  baseurl_source: declared
  description: The Best Bets API from Cancer.gov — 2 operation(s) for best bets.
  name: Cancer.gov Best Bets API
  phrasing_intents:
  - id: BestBets_Get
    intent: Get Best Bet categories for a term
    question: What are the best cancer information categories for a search term in English?
  - id: BestBets_GetStatus
    intent: Check the Best Bets service status
    question: Is the Best Bets service up and responding?
  phrasing_ops: 2
  slug: cancer-gov-best-bets-api
- baseURL: https://clinicaltrialsapi.cancer.gov/api/v2
  baseurl_source: declared
  description: The Health Check API from Cancer.gov — 1 operation(s) for health check.
  name: Cancer.gov Health Check API
  phrasing_intents:
  - id: HealthCheck_IsHealthy
    intent: Check the glossary API health status
    question: Is the cancer glossary API up and responding?
  phrasing_ops: 1
  slug: cancer-gov-health-check-api
artifact_total: 66
collections:
- collection_type: open
  name: NCI Clinical Trials Search Diseases API
  slug: open-cancer-gov-diseases-api
- collection_type: open
  name: NCI Clinical Trials Search Diseases Interventions API
  slug: open-cancer-gov-interventions-api
- collection_type: open
  name: NCI Clinical Trials Search Diseases Terms API
  slug: open-cancer-gov-terms-api
- collection_type: open
  name: NCI Clinical Search Diseases Trials API
  slug: open-cancer-gov-trials-api
- collection_type: open
  name: NCI Clinical Trials Search API
  slug: open-cancer-gov
common:
- group: commercial
  href: https://artifacts.apis.io/cancer-gov/finops/cancer-gov-finops.yml
  title: ''
  type: FinOps
  url: finops/cancer-gov-finops.yml
- group: other
  href: https://artifacts.apis.io/cancer-gov/overlays/cancer-gov-modac-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cancer-gov-modac-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cancer-gov/overlays/cancer-gov-evs-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cancer-gov-evs-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cancer-gov/overlays/cancer-gov-glossary-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cancer-gov-glossary-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cancer-gov/overlays/cancer-gov-drug-dictionary-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cancer-gov-drug-dictionary-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cancer-gov/overlays/cancer-gov-sitewide-search-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cancer-gov-sitewide-search-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cancer-gov/overlays/cancer-gov-best-bets-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cancer-gov-best-bets-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cancer-gov/overlays/cancer-gov-r4r-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cancer-gov-r4r-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cancer-gov/capabilities/cancer-gov-capability-edges.yml
  title: Cancer.gov Business Capability Map
  type: CapabilityMap
  url: capabilities/cancer-gov-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cancer-gov/agentic-access/cancer-gov-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cancer-gov-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cancer-gov/security/cancer-gov-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cancer-gov-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cancer-gov/authentication/cancer-gov-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cancer-gov-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NCIOCPL
- group: company
  title: ''
  type: Website
  url: https://www.cancer.gov/
- group: other
  title: ''
  type: SyndicationServices
  url: https://www.cancer.gov/syndication
- group: other
  title: ''
  type: DataScience
  url: https://datascience.cancer.gov/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cancer.gov/policies/privacy-security
- group: other
  title: ''
  type: LicensingAndReuse
  url: https://www.cancer.gov/policies/copyright-reuse
- group: company
  title: ''
  type: Blog
  url: https://www.cancer.gov/publishedcontent/rss/news-events/cancer-currents-blog.rss
- group: build
  href: https://artifacts.apis.io/cancer-gov/packages/cancer-gov-packages.yml
  title: ''
  type: Packages
  url: packages/cancer-gov-packages.yml
- group: build
  href: https://artifacts.apis.io/cancer-gov/packages/cancer-gov-packages.yml
  title: ''
  type: SDKs
  url: packages/cancer-gov-packages.yml
- group: build
  href: https://artifacts.apis.io/cancer-gov/cli/cancer-gov-cli.yml
  title: ''
  type: CLI
  url: cli/cancer-gov-cli.yml
- group: design
  href: https://artifacts.apis.io/cancer-gov/components/cancer-gov-components.yml
  title: ''
  type: Components
  url: components/cancer-gov-components.yml
- group: agent
  href: https://artifacts.apis.io/cancer-gov/mcp/cancer-gov-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cancer-gov-mcp.yml
- group: build
  href: https://artifacts.apis.io/cancer-gov/mcp/cancer-gov-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cancer-gov-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cancer-gov/llms/cancer-gov-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cancer-gov-llms.txt
- group: docs
  href: https://artifacts.apis.io/cancer-gov/graphql/cancer-gov-gdc.graphql
  title: ''
  type: GraphQL
  url: graphql/cancer-gov-gdc.graphql
- group: design
  href: https://artifacts.apis.io/cancer-gov/conformance/cancer-gov-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cancer-gov-conformance.yml
- group: design
  href: https://artifacts.apis.io/cancer-gov/errors/cancer-gov-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cancer-gov-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cancer-gov/lifecycle/cancer-gov-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cancer-gov-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://api.gdc.cancer.gov/status
- group: design
  href: https://artifacts.apis.io/cancer-gov/conventions/cancer-gov-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cancer-gov-conventions.yml
- group: operate
  href: https://artifacts.apis.io/cancer-gov/changelog/cancer-gov-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cancer-gov-changelog.yml
- group: design
  href: https://artifacts.apis.io/cancer-gov/data-model/cancer-gov-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cancer-gov-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/cancer-gov/plans/cancer-gov-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cancer-gov-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cancer-gov/rate-limits/cancer-gov-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cancer-gov-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/cancer-gov/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/cancer-gov/overlays/cancer-gov-seer-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cancer-gov-seer-overlay.yaml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gdc.cancer.gov/API/Users_Guide/Getting_Started/
- group: docs
  title: ''
  type: APIReference
  url: https://api.seer.cancer.gov/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.cancer.gov/syndication/api
- group: start
  title: ''
  type: SignUp
  url: https://clinicaltrialsapi.cancer.gov/
- group: operate
  title: ''
  type: Support
  url: https://www.cancer.gov/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api.seer.cancer.gov/terms
- group: other
  title: ''
  type: Policies
  url: https://www.cancer.gov/policies
- group: other
  title: ''
  type: OpenDataPolicy
  url: https://datascience.cancer.gov/data-sharing
- group: company
  title: ''
  type: News
  url: https://www.cancer.gov/news-events
- group: start
  title: ''
  type: Portal
  url: https://gdc.cancer.gov/developers/gdc-application-programming-interface-api
- group: commercial
  href: https://artifacts.apis.io/cancer-gov/terms/cancer-gov-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cancer-gov-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cancer-gov/privacy/cancer-gov-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cancer-gov-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/cancer-gov/data-license/cancer-gov-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cancer-gov-data-license.yml
created: '2024-07-02'
description: Cancer.gov is the web presence of the National Cancer Institute (NCI), the U.S. federal government's principal agency for cancer research and training. NCI and its partner programs expose a rich set of open APIs covering cancer clinical trials, genomic data, cancer-incidence surveillance, research data and models, terminology and vocabularies, and PDQ content — giving researchers, advocacy groups, clinicians, and application developers programmatic access to authoritative cancer data and content.
finops:
- has_sources: true
  method: derived
  name: Cancer.gov Finops
  primary_unit: ''
  service_category: ''
  slug: cancer-gov-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cancer-gov.png
layout: provider
mcp_servers:
- description: MCP server; 143 tools listed. A candidate, not confirmed as published by the provider.
  name: Cancer.gov MCP Server
  slug: cancer-gov-mcp-yml
modified: '2026-09-05'
name: Cancer.gov
nav: Providers
network: true
overview: 'Cancer.gov publishes 17 API contracts, indexed on the [APIs.io](https://apis.io/) network as 48 APIs, including Diseases API, Interventions API, Terms API, and 45 more. Tagged areas include Cancer, Federal Government, Healthcare, Research, and Clinical Trials.


  The Cancer.gov catalog on APIs.io includes 1 Spectral governance ruleset.


  Cancer.gov''s developer surface includes authentication, engineering blog, CLI, changelog, documentation, API reference, signup flow, and 44 more developer resources.'
plans:
- name: Cancer.gov Plans Pricing
  plan_count: 1
  slug: cancer-gov-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 5
  name: Cancer.gov Rate Limits
  slug: cancer-gov-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Cancer.gov API Rules
  rule_count: 53
  severity_counts:
    error: 32
    hint: 0
    info: 7
    warn: 14
  slug: cancer-gov-rules
score:
  band: developing
  composite: 51.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 13.3
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.67
  coverage:
    artifact_dirs: 39
    catalog_earned: 59.5
    catalog_earned_first_party: 20.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 31.8
    contract_quality: 49.3
    developer_ergonomics: 62.2
    discoverability: 64.3
    operational_transparency: 54.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 50.0
      derived: 3
      marker_coverage: 28.9
      total: 45
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cancer-gov/cancer-gov-2026-06-20T173920.png
security:
- kind: authentication
  name: Cancer.gov Authentication
  slug: cancer-gov-authentication
  summary_line: apiKey/none · 5 schemes
- kind: domain-security
  name: Cancer.gov Domain Security
  slug: cancer-gov-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: look-up-a-cancer-drug
  slug: cancer-gov-look-up-a-cancer-drug
  url: https://artifacts.apis.io/cancer-gov/skills/cancer-gov-look-up-a-cancer-drug.md
- name: look-up-a-cancer-term
  slug: cancer-gov-look-up-a-cancer-term
  url: https://artifacts.apis.io/cancer-gov/skills/cancer-gov-look-up-a-cancer-term.md
- name: query-genomic-data-commons
  slug: cancer-gov-query-genomic-data-commons
  url: https://artifacts.apis.io/cancer-gov/skills/cancer-gov-query-genomic-data-commons.md
- name: resolve-an-nci-thesaurus-concept
  slug: cancer-gov-resolve-an-nci-thesaurus-concept
  url: https://artifacts.apis.io/cancer-gov/skills/cancer-gov-resolve-an-nci-thesaurus-concept.md
- name: search-clinical-trials
  slug: cancer-gov-search-clinical-trials
  url: https://artifacts.apis.io/cancer-gov/skills/cancer-gov-search-clinical-trials.md
slug: cancer-gov
tags:
- Cancer
- Federal Government
- Healthcare
- Research
- Clinical Trials
- Genomics
- Open Data
- Disease Surveillance
website: https://www.cancer.gov/
---
