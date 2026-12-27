---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    auth_clarity: negotiable
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: templated
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 703
  human_in_the_loop: 0
  name: Benchling Agentic Access
  operation_count: 1355
  slug: benchling-agentic-access
  summary_line: 1355 operations · 703 acting
api_count: 3
apis:
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: AA Sequences are the working units of cells that make everything run (they help make structures, catalyze reactions and allow for signaling - a kind of internal cell communication). On Benchling, thes
  name: Benchling AA Sequences API
  phrasing_intents:
  - id: listAASequences
    intent: List amino acid sequences
    question: Which amino acid sequences are in a project?
  - id: createAASequence
    intent: Create an amino acid sequence
    question: How do I add a new protein sequence to Benchling?
  - id: getAASequence
    intent: Get an amino acid sequence
    question: What are the amino acids and annotations of one AA sequence?
  - id: updateAASequence
    intent: Update an amino acid sequence
    question: How do I change the amino acids or annotations of an AA sequence?
  - id: upsertAaSequence
    intent: Create or update a registered AA sequence
    question: How do I create an amino acid sequence that already has a registry ID?
  - id: archiveAASequences
    intent: Archive amino acid sequences
    question: How do I archive amino acid sequences I no longer need?
  - id: autoAnnotateAaSequences
    intent: Auto-annotate amino acid sequences
    question: How do I automatically annotate AA sequences with features from a library?
  - id: backTranslate
    intent: Back-translate AA sequences to DNA
    question: How do I generate DNA sequences from an amino acid sequence?
  phrasing_ops: 16
  slug: benchling-aa-sequences-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Create and manage Benchling apps on your tenant
  name: Benchling Apps API
  phrasing_intents:
  - id: createAppCanvas
    intent: Create an App Canvas
    question: How do I create a canvas for my Benchling App to read and write user interaction?
  - id: getAppCanvas
    intent: Get an App Canvas's state
    question: What user input elements are on a particular App Canvas?
  - id: updateAppCanvas
    intent: Update an App Canvas
    question: How do I change the elements on an App Canvas?
  - id: archiveAppCanvases
    intent: Archive App Canvases
    question: How do I archive several App Canvases at once?
  - id: unarchiveAppCanvases
    intent: Restore App Canvases
    question: How do I restore App Canvases I archived?
  - id: listAppConfigurationItems
    intent: List an app's configuration items
    question: What configuration items does my Benchling App have?
  - id: createAppConfigurationItem
    intent: Create an app configuration item
    question: How do I add a new configuration item to my Benchling App?
  - id: getAppConfigurationItemById
    intent: Get an app configuration item
    question: What are the settings of one app configuration item?
  phrasing_ops: 20
  slug: benchling-apps-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Results represent the output of assays that have been performed. You can customize the schemas of results to fit your needs. Results can link to runs, entities, and other types. To learn more about cr
  name: Benchling Assay Results API
  phrasing_intents:
  - id: listAssayResults
    intent: List assay results
    question: How do I list the results of an assay run?
  - id: createAssayResults
    intent: Create assay results
    question: How do I add new results to an assay run?
  - id: getAssayResult
    intent: Get an assay result
    question: How do I view one assay result?
  - id: archiveAssayResults
    intent: Archive assay results
    question: How do I archive assay results I no longer need?
  - id: bulkCreateAssayResults
    intent: Bulk create assay results
    question: How do I add many assay results to a notebook table at once?
  - id: bulkGetAssayResults
    intent: Get several assay results
    question: How do I fetch multiple assay results by ID at once?
  - id: unarchiveAssayResults
    intent: Unarchive assay results
    question: How do I restore assay results I archived?
  - id: createAssayResultsTransaction
    intent: Start a results upload transaction
    question: How do I upload assay results in several chunks?
  phrasing_ops: 11
  slug: benchling-assay-results-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Runs capture the details / parameters of a run that was performed. Results are usually nested under a run.
  name: Benchling Assay Runs API
  phrasing_intents:
  - id: listAssayRuns
    intent: List assay runs
    question: How do I list the runs performed on an assay?
  - id: createAssayRuns
    intent: Create assay runs
    question: How do I record the details of a new assay run?
  - id: getAssayRun
    intent: Get an assay run
    question: How do I view the details of one assay run?
  - id: updateAssayRun
    intent: Update an assay run
    question: How do I change the equipment linked to an assay run?
  - id: listAutomationInputGenerators
    intent: List input generators for a run
    question: Which input generators were used in an assay run?
  - id: listAutomationOutputProcessorsDeprecated
    intent: List output processors for a run (legacy)
    question: How do I list the output processors for a run using the older endpoint?
  - id: archiveAssayRuns
    intent: Archive assay runs
    question: How do I archive assay runs that aren't in a notebook?
  - id: bulkGetAssayRuns
    intent: Get several assay runs by ID
    question: How do I fetch multiple assay runs at once by their IDs?
  phrasing_ops: 9
  slug: benchling-assay-runs-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Export audit log data for Benchling objects.
  name: Benchling Audit API
  phrasing_intents:
  - id: auditLog
    intent: Export an audit log for an object
    question: How do I download the audit trail for a sample or collection?
  phrasing_ops: 1
  slug: benchling-audit-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Endpoints to help authenticate with the rest of the API resources.
  name: Benchling Authentication API
  phrasing_intents:
  - id: generateToken
    intent: Generate a token for the client credentials grant
    question: How do I get an access token using just my client ID and secret?
  - id: postOauthToken
    intent: Exchange an authorization code or refresh token for a token
    question: How do I turn an authorization code into an access token?
  phrasing_ops: 2
  slug: benchling-authentication-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Blobs are opaque files that can be linked to other items in Benchling, like assay runs or results. For example, you can upload a blob, then upload an assay result that links to that blob by ID. The bl
  name: Benchling Blobs API
  phrasing_intents:
  - id: createBlob
    intent: Upload a single-part file blob
    question: How do I upload a small file as a blob in one call?
  - id: getBlob
    intent: Get a blob's metadata
    question: What type and MIME type does a blob have?
  - id: getBlobFile
    intent: Download a blob
    question: How do I download a blob's file contents?
  - id: getBlobUrl
    intent: Get a pre-signed download link for a blob
    question: Can I get a pre-signed link to download a blob without logging in?
  - id: createBlobPart
    intent: Upload one part of a multipart blob
    question: How do I upload a part of a large file blob?
  - id: abortMultipartBlob
    intent: Abort a multipart blob upload
    question: How do I cancel a large file upload that's in progress?
  - id: completeMultipartBlob
    intent: Combine multipart blob parts into a blob
    question: How do I finish a multipart upload and combine its parts?
  - id: bulkGetBlobs
    intent: Fetch several blobs by ID
    question: Can I fetch metadata for many blobs at once?
  phrasing_ops: 9
  slug: benchling-blobs-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Boxes are a structured inventory type, consisting of a grid of positions that can each hold one container. Unlike locations, there are a maximum number of containers that a box can hold (one per posit
  name: Benchling Boxes API
  phrasing_intents:
  - id: listBoxes
    intent: List inventory boxes
    question: Which cryo boxes are empty or nearly empty?
  - id: createBox
    intent: Create an inventory box
    question: How do I add a new cryo box to a schema?
  - id: getBox
    intent: Get an inventory box
    question: What are the fields and contents of one box?
  - id: updateBox
    intent: Update an inventory box
    question: Can I rename a box or move it to another storage location?
  - id: listBoxContents
    intent: List what is in a box
    question: What containers are inside a given box?
  - id: archiveBoxes
    intent: Archive boxes and their containers
    question: How do I archive a box and everything inside it?
  - id: bulkGetBoxes
    intent: Look up boxes by ID or barcode
    question: Can I fetch several boxes at once by barcode?
  - id: unarchiveBoxes
    intent: Restore archived boxes
    question: How do I bring back boxes I archived?
  phrasing_ops: 8
  slug: benchling-boxes-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Benchling curates codon usage data for a variety of organisms to support operations such as Codon Optimization and Back Translation.
  name: Benchling Codon Usage Tables API
  phrasing_intents:
  - id: listCodonUsageTables
    intent: List codon usage tables for organisms
    question: Which codon usage tables are available for codon optimization?
  phrasing_ops: 1
  slug: benchling-codon-usage-tables-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Connect endpoints support Benchling Connect actions, like instrument data conversion.
  name: Benchling Connect API
  phrasing_intents:
  - id: convertToASM
    intent: Convert instrument data to ASM JSON
    question: How do I convert an instrument file to ASM JSON?
  - id: convertToCSV
    intent: Convert ASM or instrument data to CSV
    question: How do I turn ASM JSON into CSV?
  - id: listAllotropyVendors
    intent: List instrument vendors for ASM conversion
    question: Which instrument vendors can I use for ASM conversion?
  phrasing_ops: 3
  slug: benchling-connect-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Containers are the backbone of sample management in Benchling. They represent physical containers, such as tubes or wells, that hold quantities of biological samples (represented by the entities insid
  name: Benchling Containers API
  phrasing_intents:
  - id: listContainers
    intent: List containers
    question: Which tubes or wells hold a particular sample?
  - id: createContainer
    intent: Create a container
    question: How do I create a new tube or well to hold samples?
  - id: getContainer
    intent: Get a container
    question: What volume and concentration does a container hold?
  - id: updateContainer
    intent: Update a container
    question: How do I change a container's name or barcode?
  - id: listContainerContents
    intent: List what a container holds
    question: Which samples are inside a given container?
  - id: deleteContainerContent
    intent: Remove an item from a container
    question: How do I remove a sample from a container?
  - id: getContainerContent
    intent: Get one item inside a container
    question: What concentration does a specific sample have in a container?
  - id: updateContainerContent
    intent: Set a sample's concentration in a container
    question: How do I record the concentration of a sample I added to a container?
  phrasing_ops: 19
  slug: benchling-containers-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Benchling supports custom entities for biological entities that are neither DNA, RNA, nor AA sequences. Custom entities must have an entity schema set and can have both schema fields and custom fields
  name: Benchling Custom Entities API
  phrasing_intents:
  - id: listCustomEntities
    intent: List custom entities
    question: Which custom entities exist in a project?
  - id: createCustomEntity
    intent: Create a custom biological entity
    question: Can I create a custom entity for a compound or antibody not covered by DNA, RNA or protein?
  - id: getCustomEntity
    intent: Get a custom entity
    question: What fields does a specific custom entity have?
  - id: updateCustomEntity
    intent: Update a custom entity
    question: How do I rename a custom entity or change its schema?
  - id: upsertCustomEntity
    intent: Create or update a registered custom entity
    question: Can I create a custom entity by its registry ID or update it if it already exists?
  - id: archiveCustomEntities
    intent: Archive custom entities
    question: How do I archive custom entities that are no longer used?
  - id: bulkCreateCustomEntities
    intent: Create many custom entities at once
    question: Can I create a batch of custom entities in one request?
  - id: bulkGetCustomEntities
    intent: Get several custom entities by ID
    question: Can I fetch multiple custom entities by their IDs in one call?
  phrasing_ops: 11
  slug: benchling-custom-entities-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Benchling allows users to configure their own fully-custom string representation formats for import/export of nucleotide sequences (including chemical modifications).
  name: Benchling Custom Notations API
  phrasing_intents:
  - id: listCustomNotations
    intent: List custom notations for modified sequences
    question: What custom notation formats exist for modified nucleotide sequences?
  phrasing_ops: 1
  slug: benchling-custom-notations-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Data frames in Benchling represent tabular data that is not schematized. They contain columns with defined types and rows of data. Data frames are primarily used within specific Benchling applications
  name: Benchling Data Frames API
  phrasing_intents:
  - id: createDataFrame
    intent: Create a data frame from a CSV file
    question: How do I create a data frame from a CSV file?
  - id: getDataFrame
    intent: Get a data frame and its download URLs
    question: Where do I download the CSV of a data frame?
  - id: patchDataFrame
    intent: Mark a data frame upload as in progress
    question: How do I start validating a CSV I uploaded to a data frame?
  phrasing_ops: 3
  slug: benchling-data-frames-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Similar to Data frames, datasets in Benchling represent tabular data that is not schematized. Datasets are saved to folders within Benchling with additional metadata, making them accessible and search
  name: Benchling Datasets API
  phrasing_intents:
  - id: listDatasets
    intent: List datasets
    question: Which datasets do I have in Benchling?
  - id: createDataset
    intent: Create a dataset from a data frame
    question: How do I turn a data frame into a dataset?
  - id: getDataset
    intent: Get a dataset
    question: What data frame and metadata does a dataset contain?
  - id: updateDataset
    intent: Rename or move a dataset
    question: Can I rename a dataset?
  - id: archiveDatasets
    intent: Archive datasets
    question: How do I archive datasets I no longer use?
  - id: unarchiveDatasets
    intent: Restore archived datasets
    question: Can I unarchive datasets I archived by mistake?
  phrasing_ops: 6
  slug: benchling-datasets-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A DNA alignment is a Benchling object representing an alignment of multiple DNA sequences. This endpoint is deprecated, please migrate to the existing [Nucleotide Alignments endpoints.](#/Nucleotide%2
  name: Benchling DNA Alignments API
  phrasing_intents:
  - id: listDNAAlignments
    intent: List DNA alignments
    question: Which DNA alignments have I created?
  - id: deleteDNAAlignment
    intent: Delete a DNA alignment
    question: How do I delete a DNA alignment?
  - id: getDNAAlignment
    intent: Get a DNA alignment
    question: How do I view one DNA alignment?
  - id: createDnaConsensusAlignment
    intent: Align DNA sequences into a consensus alignment
    question: How do I align several DNA sequences into one consensus alignment?
  - id: createDnaTemplateAlignment
    intent: Align sequences to a template
    question: How do I align several sequences to one template sequence?
  phrasing_ops: 5
  slug: benchling-dna-alignments-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: DNA Oligos are short linear DNA sequences that can be attached as primers to full DNA sequences. Just like other entities, they support schemas, tags, and aliases.
  name: Benchling DNA Oligos API
  phrasing_intents:
  - id: listCustomNotations
    intent: List custom notations for modified bases
    question: What custom notations exist for specifying modified nucleotide sequences?
  - id: listDNAOligos
    intent: Search DNA oligos
    question: How do I find an oligo by its sequence or name?
  - id: createDNAOligo
    intent: Create a DNA oligo
    question: How do I order a custom DNA oligo with a HELM string?
  - id: upsertDnaOligo
    intent: Create or update a registered oligo
    question: How do I register an oligo so it can be looked up by registry ID?
  - id: getDNAOligo
    intent: Get a DNA oligo
    question: How do I look up one DNA oligo by ID?
  - id: updateDNAOligo
    intent: Update a DNA oligo
    question: How do I change an existing oligo's HELM notation?
  - id: archiveDNAOligos
    intent: Archive DNA oligos
    question: How do I archive oligos I no longer need?
  - id: bulkCreateDNAOligos
    intent: Create many DNA oligos at once
    question: Can I create a batch of oligos in one request?
  phrasing_ops: 11
  slug: benchling-dna-oligos-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: DNA sequences are the bread and butter of the Benchling Molecular Biology suite. On Benchling, these are comprised of a string of nucleotides and collections of other attributes, such as annotations a
  name: Benchling DNA Sequences API
  phrasing_intents:
  - id: listDNASequences
    intent: List DNA sequences
    question: Which DNA sequences were created in a project or folder?
  - id: createDNASequence
    intent: Create a new DNA sequence
    question: How do I create a single new DNA sequence in a folder?
  - id: getDNASequence
    intent: Get a DNA sequence
    question: What are the bases and annotations of one DNA sequence?
  - id: updateDNASequence
    intent: Update a DNA sequence
    question: How do I change the bases or annotations on an existing DNA sequence?
  - id: upsertDNASequence
    intent: Create or update a registered DNA sequence
    question: How do I create a DNA sequence that already has an entity registry ID?
  - id: archiveDNASequences
    intent: Archive DNA sequences
    question: How do I archive DNA sequences I no longer need?
  - id: autoAnnotateDnaSequences
    intent: Auto-annotate DNA sequences
    question: How do I auto-annotate DNA sequences with features from a feature library?
  - id: autofillDNASequenceParts
    intent: Autofill DNA sequence parts
    question: How do I autofill the parts of DNA sequences from a registry?
  phrasing_ops: 19
  slug: benchling-dna-sequences-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Dropdowns are registry-wide enums. Use dropdowns to standardize on spelling and naming conventions, especially for important metadata like resistance markers.
  name: Benchling Dropdowns API
  phrasing_intents:
  - id: listDropdowns
    intent: List registry-wide dropdowns
    question: Which dropdowns exist across my registries?
  - id: createDropdown
    intent: Create a registry-wide dropdown
    question: How do I standardize a list of values across a registry?
  - id: getDropdown
    intent: Get a registry-wide dropdown
    question: What options does a particular dropdown contain?
  - id: updateDropdown
    intent: Replace a dropdown's options
    question: How do I change the options in an existing dropdown?
  - id: archiveDropdownOptions
    intent: Archive dropdown options
    question: How do I retire old values from a dropdown?
  - id: unarchiveDropdownOptions
    intent: Restore archived dropdown options
    question: How do I bring back values I archived from a dropdown?
  phrasing_ops: 6
  slug: benchling-dropdowns-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Entities include DNA and AA sequences, oligos, molecules, custom entities, and other biological objects in Benchling. Entities support schemas, tags, and aliases, and can be registered.
  name: Benchling Entities API
  phrasing_intents:
  - id: bulkUpsertEntities
    intent: Create or update many entities at once
    question: How do I create or update a batch of DNA sequences, oligos and molecules in one request?
  phrasing_ops: 1
  slug: benchling-entities-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Entries are rich text documents that allow you to capture all of your experimental data in one place.
  name: Benchling Entries API
  phrasing_intents:
  - id: listEntries
    intent: List notebook entries
    question: Which notebook entries were modified in a given time range?
  - id: createEntry
    intent: Create a notebook entry
    question: How do I create a new notebook entry in a folder?
  - id: getEntry
    intent: Get a notebook entry
    question: How do I fetch the fields of one notebook entry?
  - id: updateEntry
    intent: Update a notebook entry's metadata
    question: How do I rename an existing notebook entry?
  - id: getExternalFileMetadata
    intent: Get external file metadata on an entry
    question: How do I get the download URL for a file attached to an entry?
  - id: archiveEntries
    intent: Archive notebook entries
    question: How do I archive entries I no longer need?
  - id: bulkGetEntries
    intent: Get several notebook entries by ID or display ID
    question: How do I fetch a batch of entries by their display IDs?
  - id: unarchiveEntries
    intent: Unarchive notebook entries
    question: How do I bring archived entries back?
  phrasing_ops: 11
  slug: benchling-entries-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Restriction enzymes are curated by Benchling for operations such as Digests and Codon Optimization.
  name: Benchling Enzymes API
  phrasing_intents:
  - id: listEnzymes
    intent: List restriction enzymes
    question: Which restriction enzymes can I use for a digest?
  phrasing_ops: 1
  slug: benchling-enzymes-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: The Events system allows external services to subscribe to events that are triggered in Benchling (e.g. plasmid registration, request submission, etc).
  name: Benchling Events API
  phrasing_intents:
  - id: listEvents
    intent: List events from the events stream
    question: What events have been processed in Benchling recently?
  phrasing_ops: 1
  slug: benchling-events-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Export a Notebook Entry or a Legacy Workflow Stage Entry.
  name: Benchling Exports API
  phrasing_intents:
  - id: exportItem
    intent: Export a notebook or workflow entry
    question: How do I export a notebook entry as a PDF or HTML file?
  phrasing_ops: 1
  slug: benchling-exports-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Feature Libraries are collections of shared canonical patterns that can be used to generate annotations on matching regions of DNA Sequences or AA Sequences.
  name: Benchling Feature Libraries API
  phrasing_intents:
  - id: listFeatureLibraries
    intent: List feature libraries
    question: Which feature libraries are available for auto-annotation?
  - id: createFeatureLibrary
    intent: Create a feature library
    question: How do I create a new feature library for my organization?
  - id: getFeatureLibrary
    intent: Get a feature library
    question: What features does a particular feature library contain?
  - id: updateFeatureLibrary
    intent: Rename or redescribe a feature library
    question: Can I rename an existing feature library?
  - id: listFeatures
    intent: List features in a feature library
    question: Which features are defined in a given feature library?
  - id: createFeature
    intent: Create a feature in a feature library
    question: How do I add a new feature to a feature library?
  - id: getFeature
    intent: Look up a single feature by ID
    question: What does one feature contain?
  - id: updateFeature
    intent: Rename or recolor a feature
    question: Can I change the color of an existing feature?
  phrasing_ops: 9
  slug: benchling-feature-libraries-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: 'Files are Benchling objects that represent files and their metadata. Compared to Blobs, which are used by most Benchling products for attachments, Files are primarily used in the Analysis and Connect '
  name: Benchling Files API
  phrasing_intents:
  - id: listFiles
    intent: List files
    question: Which files are in a particular folder?
  - id: createFile
    intent: Create a file
    question: How do I upload a CSV or PDF file to Benchling?
  - id: getFile
    intent: Get a file's download URL
    question: How do I download a file's contents?
  - id: patchFile
    intent: Mark a file upload as succeeded
    question: After uploading file contents to S3, what do I call to mark the file as uploaded?
  - id: archiveFiles
    intent: Archive files
    question: How do I archive files that are no longer in use?
  - id: unarchiveFiles
    intent: Unarchive files
    question: How do I restore archived files?
  phrasing_ops: 6
  slug: benchling-files-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Folders are nested within projects to provide additional organization.
  name: Benchling Folders API
  phrasing_intents:
  - id: listFolders
    intent: List folders in a project
    question: How do I list the folders inside a Benchling project?
  - id: createFolder
    intent: Create a folder inside another folder
    question: How do I create a new folder inside an existing folder?
  - id: getFolder
    intent: Get a folder's details
    question: What are the details of a specific folder?
  - id: archiveFolders
    intent: Archive folders and their contents
    question: How do I archive a folder and everything inside it?
  - id: unarchiveFolders
    intent: Restore archived folders
    question: How do I bring back folders I archived earlier?
  phrasing_ops: 5
  slug: benchling-folders-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Instrument Queries are used to query the instrument service.
  name: Benchling Instrument Queries API
  phrasing_intents:
  - id: getInstrumentQuery
    intent: Run an instrument query
    question: How do I run a saved instrument query?
  phrasing_ops: 1
  slug: benchling-instrument-queries-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Manage inventory wide objects.
  name: Benchling Inventory API
  phrasing_intents:
  - id: validateBarcodes
    intent: Validate barcodes in an inventory registry
    question: How do I check whether a batch of barcodes is valid in an inventory registry?
  phrasing_ops: 1
  slug: benchling-inventory-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Lab Automation endpoints support integration with lab instruments, and liquid handlers to create samples or results, and capture transfers between containers at scale.
  name: Benchling Lab Automation API
  phrasing_intents:
  - id: getLabAutomationTransform
    intent: Get a Lab Automation transform step
    question: What does a specific Lab Automation transform step contain?
  - id: updateLabAutomationTransform
    intent: Update a Lab Automation transform step
    question: How do I change the file a Lab Automation transform step processes?
  - id: getAutomationInputGenerator
    intent: Get an automation input generator
    question: What file does an automation input generator read?
  - id: updateAutomationInputGenerator
    intent: Update an automation input generator
    question: How do I attach a file to an automation input generator?
  - id: generateInputWithAutomationInputGenerator
    intent: Generate input from an input generator
    question: How do I generate input for a run using an input generator?
  - id: listAutomationOutputProcessors
    intent: List automation output processors
    question: Which automation output processors have an attached file?
  - id: createAutomationOutputProcessor
    intent: Create an automation output processor
    question: How do I create an output processor for an assay run?
  - id: getAutomationOutputProcessor
    intent: Get an automation output processor
    question: What file and status does an output processor have?
  phrasing_ops: 12
  slug: benchling-lab-automation-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: List label templates.
  name: Benchling Label Templates API
  phrasing_intents:
  - id: listLabelTemplates
    intent: List label templates in a registry
    question: Which label templates are available in a registry?
  phrasing_ops: 1
  slug: benchling-label-templates-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Legacy Requests allow scientists and teams to collaborate around experimental assays and workflows.
  name: Benchling Legacy Requests API
  phrasing_intents:
  - id: listRequestFulfillments
    intent: List fulfillments of a legacy request
    question: Which samples were fulfilled for a legacy request?
  - id: getRequestFulfillment
    intent: Get one legacy request fulfillment
    question: What was the result of a specific legacy request fulfillment?
  - id: listRequests
    intent: List legacy requests
    question: Which legacy requests exist for a given schema?
  - id: createRequest
    intent: Create a legacy request
    question: How do I create a new legacy request?
  - id: getRequest
    intent: Get a legacy request
    question: What are the details of a legacy request?
  - id: patchRequest
    intent: Update a legacy request's status
    question: How do I mark a legacy request as completed?
  - id: getRequestResponse
    intent: Get a legacy request's response
    question: What did the recipient say in response to a legacy request?
  - id: bulkCreateRequestTasks
    intent: Create tasks on a legacy request
    question: How do I add several tasks to a legacy request at once?
  phrasing_ops: 11
  slug: benchling-legacy-requests-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Legacy Workflows allow orchestrating complex experiments.
  name: Benchling Legacy Workflows API
  phrasing_intents:
  - id: listLegacyWorkflowStageRunInputSamples
    intent: List input samples of a legacy workflow stage run
    question: Which samples were used as input to a legacy workflow stage run?
  - id: listLegacyWorkflowStageRunOutputSamples
    intent: List output samples of a legacy workflow stage run
    question: Which samples did a legacy workflow stage run produce?
  - id: listLegacyWorkflowStageRunRegisteredSamples
    intent: List samples registered by a legacy workflow stage run
    question: Which samples did a legacy workflow stage run register?
  - id: listLegacyWorkflowStageRuns
    intent: List runs of a legacy workflow stage
    question: What runs have been run on a legacy workflow stage?
  - id: listLegacyWorkflows
    intent: List legacy workflows
    question: What legacy workflows exist in my account?
  - id: UpdateLegacyWorkflowMetadata
    intent: Rename or re-describe a legacy workflow
    question: How do I rename a legacy workflow?
  - id: listLegacyWorkflowStages
    intent: List stages of a legacy workflow
    question: What stages make up a legacy workflow?
  phrasing_ops: 7
  slug: benchling-legacy-workflows-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Please use endpoints for Legacy Workflows. These deprecated endpoints will be removed once users are migrated onto Legacy Workflows endpoints.
  name: Benchling Legacy Workflows (deprecated) API
  phrasing_intents:
  - id: listStageRunInputSamples
    intent: List samples input to a workflow stage run
    question: Which samples were used as input to a workflow stage run?
  - id: listStageRunOutputSamples
    intent: List samples output by a workflow stage run
    question: Which samples did a workflow stage run produce?
  - id: listStageRunRegisteredSamples
    intent: List samples registered in a workflow stage run
    question: Which samples were registered during a workflow stage run?
  - id: listWorkflowStageRuns
    intent: List runs of a workflow stage
    question: What runs have been run on a workflow stage?
  - id: listWorkflows
    intent: List workflows
    question: Which workflows exist in my Benchling account?
  - id: UpdateWorkflowMetadata
    intent: Rename or re-describe a workflow
    question: Can I rename a workflow or change its description?
  - id: listWorkflowStages
    intent: List stages of a workflow
    question: What stages make up a workflow?
  phrasing_ops: 7
  slug: benchling-legacy-workflows-deprecated-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Manage locations objects. Like all inventory, every Location has a barcode that is unique across the registry.
  name: Benchling Locations API
  phrasing_intents:
  - id: listLocations
    intent: List storage locations
    question: Which storage locations are set up in Benchling?
  - id: createLocation
    intent: Create a storage location
    question: How do I add a new storage location?
  - id: getLocation
    intent: Get a storage location
    question: What are the details of one storage location?
  - id: updateLocation
    intent: Update a storage location
    question: How do I rename a storage location?
  - id: archiveLocations
    intent: Archive storage locations
    question: How do I archive storage locations?
  - id: bulkGetLocations
    intent: Look up several storage locations
    question: Can I fetch a batch of storage locations by ID or barcode?
  - id: unarchiveLocations
    intent: Restore archived storage locations
    question: How do I bring archived storage locations back?
  phrasing_ops: 7
  slug: benchling-locations-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Mixtures are solutions comprised of multiple ingredients where the exact quantities of each ingredient are important to track. Each ingredient is uniquely identified by its component entity.
  name: Benchling Mixtures API
  phrasing_intents:
  - id: listMixtures
    intent: List mixtures
    question: Which mixtures were created in a given project?
  - id: createMixture
    intent: Create a mixture
    question: How do I create a new mixture from a parent recipe?
  - id: getMixture
    intent: Get a mixture
    question: What ingredients and amount does a specific mixture contain?
  - id: updateMixture
    intent: Update a mixture
    question: How do I change the ingredients or amount of a mixture?
  - id: archiveMixtures
    intent: Archive mixtures
    question: How do I archive mixtures I no longer need?
  - id: bulkCreateMixtures
    intent: Create many mixtures at once
    question: Can I create up to 1,000 mixtures in one request?
  - id: bulkUpdateMixtures
    intent: Update several mixtures at once
    question: Can I change the parent of many mixtures in one request?
  - id: unarchiveMixtures
    intent: Restore archived mixtures
    question: How do I bring archived mixtures back?
  phrasing_ops: 8
  slug: benchling-mixtures-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Molecules are groups of atoms held together by bonds, representing entities smaller than DNA Sequences and AA Sequences. Just like other entities, they support schemas, tags, and aliases.
  name: Benchling Molecules API
  phrasing_intents:
  - id: listMolecules
    intent: List molecules
    question: How do I find molecules by name or registry ID?
  - id: createMolecule
    intent: Create a molecule
    question: How do I add a new molecule to Benchling?
  - id: upsertMolecule
    intent: Create or update a registered molecule
    question: How do I create a registered molecule by its entity registry ID?
  - id: getMolecule
    intent: Get a molecule
    question: How do I fetch one molecule by its ID?
  - id: updateMolecule
    intent: Update a molecule
    question: How do I change a molecule's name or chemical structure?
  - id: archiveMolecules
    intent: Archive molecules
    question: How do I archive molecules I no longer need?
  - id: bulkCreateMolecules
    intent: Create molecules in bulk
    question: Can I create many molecules at once?
  - id: bulkUpdateMolecules
    intent: Update molecules in bulk
    question: Can I update several molecules with one request?
  phrasing_ops: 10
  slug: benchling-molecules-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Monomers are chemical building blocks with specified structures used to compose modified nucleotides. Note that monomer write endpoints require tenant admin permissions.
  name: Benchling Monomers API
  phrasing_intents:
  - id: listMonomers
    intent: List available monomers
    question: Which modified nucleotide building blocks are available?
  - id: createMonomer
    intent: Create a monomer
    question: How do I add a new modified nucleotide building block?
  - id: updateMonomer
    intent: Update a monomer
    question: Can I change the SMILES or color of an existing monomer?
  - id: archiveMonomers
    intent: Archive monomers
    question: How do I retire modified nucleotide building blocks?
  - id: unarchiveMonomers
    intent: Restore archived monomers
    question: Can I bring back monomers I archived?
  phrasing_ops: 5
  slug: benchling-monomers-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A Nucleotide Alignment is a Benchling object representing an alignment of multiple DNA and/or RNA sequences.
  name: Benchling Nucleotide Alignments API
  phrasing_intents:
  - id: listNucleotideAlignments
    intent: List nucleotide alignments
    question: Which nucleotide alignments have I created this week?
  - id: deleteNucleotideAlignment
    intent: Delete a nucleotide alignment
    question: How do I delete a nucleotide alignment?
  - id: getNucleotideAlignment
    intent: Get a nucleotide alignment
    question: How do I view one nucleotide alignment?
  - id: createConsensusNucleotideAlignment
    intent: Align sequences into a consensus alignment
    question: How do I align several sequences into one consensus alignment?
  - id: createTemplateNucleotideAlignment
    intent: Align sequences to a template
    question: How do I align several sequences to a reference template?
  phrasing_ops: 5
  slug: benchling-nucleotide-alignments-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: 'Oligos are short linear DNA sequences that can be attached as primers to full DNA sequences. Just like other entities, they support schemas, tags, and aliases. Please migrate to the corresponding DNA '
  name: Benchling Oligos API
  phrasing_intents:
  - id: listOligos
    intent: List DNA oligos
    question: Which DNA oligos were created in a particular folder?
  - id: createOligo
    intent: Create an oligo
    question: How do I create an oligo with a sequence?
  - id: getOligo
    intent: Get a DNA oligo
    question: What are the bases and name of one DNA oligo?
  - id: updateOligo
    intent: Update a DNA oligo
    question: How do I change the bases of an existing oligo?
  - id: archiveOligos
    intent: Archive DNA oligos
    question: How do I archive oligos I no longer use?
  - id: bulkCreateOligos
    intent: Create many DNA oligos at once
    question: Can I create a batch of DNA oligos in one request?
  - id: bulkGetOligos
    intent: Get several DNA oligos by ID
    question: Can I fetch a list of oligos by their IDs in one request?
  - id: unarchiveOligos
    intent: Restore archived DNA oligos
    question: How do I bring archived oligos back?
  phrasing_ops: 8
  slug: benchling-oligos-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: View organization objects.
  name: Benchling Organizations API
  phrasing_intents:
  - id: listOrganizations
    intent: List organizations
    question: Which organizations can I view?
  - id: getOrganization
    intent: Get an organization
    question: How do I look up one organization by ID?
  - id: listOrganizationMemberships
    intent: List memberships in an organization
    question: Who are the members of a given organization?
  - id: createOrganizationMembership
    intent: Add a member to an organization
    question: How do I add a user to an organization?
  - id: deleteOrganizationMembership
    intent: Remove a user from an organization
    question: How do I remove someone from an organization?
  - id: getOrganizationMembership
    intent: Get a user's membership in an organization
    question: What role does a specific user have in an organization?
  - id: updateOrganizationMembership
    intent: Change a member's role in an organization
    question: Can I change a user's role in my organization?
  phrasing_ops: 7
  slug: benchling-organizations-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: 'Plates are a structured inventory type, grids of wells that each function like containers. Plates come in two types: a traditional "fixed" type, where the wells cannot move, and a "matrix" type. A mat'
  name: Benchling Plates API
  phrasing_intents:
  - id: listPlates
    intent: List plates
    question: Which 96-well plates are empty?
  - id: createPlate
    intent: Create a plate
    question: How do I create a new 96-well plate?
  - id: getPlate
    intent: Get a plate
    question: What wells and fields does a plate contain?
  - id: updatePlate
    intent: Update a plate
    question: Can I rename a plate?
  - id: archivePlates
    intent: Archive plates and their containers
    question: How do I archive a plate and everything inside it?
  - id: bulkGetPlates
    intent: Look up several plates by ID or barcode
    question: Can I fetch a batch of plates by barcode?
  - id: unarchivePlates
    intent: Restore archived plates
    question: How do I bring an archived plate back?
  phrasing_ops: 7
  slug: benchling-plates-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: List printers.
  name: Benchling Printers API
  phrasing_intents:
  - id: listPrinters
    intent: List label printers in a registry
    question: Which label printers are registered in my registry?
  phrasing_ops: 1
  slug: benchling-printers-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Manage project objects.
  name: Benchling Projects API
  phrasing_intents:
  - id: listProjects
    intent: List projects
    question: Which projects do I have in Benchling?
  - id: getProject
    intent: Get a project
    question: How do I look up one project by ID?
  - id: archiveProjects
    intent: Archive projects
    question: How do I archive a project and its contents?
  - id: unarchiveProjects
    intent: Unarchive projects
    question: How do I bring archived projects back?
  phrasing_ops: 4
  slug: benchling-projects-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Manage registry objects. See our documentation on [how to register entities](https://docs.benchling.com/docs/registering-entities).
  name: Benchling Registry API
  phrasing_intents:
  - id: listRegistries
    intent: List registries
    question: Which registries exist in my Benchling account?
  - id: getRegistry
    intent: Get a registry
    question: What are the details of one registry?
  - id: listBatchSchemasByRegistry
    intent: List batch schemas in a registry
    question: What batch schemas are defined in a registry?
  - id: listBoxSchemasByRegistry
    intent: List box schemas in a registry
    question: Which box schemas belong to a registry?
  - id: listContainerSchemasByRegistry
    intent: List container schemas in a registry
    question: What container schemas are defined in a registry?
  - id: listDropdownsByRegistry
    intent: List dropdowns in a registry
    question: Which dropdowns are defined in a registry?
  - id: listEntitySchemasByRegistry
    intent: List entity schemas in a registry
    question: What entity schemas are defined in a registry?
  - id: listLocationSchemasByRegistry
    intent: List location schemas in a registry
    question: Which location schemas are defined in a registry?
  phrasing_ops: 14
  slug: benchling-registry-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: RNA Oligos are short linear RNA sequences that can be attached as primers to full DNA sequences. Just like other entities, they support schemas, tags, and aliases.
  name: Benchling RNA Oligos API
  phrasing_intents:
  - id: listCustomNotations
    intent: List custom notations for modified RNA
    question: What custom notations can I use for modified nucleotide sequences?
  - id: listRNAOligos
    intent: Search RNA oligos
    question: How do I find an RNA oligo by its sequence?
  - id: createRNAOligo
    intent: Create an RNA oligo from HELM or a notation
    question: How do I create an RNA oligo using its HELM string?
  - id: upsertRnaOligo
    intent: Create or update a registered RNA oligo
    question: How do I register an RNA oligo so it can be looked up by registry ID?
  - id: getRNAOligo
    intent: Get an RNA oligo
    question: How do I look up one RNA oligo by ID?
  - id: updateRNAOligo
    intent: Update an existing RNA oligo
    question: Can I change the HELM sequence of an RNA oligo I already created?
  - id: archiveRNAOligos
    intent: Archive RNA oligos
    question: How do I archive RNA oligos I no longer use?
  - id: bulkCreateRNAOligos
    intent: Create many RNA oligos at once
    question: Can I create a batch of RNA oligos in one request?
  phrasing_ops: 11
  slug: benchling-rna-oligos-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Chains of linear, single stranded RNA that support most capabilities and attributes of DNA Sequences.
  name: Benchling RNA Sequences API
  phrasing_intents:
  - id: listRNASequences
    intent: List RNA sequences
    question: Which RNA sequences are in a project?
  - id: createRNASequence
    intent: Create a new RNA sequence
    question: How do I create a single new RNA sequence in Benchling?
  - id: getRNASequence
    intent: Get an RNA sequence
    question: What are the bases of a specific RNA sequence?
  - id: updateRNASequence
    intent: Update an RNA sequence
    question: How do I change the registry ID of an existing RNA sequence?
  - id: archiveRNASequences
    intent: Archive RNA sequences
    question: How do I archive RNA sequences I no longer need?
  - id: autoAnnotateRnaSequences
    intent: Auto-annotate RNA sequences with features
    question: Can Benchling automatically annotate RNA sequences with features from a library?
  - id: autofillRNASequenceParts
    intent: Autofill parts of RNA sequences
    question: Can I fill in missing parts of RNA sequences from matching linked schemas?
  - id: autofillRNASequenceTranslations
    intent: Autofill RNA sequence translations
    question: Can Benchling fill in the amino acid translations of RNA sequences?
  phrasing_ops: 14
  slug: benchling-rna-sequences-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Schemas represent custom configuration of objects in Benchling. See this [guide in our documentation](https://docs.benchling.com/docs/schemas) on how Schemas impact our developers
  name: Benchling Schemas API
  phrasing_intents:
  - id: listAssayResultSchemas
    intent: List assay result schemas
    question: What assay result schemas exist in my Benchling account?
  - id: getResultSchema
    intent: Get an assay result schema
    question: How do I look up one assay result schema by its ID?
  - id: listAssayRunSchemas
    intent: List assay run schemas
    question: Which assay run schemas are configured in my account?
  - id: getRunSchema
    intent: Get an assay run schema
    question: How do I fetch one assay run schema by its ID?
  - id: listBatchSchemas
    intent: List batch schemas
    question: What batch schemas are defined for my samples?
  - id: getBatchSchema
    intent: Get a batch schema
    question: How do I retrieve one batch schema by its ID?
  - id: listBoxSchemas
    intent: List box schemas
    question: What box schemas exist in my account?
  - id: getBoxSchema
    intent: Get a box schema
    question: How do I fetch one box schema by its ID?
  phrasing_ops: 24
  slug: benchling-schemas-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Endpoints that perform expensive computations launch long-running tasks. These endpoints return the task ID (a UUID) in the response body. After launching a task, periodically invoke the [Get a task](
  name: Benchling Tasks API
  phrasing_intents:
  - id: getTask
    intent: Get a single task
    question: How do I look up one task by its ID?
  - id: AgentTask.Get
    intent: Get an agent task
    question: How do I fetch an agent task?
  - id: BulkExport.Get
    intent: Check a bulk export task's status
    question: Has my bulk export finished?
  - id: BulkExportResults.Get
    intent: Download a bulk export's successful results
    question: Where do I download the data from a finished bulk export?
  - id: BulkTask.Get
    intent: Check the status of a bulk task
    question: Has my bulk task finished, and did it succeed or fail?
  - id: BulkErrors.Get
    intent: Get errors from a bulk task
    question: Which objects failed in my bulk task?
  - id: BulkSuccessfulResults.Get
    intent: Download a bulk task's successful results
    question: Where do I download the successful results of a bulk task?
  phrasing_ops: 7
  slug: benchling-tasks-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: View team objects.
  name: Benchling Teams API
  phrasing_intents:
  - id: listTeams
    intent: List teams
    question: Which teams exist in my Benchling organization?
  - id: createTeam
    intent: Create a team
    question: How do I create a new team for a group of users?
  - id: getTeam
    intent: Get a team
    question: What are the details of one team?
  - id: updateTeam
    intent: Update a team
    question: Can I rename an existing team?
  - id: listTeamMemberships
    intent: List memberships of a team
    question: Who are the members of a team?
  - id: createTeamMembership
    intent: Add a user to a team
    question: How do I add a user to a team?
  - id: deleteTeamMembership
    intent: Remove a user from a team
    question: How do I remove a user from a team?
  - id: getTeamMembership
    intent: Get a user's membership in a team
    question: What role does a user have in a team?
  phrasing_ops: 9
  slug: benchling-teams-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Manage user objects.
  name: Benchling Users API
  phrasing_intents:
  - id: listUsers
    intent: List users
    question: Who are the users in my Benchling tenant?
  - id: createUser
    intent: Create a user
    question: How do I add a new user to Benchling?
  - id: getUser
    intent: Get a user
    question: What are the details of a specific user?
  - id: updateUser
    intent: Update a user
    question: Can I change a user's email or suspend them?
  - id: getUserActivity
    intent: Get a user's last activity
    question: When did a user last log in?
  - id: getUserWarehouseLogins
    intent: List a user's warehouse credentials
    question: Which warehouse credentials does a user have?
  - id: bulkCreateUsers
    intent: Create many users at once
    question: Can I add a batch of users in one request?
  - id: bulkUpdateUsers
    intent: Update many users at once
    question: Can I update several users in a single request?
  phrasing_ops: 8
  slug: benchling-users-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Manage warehouse credentials.
  name: Benchling Warehouse API
  phrasing_intents:
  - id: createWarehouseCredentials
    intent: Generate temporary credentials for the Benchling Warehouse
    question: How do I get temporary credentials to connect to the Benchling warehouse?
  phrasing_ops: 1
  slug: benchling-warehouse-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Workflow flowchart config versions are versioned graphs of flowchart configurations.
  name: Benchling Workflow Flowchart Config Versions API
  phrasing_intents:
  - id: getWorkflowFlowchartConfigVersion
    intent: Get a flowchart config version
    question: How do I see the nodes and edges of a flowchart config version?
  phrasing_ops: 1
  slug: benchling-workflow-flowchart-config-versions-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Workflow flowcharts represent the nodes and edges that a flowchart is comprised of.
  name: Benchling Workflow Flowcharts API
  phrasing_intents:
  - id: listWorkflowFlowcharts
    intent: List workflow flowcharts
    question: Which workflow flowcharts exist in my account?
  - id: getWorkflowFlowchart
    intent: Get a workflow flowchart
    question: How do I view the nodes and edges of one workflow flowchart?
  phrasing_ops: 2
  slug: benchling-workflow-flowcharts-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Workflow outputs are outputs of a workflow task
  name: Benchling Workflow Outputs API
  phrasing_intents:
  - id: listWorkflowOutputs
    intent: List workflow outputs
    question: Which workflow outputs were created by a given user?
  - id: createWorkflowOutput
    intent: Create a workflow output
    question: How do I record the result of a workflow task as a workflow output?
  - id: getWorkflowOutput
    intent: Get a workflow output
    question: What fields does a specific workflow output contain?
  - id: updateWorkflowOutput
    intent: Update a workflow output
    question: Can I edit the fields of an existing workflow output?
  - id: archiveWorkflowOutputs
    intent: Archive workflow outputs
    question: How do I archive workflow outputs that are no longer needed?
  - id: bulkCreateWorkflowOutputs
    intent: Bulk create workflow outputs
    question: Can I create many workflow outputs for a workflow task at once?
  - id: bulkUpdateWorkflowOutputs
    intent: Bulk update workflow outputs
    question: Can I update several workflow outputs in one request?
  - id: unarchiveWorkflowOutputs
    intent: Unarchive workflow outputs
    question: How do I bring archived workflow outputs back?
  phrasing_ops: 8
  slug: benchling-workflow-outputs-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Workflow task groups are groups of workflow tasks of the same schema
  name: Benchling Workflow Task Groups API
  phrasing_intents:
  - id: listWorkflowTaskGroups
    intent: List workflow task groups
    question: Which workflow task groups are assigned to a given team?
  - id: createWorkflowTaskGroup
    intent: Create a workflow task group
    question: How do I create a new workflow task group from a schema?
  - id: getWorkflowTaskGroup
    intent: Get a workflow task group
    question: How do I look up one workflow task group by ID?
  - id: updateWorkflowTaskGroup
    intent: Update a workflow task group
    question: How do I change the name or watchers of a workflow task group?
  - id: archiveWorkflowTaskGroups
    intent: Archive workflow task groups
    question: How do I archive workflow task groups?
  - id: unarchiveWorkflowTaskGroups
    intent: Unarchive workflow task groups
    question: How do I restore archived workflow task groups?
  phrasing_ops: 6
  slug: benchling-workflow-task-groups-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Workflow tasks encapsulate a single unit of work
  name: Benchling Workflow Tasks API
  phrasing_intents:
  - id: listWorkflowTasks
    intent: List workflow tasks
    question: Which workflow tasks are assigned to a given user?
  - id: createWorkflowTask
    intent: Create a workflow task
    question: How do I create a new workflow task in a workflow group?
  - id: getWorkflowTask
    intent: Get a workflow task
    question: What fields and status does a specific workflow task have?
  - id: updateWorkflowTask
    intent: Update a workflow task
    question: How do I change the status of an existing workflow task?
  - id: copyWorkflowTask
    intent: Copy a workflow task
    question: Can I duplicate a workflow task with its fields and assignee?
  - id: archiveWorkflowTasks
    intent: Archive workflow tasks
    question: How do I archive workflow tasks?
  - id: bulkCopyWorkflowTasks
    intent: Copy several workflow tasks
    question: Can I duplicate a batch of workflow tasks at once?
  - id: bulkCreateWorkflowTasks
    intent: Create several workflow tasks
    question: How do I create many workflow tasks in one request?
  phrasing_ops: 10
  slug: benchling-workflow-tasks-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Represents an amino acid sequence in Benchling's molecular biology platform. An AaSequence stores the one-letter amino acid code string along with annotations marking functional regions, domains, or o
  name: Benchling Aa Sequence API
  phrasing_intents:
  - id: AaSequence.Create
    intent: Create an amino acid sequence
    question: How do I create a new protein sequence from its amino acids?
  - id: AaSequence.List
    intent: List amino acid sequences
    question: Which AA sequences match a given amino acid string?
  - id: AaSequence.Get
    intent: Get an amino acid sequence
    question: How do I fetch one amino acid sequence by its ID?
  - id: AaSequence.Update
    intent: Update an amino acid sequence
    question: How do I change the amino acids of an existing protein sequence?
  - id: AaSequence.annotations.List
    intent: List annotations on an amino acid sequence
    question: What annotations are on a given amino acid sequence?
  - id: AaSequence.authors.List
    intent: List authors of an amino acid sequence
    question: Who are the authors of a given amino acid sequence?
  - id: AaSequence.BatchCreate
    intent: Create several amino acid sequences at once
    question: Can I create many amino acid sequences in one request?
  - id: AaSequence.BatchUpdate
    intent: Update several amino acid sequences at once
    question: Can I update many amino acid sequences in a single transaction?
  phrasing_ops: 10
  slug: benchling-aasequence-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Defines the structure, field definitions, and configuration options for AA sequences.
  name: Benchling Aa Sequence Schema API
  phrasing_intents:
  - id: AaSequenceSchema.Create
    intent: Create an amino acid sequence schema
    question: How do I define a new amino acid sequence schema with its own field definitions?
  - id: AaSequenceSchema.List
    intent: List amino acid sequence schemas
    question: What amino acid sequence schemas do we have?
  - id: AaSequenceSchema.Get
    intent: Get an amino acid sequence schema
    question: What field definitions and constraints does a specific amino acid sequence schema have?
  - id: AaSequenceSchema.Update
    intent: Update an amino acid sequence schema
    question: How do I rename an existing amino acid sequence schema?
  - id: AaSequenceSchema.fieldDefinitions.List
    intent: List field definitions of a schema
    question: Which fields are defined in an amino acid sequence schema?
  - id: AaSequenceSchema.fieldsets.List
    intent: List fieldsets of a schema
    question: What fieldsets exist in an amino acid sequence schema?
  - id: AaSequenceSchema.validationRules.List
    intent: List validation rules of a schema
    question: Which validation rules apply to an amino acid sequence schema?
  - id: AaSequenceSchema.ApplyFieldset
    intent: Apply a fieldset to a sequence schema
    question: How do I apply a saved fieldset to an amino acid sequence schema?
  phrasing_ops: 18
  slug: benchling-aasequenceschema-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: The Agent API from Benchling — 1 operation(s) for agent.
  name: Benchling Agent API
  phrasing_intents:
  - id: Agent.Create
    intent: Start or continue a chat with an agent
    question: How do I start a chat with an agent and send it a message?
  phrasing_ops: 1
  slug: benchling-agent-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Operations for Analysis
  name: Benchling Analysis API
  phrasing_intents:
  - id: Analysis.Create
    intent: Create an analysis
    question: How do I create an analysis in Benchling?
  - id: Analysis.List
    intent: List analyses
    question: Which analyses do I have in Benchling?
  - id: Analysis.Get
    intent: Get an analysis
    question: How do I look up one analysis by ID?
  - id: Analysis.Update
    intent: Update an analysis
    question: How do I rename an analysis?
  - id: Analysis.steps.List
    intent: List an analysis's steps
    question: What steps make up an analysis?
  - id: Analysis.ApplyTemplate
    intent: Apply an automation template to an analysis
    question: How do I populate an analysis with a published automation template?
  - id: Analysis.BatchCreate
    intent: Create several analyses at once
    question: Can I create many analyses in one request?
  - id: Analysis.BatchUpdate
    intent: Update several analyses at once
    question: Can I update many analyses in one request?
  phrasing_ops: 11
  slug: benchling-analysis-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A reusable pipeline configuration that can be instantiated to create new Analysis objects. AnalysisTemplates define a complete data processing workflow with PipelineSteps (see `steps`) that can be par
  name: Benchling Analysis Template API
  phrasing_intents:
  - id: AnalysisTemplate.List
    intent: List analysis templates
    question: Which analysis templates are available for creating new analyses?
  - id: AnalysisTemplate.Get
    intent: Get an analysis template
    question: What steps and variables does a specific analysis template define?
  - id: AnalysisTemplate.archivableChildren.List
    intent: List archivable children of an analysis template
    question: Which archivable children does an analysis template have?
  - id: AnalysisTemplate.configVariables.List
    intent: List config variables of an analysis template
    question: What configuration variables can users set when applying an analysis template?
  - id: AnalysisTemplate.dataFrameVariables.List
    intent: List data frame variables of an analysis template
    question: Which data frame variables does an analysis template expose?
  - id: AnalysisTemplate.steps.List
    intent: List steps of an analysis template
    question: What pipeline steps make up an analysis template?
  phrasing_ops: 6
  slug: benchling-analysistemplate-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Defines a data frame placeholder within an AnalysisTemplate that users must provide when applying the template. Each variable specifies which PipelineStep input (replaceStep, replaceStepData, replaceS
  name: Benchling Analysis Template Data Frame Variable API
  phrasing_intents:
  - id: AnalysisTemplateDataFrameVariable.List
    intent: List data frame variables in an analysis template
    question: Which data frame variables does an analysis template expect?
  - id: AnalysisTemplateDataFrameVariable.Get
    intent: Get one data frame variable
    question: What column structure does a specific data frame variable expect?
  phrasing_ops: 2
  slug: benchling-analysistemplatedataframevariable-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Defines a configuration parameter within an AnalysisTemplate that users can customize when applying the template. Unlike AnalysisTemplateDataFrameVariable which handles data frame inputs, this type re
  name: Benchling Analysis Template Variable API
  phrasing_intents:
  - id: AnalysisTemplateVariable.List
    intent: List analysis template variables
    question: Which configuration variables are set on my analysis templates?
  - id: AnalysisTemplateVariable.Get
    intent: Get an analysis template variable
    question: What type and allowed values does a specific analysis template variable have?
  phrasing_ops: 2
  slug: benchling-analysistemplatevariable-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Represents a Benchling App canvas, an embedded UI surface that apps use to render custom interactive content within notebook entries, entry templates, assay runs, or app homepages. Each canvas belongs
  name: Benchling App Canvas API
  phrasing_intents:
  - id: AppCanvas.Create
    intent: Create an app canvas
    question: How do I attach a custom UI canvas to a resource in Benchling?
  - id: AppCanvas.Get
    intent: Get an app canvas
    question: What blocks and data does an app canvas contain?
  - id: AppCanvas.Update
    intent: Update an app canvas
    question: How do I change the blocks on an existing app canvas?
  - id: AppCanvas.BatchCreate
    intent: Create several app canvases in one request
    question: Can I create many app canvases in a single transaction?
  - id: AppCanvas.BatchUpdate
    intent: Update several app canvases in one request
    question: Can I update many app canvases in one request?
  - id: AppCanvas.BulkCreate
    intent: Import app canvases from a scratch file
    question: How do I bulk import app canvases from a scratch file?
  - id: AppCanvas.BulkUpdate
    intent: Import items into App Canvas
    question: How do I bulk import an attachment file into App Canvas?
  phrasing_ops: 7
  slug: benchling-appcanvas-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: 'Represents a configured value for a Benchling App on a specific tenant. Each config value has a path identifying its location in the configuration hierarchy and valueData containing the actual value. '
  name: Benchling App Config Value API
  phrasing_intents:
  - id: AppConfigValue.List
    intent: List app config values
    question: Which app config values have been changed recently?
  - id: AppConfigValue.Get
    intent: Get an app config value
    question: How do I read one app config value by ID?
  phrasing_ops: 2
  slug: benchling-appconfigvalue-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Represents a running or completed session for a Benchling App. App sessions track long-running app operations, providing status updates and user-facing messages. Each session belongs to a single app i
  name: Benchling App Session API
  phrasing_intents:
  - id: AppSession.Create
    intent: Create an app session
    question: How do I start a new app session for my app?
  - id: AppSession.List
    intent: List app sessions
    question: Which app sessions have I created?
  - id: AppSession.Get
    intent: Get an app session
    question: How do I read one app session's status and messages?
  - id: AppSession.Update
    intent: Update an app session
    question: How do I end an app session by setting its status?
  - id: AppSession.BatchCreate
    intent: Create app sessions in bulk
    question: Can I create many app sessions in one request?
  - id: AppSession.BatchUpdate
    intent: Save many app sessions at once
    question: Can I update several app sessions in one request?
  - id: AppSession.BulkCreate
    intent: Import app sessions from a scratch file
    question: How do I import a batch of app sessions from a scratch file?
  - id: AppSession.BulkUpdate
    intent: Update app sessions from a scratch file
    question: How do I update app sessions using a scratch file?
  phrasing_ops: 8
  slug: benchling-appsession-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Represents a molecular cloning assembly that combines multiple DNA fragments into complete constructs. Assemblies model the process of joining fragment sequences (such as genes, promoters, and termina
  name: Benchling Assembly API
  phrasing_intents:
  - id: Assembly.List
    intent: List assembly items
    question: Which assembly items have been archived?
  - id: Assembly.Get
    intent: Get an assembly item
    question: How do I look up one assembly item by its ID?
  phrasing_ops: 2
  slug: benchling-assembly-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A Box is a grid-based storage container in Benchling's inventory system, designed to hold multiple sample containers (tubes, vials, etc.) in an organized layout. Boxes have a defined capacity based on
  name: Benchling Box API
  phrasing_intents:
  - id: Box.Create
    intent: Create a storage box
    question: How do I create a storage box for storing samples?
  - id: Box.List
    intent: List storage boxes
    question: Which boxes are stored in a particular location?
  - id: Box.Get
    intent: Get a storage box
    question: What are the details of one storage box?
  - id: Box.Update
    intent: Update a storage box
    question: How do I change the barcode on a box?
  - id: Box.BatchCreate
    intent: Create several boxes in one request
    question: Can I create many boxes in a single transaction?
  - id: Box.BatchUpdate
    intent: Update several boxes in one request
    question: Can I update many boxes in one request?
  - id: Box.BulkCreate
    intent: Import boxes from a scratch file
    question: How do I import boxes from a spreadsheet file?
  - id: Box.BulkUpdate
    intent: Bulk update boxes from a scratch file
    question: How do I update boxes using a scratch file?
  phrasing_ops: 8
  slug: benchling-box-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Defines the structure and constraints for a category of Boxes in Benchling's inventory system. A BoxSchema specifies the grid dimensions (height and width) determining how many container positions the
  name: Benchling Box Schema API
  phrasing_intents:
  - id: BoxSchema.Create
    intent: Create a box schema
    question: How do I define a new box layout for storing containers?
  - id: BoxSchema.List
    intent: List box schemas
    question: Which box schemas have I defined for storing containers?
  - id: BoxSchema.Get
    intent: Get a box schema
    question: What are the dimensions and prefix of one box schema?
  - id: BoxSchema.Update
    intent: Update a box schema
    question: Can I change the barcode prefix on an existing box schema?
  - id: BoxSchema.fieldDefinitions.List
    intent: List a box schema's field definitions
    question: What field definitions belong to a box schema?
  - id: BoxSchema.BatchCreate
    intent: Create box schemas in bulk
    question: Can I create several box schemas in one request?
  - id: BoxSchema.BatchUpdate
    intent: Update box schemas in bulk
    question: Can I update many box schemas in a single request?
  - id: BoxSchema.BulkCreate
    intent: Import box schemas from a scratch file
    question: Can I import a batch of box schemas from a scratch file?
  phrasing_ops: 9
  slug: benchling-boxschema-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A Chart is a data visualization within Benchling. Charts can be created directly (for example, via APIs or the UI) or generated from other workflows. Charts store their configuration in a library-spec
  name: Benchling Chart API
  phrasing_intents:
  - id: Chart.Get
    intent: Get a chart
    question: How do I fetch a single chart by its ID?
  - id: Chart.Update
    intent: Rename or archive a chart
    question: Can I rename a chart I already created?
  - id: Chart.Create
    intent: Create a chart from a library
    question: How do I create a new chart from a library config?
  - id: Chart.List
    intent: List charts
    question: Which charts were created by a particular user?
  - id: Chart.BatchCreate
    intent: Create several charts in one request
    question: Can I create multiple charts in a single transaction?
  - id: Chart.BatchUpdate
    intent: Update several charts in one request
    question: Can I update many charts at once?
  - id: Chart.BulkCreate
    intent: Create charts from a scratch file
    question: How do I import a batch of charts from a scratch file?
  - id: Chart.BulkUpdate
    intent: Update charts from a scratch file
    question: Can I bulk update charts using a scratch file?
  phrasing_ops: 8
  slug: benchling-chart-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A Collaboration indicates that a Principal or Group is granted a Policy on a Resource. Some Collaborations represent Ownership, while others indicate that a Resource was shared with the Principal or G
  name: Benchling Collaboration API
  phrasing_intents:
  - id: Collaboration.Create
    intent: Grant a collaborator access to a resource
    question: How do I give a collaborator access to a Benchling resource?
  - id: Collaboration.List
    intent: List collaborations on a resource
    question: Who has access to a particular resource?
  - id: Collaboration.Delete
    intent: Revoke a collaboration
    question: How do I remove someone's access to a resource?
  - id: Collaboration.Get
    intent: Get a collaboration
    question: What access policy does a specific collaboration use?
  - id: Collaboration.Update
    intent: Change a collaboration's policy or auditor status
    question: Can I change the access policy on an existing collaboration?
  - id: Collaboration.BatchCreate
    intent: Grant access to many resources in one request
    question: Can I grant access to several resources in a single transaction?
  - id: Collaboration.BatchDelete
    intent: Revoke many collaborations in one request
    question: Can I revoke several collaborations at once?
  - id: Collaboration.BatchUpdate
    intent: Update many collaborations in one request
    question: Can I change the access policy on several collaborations at once?
  phrasing_ops: 10
  slug: benchling-collaboration-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Records a configuration import operation from one Benchling tenant to another. Each entry captures the source tenant, target organization, who performed the import, and an optional changelog URL docum
  name: Benchling Config Import History Entry API
  phrasing_intents:
  - id: ConfigImportHistoryEntry.List
    intent: List config import history entries
    question: Which configuration import history entries were created in a date range?
  - id: ConfigImportHistoryEntry.Get
    intent: Get a config import history entry
    question: How do I look up one config import history entry by ID?
  phrasing_ops: 2
  slug: benchling-configimporthistoryentry-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: 'A Container is a physical vessel (such as a tube, vial, or cryotube) that holds biological or chemical samples in Benchling''s inventory system. Containers track their contents (see ContainerContent), '
  name: Benchling Container API
  phrasing_intents:
  - id: Container.Create
    intent: Create a container
    question: How do I create a new container in Benchling?
  - id: Container.List
    intent: List containers
    question: Which containers are archived?
  - id: Container.Get
    intent: Get a container
    question: How do I look up one container by ID?
  - id: Container.Update
    intent: Update a container
    question: Can I rename a container or change its parent storage?
  - id: Container.RemoveContent
    intent: Remove content from a container
    question: How do I take an item out of a container?
  - id: Container.UpdateContentConcentration
    intent: Update a container's content concentration
    question: How do I set the concentration of content inside a container?
  - id: Container.BatchCreate
    intent: Create containers in one batch
    question: Can I create many containers in a single request?
  - id: Container.BatchUpdate
    intent: Update containers in one batch
    question: Can I update many containers in a single request?
  phrasing_ops: 12
  slug: benchling-container-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: 'Defines the structure and metadata for a category of Containers in Benchling''s inventory system. A `ContainerSchema` specifies the container type (e.g., "1.5mL Microcentrifuge Tube", "2mL Cryovial"), '
  name: Benchling Container Schema API
  phrasing_intents:
  - id: ContainerSchema.Create
    intent: Create a container schema
    question: How do I define a new container type for inventory barcodes?
  - id: ContainerSchema.List
    intent: List container schemas
    question: Which container schemas exist in my organization?
  - id: ContainerSchema.Get
    intent: Get a container schema
    question: What field definitions does a specific container schema have?
  - id: ContainerSchema.Update
    intent: Update a container schema
    question: How do I rename an existing container schema?
  - id: ContainerSchema.fieldDefinitions.List
    intent: List field definitions of a container schema
    question: What fields are defined on a container schema?
  - id: ContainerSchema.BatchCreate
    intent: Create several container schemas at once
    question: Can I create many container schemas in one request?
  - id: ContainerSchema.BatchUpdate
    intent: Update several container schemas at once
    question: Can I update many container schemas in a single request?
  - id: ContainerSchema.BulkCreate
    intent: Import container schemas from a file
    question: How do I import a large number of container schemas from a file?
  phrasing_ops: 9
  slug: benchling-containerschema-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A flexible, user-defined entity type in Benchling's Registry. Unlike specialized entity types such as DnaSequence or Molecule, CustomEntities allow organizations to model any kind of scientific or bus
  name: Benchling Custom Entity API
  phrasing_intents:
  - id: CustomEntity.Create
    intent: Create a custom entity
    question: How do I create a custom entity in a folder?
  - id: CustomEntity.List
    intent: List custom entities
    question: Which custom entities are in a folder?
  - id: CustomEntity.Get
    intent: Get a custom entity
    question: How do I look up one custom entity by ID?
  - id: CustomEntity.Update
    intent: Update a custom entity
    question: How do I rename an existing custom entity?
  - id: CustomEntity.authors.List
    intent: List authors of a custom entity
    question: Who are the authors of a custom entity?
  - id: CustomEntity.BatchCreate
    intent: Create several custom entities at once
    question: How do I create many custom entities in one request?
  - id: CustomEntity.BatchUpdate
    intent: Update several custom entities at once
    question: Can I update many custom entities in one change?
  - id: CustomEntity.BulkCreate
    intent: Import custom entities from a scratch file
    question: How do I import a batch of custom entities from a file?
  phrasing_ops: 9
  slug: benchling-customentity-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Operations for CustomEntitySchema
  name: Benchling Custom Entity Schema API
  phrasing_intents:
  - id: CustomEntitySchema.Create
    intent: Create a custom entity schema
    question: How do I define a new custom entity type for my organization?
  - id: CustomEntitySchema.List
    intent: List custom entity schemas
    question: Which custom entity schema definitions exist in my environment?
  - id: CustomEntitySchema.Get
    intent: Get a custom entity schema
    question: What field definitions and fieldsets does a particular custom entity schema have?
  - id: CustomEntitySchema.Update
    intent: Update a custom entity schema
    question: How do I rename an existing custom entity schema?
  - id: CustomEntitySchema.fieldDefinitions.List
    intent: List field definitions of a schema
    question: What fields are defined on a custom entity schema?
  - id: CustomEntitySchema.fieldsets.List
    intent: List fieldsets of a schema
    question: Which fieldsets are applied to a custom entity schema?
  - id: CustomEntitySchema.validationRules.List
    intent: List validation rules of a schema
    question: What validation rules apply to a custom entity schema?
  - id: CustomEntitySchema.ApplyFieldset
    intent: Apply a fieldset to a schema
    question: How do I apply a fieldset to a custom entity schema?
  phrasing_ops: 18
  slug: benchling-customentityschema-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: '`DataFrame` stores non-schematized tabular data, with Benchling-aware column types (see `DataFrameColumn`). Data frames are not searchable and lack their own permissions; rather, they are child object'
  name: Benchling Data Frame API
  phrasing_intents:
  - id: DataFrame.Create
    intent: Create a DataFrame from a scratch file
    question: How do I turn a CSV or TSV scratch file into a DataFrame?
  - id: DataFrame.Get
    intent: Get a DataFrame by ID
    question: How do I fetch one DataFrame by its ID?
  - id: DataFrame.BatchCreate
    intent: Create DataFrames in one transaction
    question: Can I create several DataFrames in a single request?
  - id: DataFrame.BulkCreate
    intent: Bulk import DataFrames from a scratch file
    question: How do I bulk import many DataFrames from a scratch file?
  - id: DataFrame.List
    intent: List DataFrames
    question: Which DataFrames were created after a certain date?
  phrasing_ops: 5
  slug: benchling-dataframe-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: '`Dataset` stores non-schematized tabular data, with Benchling-aware column types. Datasets are first-class, searchable, archivable folder items. A Dataset''s actual data is stored in a `DataFrame`.'
  name: Benchling Dataset API
  phrasing_intents:
  - id: Dataset.Create
    intent: Create a dataset from a data frame
    question: How do I create a dataset from a data frame in Benchling?
  - id: Dataset.List
    intent: List datasets
    question: Which datasets do I have in Benchling?
  - id: Dataset.Get
    intent: Get a dataset by ID
    question: How do I fetch one dataset by its ID?
  - id: Dataset.Update
    intent: Update a dataset
    question: How do I rename an existing dataset?
  - id: Dataset.BatchCreate
    intent: Create several datasets in one request
    question: Can I create many datasets in a single transaction?
  - id: Dataset.BatchUpdate
    intent: Update several datasets in one request
    question: Can I update many datasets in one request?
  - id: Dataset.BulkCreate
    intent: Import datasets from a scratch file
    question: How do I import a large number of datasets from a file?
  - id: Dataset.BulkUpdate
    intent: Bulk update datasets from a scratch file
    question: Can I bulk update datasets using a scratch file?
  phrasing_ops: 8
  slug: benchling-dataset-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Represents a short single-stranded DNA oligonucleotide in Benchling's molecular biology platform. DNA oligos are typically synthetic sequences used as primers for PCR, probes for hybridization assays,
  name: Benchling Dna Oligo API
  phrasing_intents:
  - id: DnaOligo.Create
    intent: Create a DNA oligo in a folder
    question: How do I add a new DNA oligo to a folder?
  - id: DnaOligo.List
    intent: List DNA oligos
    question: Which DNA oligos are in a folder or project?
  - id: DnaOligo.Get
    intent: Get a DNA oligo
    question: What sequence and annotations does one oligo have?
  - id: DnaOligo.Update
    intent: Update a DNA oligo
    question: How do I change an existing oligo's sequence?
  - id: DnaOligo.annotations.List
    intent: List annotations on an oligo
    question: What annotations are on a DNA oligo?
  - id: DnaOligo.authors.List
    intent: List authors of an oligo
    question: Who are the authors of a DNA oligo?
  - id: DnaOligo.modifiedNucleotides.List
    intent: List modified nucleotides on an oligo
    question: Which positions on an oligo have modified nucleotides?
  - id: DnaOligo.BatchCreate
    intent: Create several DNA oligos in one transaction
    question: Can I create many oligos in a single request that all succeed or all fail?
  phrasing_ops: 11
  slug: benchling-dnaoligo-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Defines the structure, field definitions, and configuration options for DNA oligos.
  name: Benchling Dna Oligo Schema API
  phrasing_intents:
  - id: DnaOligoSchema.Create
    intent: Create a DNA oligo schema
    question: How do I define a new DNA oligo schema with its own field definitions?
  - id: DnaOligoSchema.List
    intent: List DNA oligo schemas
    question: Which DNA oligo schemas exist in my organization?
  - id: DnaOligoSchema.Get
    intent: Get a DNA oligo schema
    question: What field definitions and fieldsets does a particular DNA oligo schema have?
  - id: DnaOligoSchema.Update
    intent: Update a DNA oligo schema
    question: How do I rename an existing DNA oligo schema?
  - id: DnaOligoSchema.fieldDefinitions.List
    intent: List field definitions of an oligo schema
    question: Which field definitions are on a DNA oligo schema?
  - id: DnaOligoSchema.fieldsets.List
    intent: List fieldsets of an oligo schema
    question: What fieldsets are defined on a DNA oligo schema?
  - id: DnaOligoSchema.validationRules.List
    intent: List validation rules of an oligo schema
    question: Which validation rules apply to a DNA oligo schema?
  - id: DnaOligoSchema.ApplyFieldset
    intent: Apply a fieldset to an oligo schema
    question: How do I add a fieldset to a DNA oligo schema?
  phrasing_ops: 18
  slug: benchling-dnaoligoschema-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Represents a DNA sequence in Benchling's molecular biology platform. A `DnaSequence` stores the nucleotide bases of the forward strand along with rich annotations for biological features such as genes
  name: Benchling Dna Sequence API
  phrasing_intents:
  - id: DnaSequence.Create
    intent: Create a DNA sequence
    question: How do I create a new DNA sequence from its bases?
  - id: DnaSequence.List
    intent: List DNA sequences
    question: Which DNA sequences are in a particular folder?
  - id: DnaSequence.Get
    intent: Get a DNA sequence
    question: What are the bases and annotations of one DNA sequence?
  - id: DnaSequence.Update
    intent: Update a DNA sequence
    question: How do I change the bases of an existing DNA sequence?
  - id: DnaSequence.annotations.List
    intent: List annotations on a DNA sequence
    question: What annotations are on a DNA sequence?
  - id: DnaSequence.authors.List
    intent: List authors of a DNA sequence
    question: Who are the authors of a DNA sequence?
  - id: DnaSequence.nucleotideAlignments.List
    intent: List nucleotide alignments to a DNA sequence
    question: Which sequences align to a given DNA sequence?
  - id: DnaSequence.parts.List
    intent: List parts of a DNA sequence
    question: What parts make up a DNA sequence?
  phrasing_ops: 14
  slug: benchling-dnasequence-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Defines the structure, field definitions, and configuration options for DNA sequences.
  name: Benchling Dna Sequence Schema API
  phrasing_intents:
  - id: DnaSequenceSchema.Create
    intent: Create a DNA sequence schema
    question: How do I define a new DNA sequence schema with its own item ID prefix?
  - id: DnaSequenceSchema.List
    intent: List DNA sequence schemas
    question: Which DNA sequence schemas are in my account?
  - id: DnaSequenceSchema.Get
    intent: Get a DNA sequence schema
    question: What item ID prefix and residue display setting does one DNA sequence schema have?
  - id: DnaSequenceSchema.Update
    intent: Update a DNA sequence schema
    question: How do I change the item ID prefix on an existing DNA sequence schema?
  - id: DnaSequenceSchema.fieldDefinitions.List
    intent: List a DNA sequence schema's field definitions
    question: What field definitions are on a DNA sequence schema?
  - id: DnaSequenceSchema.fieldsets.List
    intent: List a DNA sequence schema's fieldsets
    question: Which fieldsets are applied to a DNA sequence schema?
  - id: DnaSequenceSchema.validationRules.List
    intent: List a DNA sequence schema's validation rules
    question: What validation rules apply to a DNA sequence schema?
  - id: DnaSequenceSchema.ApplyFieldset
    intent: Apply a fieldset to a DNA sequence schema
    question: How do I apply a fieldset to a DNA sequence schema?
  phrasing_ops: 18
  slug: benchling-dnasequenceschema-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: The DocumentExport API from Benchling — 3 operation(s) for documentexport.
  name: Benchling Document Export API
  phrasing_intents:
  - id: DocumentExport.Create
    intent: Export a single item as a downloadable file
    question: How do I export a notebook entry or worksheet as a PDF or HTML file?
  - id: DocumentExport.Get
    intent: Check a document export task
    question: Has my document export finished?
  - id: DocumentExportDownload.Get
    intent: Download a completed document export
    question: How do I download the ZIP file from a finished document export?
  phrasing_ops: 3
  slug: benchling-documentexport-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Represents an ordered piece of content within an entry, template, subtemplate, or document. Each document part wraps one content block and records its container, version, and audit metadata.
  name: Benchling Document Part API
  phrasing_intents:
  - id: DocumentPartUnstructuredTable.Get
    intent: Get unstructured table content for a document part
    question: How do I read the rows of an unstructured table in a document part?
  - id: DocumentPartUnstructuredTable.Update
    intent: Update an unstructured table (deprecated)
    question: Can I still edit an unstructured table's column definitions and rows with the deprecated endpoint?
  - id: DocumentPart.List
    intent: List document part items
    question: Which document parts were modified after a certain date?
  - id: DocumentPart.Get
    intent: Get a document part by ID
    question: How do I fetch one document part by its ID?
  phrasing_ops: 4
  slug: benchling-documentpart-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A configurable list of predefined values used for standardizing data entry in schema fields. Dropdowns provide controlled vocabulary choices that ensure consistency when users fill out entity and obje
  name: Benchling Dropdown API
  phrasing_intents:
  - id: Dropdown.Create
    intent: Create a dropdown registry item
    question: How do I create a new dropdown with a set of options?
  - id: Dropdown.List
    intent: List items in a dropdown
    question: What items make up a dropdown list?
  - id: Dropdown.Get
    intent: Get a dropdown by ID
    question: How do I look up one dropdown item by its ID?
  - id: Dropdown.Update
    intent: Update a dropdown's options
    question: How do I add or remove options from an existing dropdown?
  - id: Dropdown.options.List
    intent: List a dropdown's options
    question: What options are in a given dropdown?
  - id: Dropdown.BatchCreate
    intent: Create several dropdowns in one request
    question: Can I create many dropdowns in a single transaction?
  - id: Dropdown.BatchUpdate
    intent: Update several dropdowns in one request
    question: Can I update many dropdowns in one transaction?
  - id: Dropdown.BulkCreate
    intent: Import dropdowns from a scratch file
    question: How do I bulk import dropdowns from a scratch file?
  phrasing_ops: 9
  slug: benchling-dropdown-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A schema field definition that links to a dropdown for value selection. The `linkDefinition` field references the `Dropdown` configuration that defines the available options. When `isMulti` is true, u
  name: Benchling Dropdown Link Field Definition API
  phrasing_intents:
  - id: DropdownLinkFieldDefinition.List
    intent: List dropdown link field definitions
    question: Which dropdown link field definitions exist in my Benchling app?
  - id: DropdownLinkFieldDefinition.Get
    intent: Get a dropdown link field definition
    question: How do I look up one dropdown link field definition by ID?
  phrasing_ops: 2
  slug: benchling-dropdownlinkfielddefinition-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: 'An individual selectable value within a Dropdown. Each DropdownOption represents one valid choice that users can select when populating a schema field configured with the parent Dropdown. Options can '
  name: Benchling Dropdown Option API
  phrasing_intents:
  - id: DropdownOption.List
    intent: List dropdown options (deprecated)
    question: How do I list the options in a dropdown using the deprecated dropdown option endpoint?
  - id: DropdownOption.Get
    intent: Get a single dropdown option by ID
    question: How do I look up one option in a dropdown list by its ID?
  phrasing_ops: 2
  slug: benchling-dropdownoption-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Defines the structure and behavior for a category of registered entities in Benchling. EntitySchemas specify the field definitions (see `fieldDefinitions` and `SchemaFieldDefinition`) that determine w
  name: Benchling Entity Schema API
  phrasing_intents:
  - id: EntitySchema.List
    intent: List entity schemas
    question: Which entity schemas exist in my Benchling account?
  - id: EntitySchema.Get
    intent: Get an entity schema
    question: How do I look up one entity schema by its ID?
  - id: EntitySchema.fieldDefinitions.List
    intent: List field definitions of an entity schema
    question: What field definitions make up an entity schema?
  - id: EntitySchema.validationRules.List
    intent: List validation rules of an entity schema
    question: Which validation rules apply to an entity schema?
  phrasing_ops: 4
  slug: benchling-entityschema-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: 'An Entry is the core document type in Benchling''s Electronic Lab Notebook (ELN), used by scientists to record experimental work and observations. Entries are organized into sections (days) containing '
  name: Benchling Entry API
  phrasing_intents:
  - id: Entry.Create
    intent: Create an entry in a folder
    question: How do I create a new entry in a Benchling folder?
  - id: Entry.List
    intent: List entry items
    question: Which entries are in a given schema?
  - id: Entry.Get
    intent: Get an entry by ID
    question: How do I fetch one entry's details?
  - id: Entry.Update
    intent: Update an entry
    question: How do I rename an entry or change its schema?
  - id: Entry.applicableReviewProcesses.List
    intent: List review processes for an entry
    question: Which review processes apply to an entry?
  - id: Entry.authors.List
    intent: List the authors of an entry
    question: Who are the authors of an entry?
  - id: Entry.parts.List
    intent: List the parts of an entry
    question: What document parts make up an entry?
  - id: Entry.BatchCreate
    intent: Create several entries at once
    question: Can I create many entries in one request?
  phrasing_ops: 11
  slug: benchling-entry-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Defines a schema that can be applied to Entries to add structured metadata through custom fields. Entry schemas allow organizations to standardize the information captured in notebook entries by defin
  name: Benchling Entry Schema API
  phrasing_intents:
  - id: EntrySchema.Create
    intent: Create an entry schema
    question: How do I create a new entry schema for my organization?
  - id: EntrySchema.List
    intent: List entry schemas
    question: Which entry schemas exist in our workspace?
  - id: EntrySchema.Get
    intent: Get an entry schema
    question: How do I look up one entry schema by its ID?
  - id: EntrySchema.Update
    intent: Update an entry schema
    question: How do I rename an existing entry schema?
  - id: EntrySchema.fieldDefinitions.List
    intent: List a schema's field definitions
    question: What fields does a given entry schema define?
  - id: EntrySchema.SetFieldDefinitions
    intent: Set a schema's field definitions
    question: How do I replace all the fields on an entry schema at once?
  - id: EntrySchema.BatchCreate
    intent: Create entry schemas in one transaction
    question: Can I create many entry schemas in a single request?
  - id: EntrySchema.BatchUpdate
    intent: Update entry schemas in one transaction
    question: Can I update several entry schemas in one request?
  phrasing_ops: 11
  slug: benchling-entryschema-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A reusable content block that can be inserted into `DocumentLike` objects. Subtemplates contain pre-defined note content (text, tables, etc.) that scientists commonly need to repeat across multiple en
  name: Benchling Entry Subtemplate API
  phrasing_intents:
  - id: EntrySubtemplate.List
    intent: List entry subtemplates
    question: Which entry subtemplates are set up for a particular entry template?
  - id: EntrySubtemplate.Get
    intent: Get an entry subtemplate
    question: How do I look up one entry subtemplate by its ID?
  - id: EntrySubtemplate.applicableReviewProcesses.List
    intent: List review processes for an entry subtemplate
    question: Which review processes apply to an entry subtemplate?
  - id: EntrySubtemplate.authors.List
    intent: List authors of an entry subtemplate
    question: Who are the authors of an entry subtemplate?
  phrasing_ops: 4
  slug: benchling-entrysubtemplate-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A template used to create new `DocumentLike` objects with pre-populated content and structure. `EntryTemplate`s contain boilerplate text, tables, placeholders, and other note content that provides a c
  name: Benchling Entry Template API
  phrasing_intents:
  - id: EntryTemplate.List
    intent: List entry templates
    question: Which entry templates are set up for my entries?
  - id: EntryTemplate.Get
    intent: Get an entry template
    question: How do I look up one entry template by ID?
  - id: EntryTemplate.applicableReviewProcesses.List
    intent: List review processes for an entry template
    question: Which review processes can be applied to an entry template?
  - id: EntryTemplate.authors.List
    intent: List authors of an entry template
    question: Who are the authors of an entry template?
  phrasing_ops: 4
  slug: benchling-entrytemplate-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Represents a restriction enzyme from Benchling's global catalog of commercially available enzymes. Restriction enzymes (also known as restriction endonucleases) are molecular scissors that recognize s
  name: Benchling Enzyme API
  phrasing_intents:
  - id: Enzyme.List
    intent: List restriction enzymes
    question: Which restriction enzymes are in my collection?
  - id: Enzyme.Get
    intent: Get a restriction enzyme
    question: What are the details of one restriction enzyme?
  - id: Enzyme.isoschizomers.List
    intent: List isoschizomers of an enzyme
    question: Which enzymes cut the same site as a given enzyme?
  phrasing_ops: 3
  slug: benchling-enzyme-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Represents a user-curated collection of restriction enzymes for molecular cloning workflows. EnzymeLists allow users and organizations to organize commonly used enzymes into named groups for easy acce
  name: Benchling Enzyme List API
  phrasing_intents:
  - id: EnzymeList.Create
    intent: Create a restriction enzyme list
    question: How do I create a new list of restriction enzymes?
  - id: EnzymeList.List
    intent: List restriction enzyme lists
    question: Which restriction enzyme lists have I created?
  - id: EnzymeList.Get
    intent: Get a restriction enzyme list
    question: What enzymes are in a particular restriction enzyme list?
  - id: EnzymeList.Update
    intent: Update a restriction enzyme list
    question: How do I rename an existing restriction enzyme list?
  - id: EnzymeList.enzymes.List
    intent: List the enzymes in an enzyme list
    question: Which restriction enzymes are in a given enzyme list?
  - id: EnzymeList.BatchCreate
    intent: Create several enzyme lists in one request
    question: Can I create many restriction enzyme lists in a single transaction?
  - id: EnzymeList.BatchUpdate
    intent: Update several enzyme lists in one request
    question: Can I update many restriction enzyme lists in one transaction?
  - id: EnzymeList.BulkCreate
    intent: Import enzyme lists from a scratch file
    question: How do I bulk import restriction enzyme lists from a file?
  phrasing_ops: 9
  slug: benchling-enzymelist-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Defines the structure, field definitions, and configuration options for Equipments.
  name: Benchling Equipment Schema API
  phrasing_intents:
  - id: EquipmentSchema.Create
    intent: Create an equipment schema
    question: How do I define a new equipment schema with its own item ID prefix?
  - id: EquipmentSchema.List
    intent: List equipment schema templates
    question: What lab equipment templates are available to new equipment records?
  - id: EquipmentSchema.Get
    intent: Get an equipment schema
    question: How do I look up one equipment schema by its ID?
  - id: EquipmentSchema.Update
    intent: Update an equipment schema
    question: How do I rename an equipment schema?
  - id: EquipmentSchema.fieldDefinitions.List
    intent: List field definitions of an equipment schema
    question: What field definitions are on a given equipment schema?
  - id: EquipmentSchema.fieldsets.List
    intent: List fieldsets of an equipment schema
    question: Which fieldsets are applied to an equipment schema?
  - id: EquipmentSchema.validationRules.List
    intent: List validation rules of an equipment schema
    question: What validation rules apply to an equipment schema?
  - id: EquipmentSchema.ApplyFieldset
    intent: Apply a fieldset to an equipment schema
    question: How do I apply a fieldset to an equipment schema?
  phrasing_ops: 18
  slug: benchling-equipmentschema-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Configures delivery of Benchling events to external systems via AWS EventBridge. Event subscriptions enable real-time integration by streaming events (such as entity creation, updates, or workflow sta
  name: Benchling Event Subscription API
  phrasing_intents:
  - id: EventSubscription.List
    intent: List event subscriptions
    question: Which event subscriptions are set up in Benchling?
  - id: EventSubscription.Get
    intent: Get an event subscription
    question: How do I look up one event subscription by ID?
  phrasing_ops: 2
  slug: benchling-eventsubscription-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Represents a reusable collection of biological features for auto-annotating nucleotide and AA sequences. FeatureLibraries enable users to define common sequence motifs (such as genes, promoters, termi
  name: Benchling Feature Library API
  phrasing_intents:
  - id: FeatureLibrary.Create
    intent: Create a feature library
    question: How do I create a new feature library?
  - id: FeatureLibrary.List
    intent: List feature libraries
    question: Which feature libraries do I have?
  - id: FeatureLibrary.Get
    intent: Get a feature library
    question: How do I look up one feature library by ID?
  - id: FeatureLibrary.Update
    intent: Update a feature library
    question: How do I rename or redescribe a feature library?
  - id: FeatureLibrary.features.List
    intent: List items in a feature library
    question: What items are in a feature library?
  - id: FeatureLibrary.BatchCreate
    intent: Create feature libraries in one transaction
    question: Can I create several feature libraries in a single request?
  - id: FeatureLibrary.BatchUpdate
    intent: Update feature libraries in one transaction
    question: Can I update several feature libraries in one request?
  - id: FeatureLibrary.BulkCreate
    intent: Import feature libraries from a scratch file
    question: How do I bulk import feature libraries from a scratch file?
  phrasing_ops: 9
  slug: benchling-featurelibrary-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Represents a single feature definition within a FeatureLibrary used for auto-annotation. Each item defines a searchable pattern (nucleotide or amino acid sequence), a feature type classification (such
  name: Benchling Feature Library Item API
  phrasing_intents:
  - id: FeatureLibraryItem.Create
    intent: Create a feature library item
    question: How do I add a new gene or promoter to a feature library?
  - id: FeatureLibraryItem.List
    intent: List feature library items
    question: Which items are in my feature library?
  - id: FeatureLibraryItem.Get
    intent: Get a feature library item
    question: How do I look up one feature library item by ID?
  - id: FeatureLibraryItem.Update
    intent: Update a feature library item
    question: Can I change the pattern of an existing feature library item?
  - id: FeatureLibraryItem.BatchCreate
    intent: Create several feature library items at once
    question: Can I add many feature library items in one request?
  - id: FeatureLibraryItem.BatchUpdate
    intent: Update several feature library items at once
    question: Can I update many feature library items in one request?
  - id: FeatureLibraryItem.BulkCreate
    intent: Import feature library items from a scratch file
    question: How do I import a large set of feature library items from a file?
  - id: FeatureLibraryItem.BulkUpdate
    intent: Bulk update feature library items from a scratch file
    question: Can I bulk update feature library items from a scratch file?
  phrasing_ops: 8
  slug: benchling-featurelibraryitem-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A tenant-defined schema interface (also known as a "Fieldset") that groups related fields to be shared across multiple schemas. Fieldsets are created and managed by tenant administrators and belong to
  name: Benchling Fieldset API
  phrasing_intents:
  - id: Fieldset.Create
    intent: Create a fieldset
    question: How do I create a reusable fieldset for DNA or protein sequences?
  - id: Fieldset.List
    intent: List fieldsets
    question: Which fieldset items have been modified since a date?
  - id: Fieldset.Get
    intent: Get a fieldset
    question: How do I look up one fieldset by its ID?
  - id: Fieldset.Update
    intent: Update a fieldset
    question: How do I rename an existing fieldset?
  - id: Fieldset.fieldDefinitions.List
    intent: List a fieldset's fields
    question: What fields are defined on a fieldset?
  - id: Fieldset.DeleteField
    intent: Delete a field from a fieldset
    question: How do I remove a field definition from a fieldset?
  - id: Fieldset.SetFieldDefinitions
    intent: Set a fieldset's fields
    question: How do I replace all fields on a fieldset at once?
  - id: Fieldset.BatchCreate
    intent: Create several fieldsets at once
    question: Can I create many fieldsets in one request?
  phrasing_ops: 12
  slug: benchling-fieldset-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A File represents an uploaded document or data file that is surfaced in Benchling's Data Catalog for discovery and organization. Files are primarily created through Benchling Connect (for external fil
  name: Benchling File API
  phrasing_intents:
  - id: File.Create
    intent: Create a file from a scratch file
    question: How do I upload a file into a folder from a scratch file?
  - id: File.List
    intent: List files in a folder
    question: Which files are in a particular folder?
  - id: File.Get
    intent: Get a file
    question: How do I look up one file by its ID?
  - id: File.Update
    intent: Rename or move a file
    question: How do I rename a file?
  - id: File.versions.List
    intent: List a file's published versions
    question: What versions of a file have been published?
  - id: File.versions.Get
    intent: Get a file version
    question: How do I fetch one published version of a file?
  - id: File.Revert
    intent: Revert a file to an earlier version
    question: How do I restore a file to an earlier published version?
  - id: File.BatchCreate
    intent: Create several files in one request
    question: Can I create many files in a single transaction?
  phrasing_ops: 11
  slug: benchling-file-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A hierarchical container for organizing entities, notebook entries, and other items within a Project. Folders support nested structures through parent-child relationships (see `parent`), enabling user
  name: Benchling Folder API
  phrasing_intents:
  - id: Folder.Create
    intent: Create a folder
    question: How do I create a folder inside a project?
  - id: Folder.List
    intent: List folders in a project
    question: Which folders are in a project?
  - id: Folder.Delete
    intent: Delete a folder
    question: How do I delete a folder?
  - id: Folder.Get
    intent: Get a folder
    question: What are the details of one folder?
  - id: Folder.Update
    intent: Rename or archive a folder
    question: How do I rename a folder?
  - id: Folder.children.List
    intent: List the items inside a folder
    question: What items are inside a folder?
  - id: Folder.Move
    intent: Move a folder into another folder
    question: How do I move a folder into a different parent folder?
  - id: Folder.BatchCreate
    intent: Create several folders in one request
    question: Can I create many folders at once?
  phrasing_ops: 12
  slug: benchling-folder-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A database of reference sequences used to characterize protein sequences via alignment.
  name: Benchling Germline API
  phrasing_intents:
  - id: Germline.List
    intent: List germline items
    question: Which germline items are available in my account?
  - id: Germline.Get
    intent: Get a germline item
    question: How do I fetch one germline item by ID?
  phrasing_ops: 2
  slug: benchling-germline-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Indicates that a Principal is a member of Group. Role indicates that the Principal is a member of a subgroup, such as Admins of the Group. Teams are the canonical example of a Group.
  name: Benchling Group Membership API
  phrasing_intents:
  - id: GroupMembership.Create
    intent: Add a member to a group
    question: How do I add a user to a group with a specific role?
  - id: GroupMembership.List
    intent: List group memberships
    question: Who are the members of a particular group?
  - id: GroupMembership.Delete
    intent: Remove a member from a group
    question: How do I remove a user from a group?
  - id: GroupMembership.Get
    intent: Get a group membership
    question: What role does a specific member hold in a group?
  - id: GroupMembership.Update
    intent: Change a member's role in a group
    question: Can I change a member's role in a group?
  - id: GroupMembership.BatchCreate
    intent: Add several members to a group in one call
    question: Can I add many members to a group in a single transaction?
  - id: GroupMembership.BatchDelete
    intent: Remove several group memberships at once
    question: Can I delete a batch of group memberships in one call?
  - id: GroupMembership.BatchUpdate
    intent: Change roles of several group members
    question: Can I update the roles of several members in a group in one request?
  phrasing_ops: 10
  slug: benchling-groupmembership-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A `LabelTemplate` defines the format for printing physical labels for inventory items, such as containers, plates, and boxes. Each template contains a template string, `zplTemplate`, that is populated
  name: Benchling Label Template API
  phrasing_intents:
  - id: LabelTemplate.List
    intent: List label templates
    question: Which label templates have I created?
  - id: LabelTemplate.Get
    intent: Get a label template
    question: How do I look up one label template by ID?
  phrasing_ops: 2
  slug: benchling-labeltemplate-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Represents a legacy (pre-App Store) Benchling App installation on a tenant. Legacy apps are configured directly with webhook URLs and configuration specs rather than through app definition versions. T
  name: Benchling Legacy App Installation API
  phrasing_intents:
  - id: LegacyAppInstallation.List
    intent: List legacy app installations
    question: Which legacy app installations have been archived?
  - id: LegacyAppInstallation.Get
    intent: Get a legacy app installation
    question: What are the details of one legacy app installation?
  - id: LegacyAppInstallation.configurationValues.List
    intent: List configuration values of a legacy app installation
    question: What configuration values does a legacy app installation hold?
  phrasing_ops: 3
  slug: benchling-legacyappinstallation-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A reusable parameter definition stored in the Parameter Library. LibraryParameterDefinitions allow organizations to standardize parameters used across multiple procedures by defining a name, descripti
  name: Benchling Library Parameter Definition API
  phrasing_intents:
  - id: LibraryParameterDefinition.Create
    intent: Create a parameter definition in the Parameter Library
    question: How do I add a new parameter definition to the Parameter Library?
  - id: LibraryParameterDefinition.List
    intent: List parameter definitions in the Parameter Library
    question: Which parameters are defined in my Parameter Library?
  - id: LibraryParameterDefinition.Get
    intent: Get one parameter definition by ID
    question: How do I look up a single parameter definition by its ID?
  - id: LibraryParameterDefinition.Update
    intent: Update a parameter definition
    question: How do I rename an existing parameter definition?
  - id: LibraryParameterDefinition.BatchCreate
    intent: Create several parameter definitions in one request
    question: Can I create many parameter definitions in a single synchronous request?
  - id: LibraryParameterDefinition.BatchUpdate
    intent: Update several parameter definitions in one request
    question: Can I update many parameter definitions in a single synchronous request?
  - id: LibraryParameterDefinition.BulkCreate
    intent: Import parameter definitions from a scratch file
    question: How do I import a batch of parameter definitions from a scratch file?
  - id: LibraryParameterDefinition.BulkUpdate
    intent: Update parameter definitions from a scratch file
    question: How do I update many parameter definitions from a scratch file?
  phrasing_ops: 8
  slug: benchling-libraryparameterdefinition-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: The limits API from Benchling — 1 operation(s) for limits.
  name: Benchling Limits API
  phrasing_intents:
  - id: Limits.Get
    intent: Get request count limits per tier
    question: What are the approximate request limits for each tier?
  phrasing_ops: 1
  slug: benchling-limits-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A Location represents a physical storage area in Benchling's inventory system, such as a freezer, refrigerator, shelf, room, or building. Locations form a hierarchy where each location can contain chi
  name: Benchling Location API
  phrasing_intents:
  - id: Location.Create
    intent: Create a storage location
    question: How do I add a new storage location with a barcode?
  - id: Location.List
    intent: List storage locations
    question: Which storage locations are archived?
  - id: Location.Get
    intent: Get a storage location
    question: What barcode and parent storage does a location have?
  - id: Location.Update
    intent: Update a storage location
    question: How do I change a location's barcode?
  - id: Location.BatchCreate
    intent: Create several storage locations at once
    question: Can I create many storage locations in one request?
  - id: Location.BatchUpdate
    intent: Update several storage locations at once
    question: Can I update many storage locations in one request?
  - id: Location.BulkCreate
    intent: Import storage locations from a scratch file
    question: How do I import a large list of storage locations from a file?
  - id: Location.BulkUpdate
    intent: Bulk update storage locations from a scratch file
    question: Can I bulk update existing storage locations from a scratch file?
  phrasing_ops: 8
  slug: benchling-location-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Defines the structure and metadata for a category of Locations in Benchling's inventory system. A LocationSchema specifies schema field definitions for capturing location-specific data (e.g., temperat
  name: Benchling Location Schema API
  phrasing_intents:
  - id: LocationSchema.Create
    intent: Create a location schema
    question: How do I create a schema for storing inventory locations?
  - id: LocationSchema.List
    intent: List location schemas
    question: Which location schemas exist in my organization?
  - id: LocationSchema.Get
    intent: Get a location schema
    question: What prefix and field definitions does one location schema have?
  - id: LocationSchema.Update
    intent: Update a location schema
    question: Can I change the barcode prefix on an existing location schema?
  - id: LocationSchema.fieldDefinitions.List
    intent: List field definitions of a location schema
    question: What field definitions make up a location schema?
  - id: LocationSchema.BatchCreate
    intent: Create several location schemas at once
    question: Can I create many location schemas in one request?
  - id: LocationSchema.BatchUpdate
    intent: Update several location schemas at once
    question: Can I update many location schemas in one request?
  - id: LocationSchema.BulkCreate
    intent: Import location schemas from a file
    question: Can I bulk import location schemas from a scratch file?
  phrasing_ops: 9
  slug: benchling-locationschema-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A MatrixPlate is a rack-style storage plate where Containers (tubes, vials) can be inserted into and removed from grid positions. Unlike FixedPlate or WellPlate where wells are permanently attached, M
  name: Benchling Matrix Plate API
  phrasing_intents:
  - id: MatrixPlate.Create
    intent: Create a matrix plate
    question: How do I create a new 96-well or 384-well plate for my experiments?
  - id: MatrixPlate.List
    intent: List matrix plates
    question: Which matrix plates are archived or unarchived?
  - id: MatrixPlate.Get
    intent: Get a matrix plate
    question: How do I look up one matrix plate by its ID?
  - id: MatrixPlate.Update
    intent: Update a matrix plate
    question: Can I change the barcode or name of an existing matrix plate?
  - id: MatrixPlate.BatchCreate
    intent: Create matrix plates in bulk
    question: How do I create several matrix plates in one request?
  - id: MatrixPlate.BatchUpdate
    intent: Update several matrix plates at once
    question: How do I update multiple matrix plates in one batch?
  - id: MatrixPlate.BulkCreate
    intent: Import plates from a scratch file
    question: How do I import a large batch of plates from a scratch file?
  - id: MatrixPlate.BulkUpdate
    intent: Bulk update plates from a scratch file
    question: Can I bulk update existing plates using a scratch file?
  phrasing_ops: 8
  slug: benchling-matrixplate-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: 'Defines the structure and constraints for a category of MatrixPlates in Benchling''s inventory system. A MatrixPlateSchema specifies the grid dimensions (height and width), an optional ContainerSchema '
  name: Benchling Matrix Plate Schema API
  phrasing_intents:
  - id: MatrixPlateSchema.Create
    intent: Create a matrix plate schema
    question: How do I define a new 96-well plate layout with its own barcode prefix?
  - id: MatrixPlateSchema.List
    intent: List matrix plate schemas
    question: Can I list the matrix plate schemes my lab uses?
  - id: MatrixPlateSchema.Get
    intent: Get a matrix plate schema
    question: What are the dimensions and prefix of one plate layout?
  - id: MatrixPlateSchema.Update
    intent: Update a matrix plate schema
    question: Can I change the barcode prefix of an existing plate layout?
  - id: MatrixPlateSchema.fieldDefinitions.List
    intent: List a plate schema's fields
    question: What fields are defined on a matrix plate schema?
  - id: MatrixPlateSchema.BatchCreate
    intent: Create several plate schemas at once
    question: Can I create many plate layouts in one request?
  - id: MatrixPlateSchema.BatchUpdate
    intent: Update several plate schemas at once
    question: Can I update many plate layouts in a single request?
  - id: MatrixPlateSchema.BulkCreate
    intent: Import plate schemas from a scratch file
    question: Can I bulk import plate layouts from a scratch file?
  phrasing_ops: 9
  slug: benchling-matrixplateschema-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A Mixture is a formulation entity in Benchling that represents a combination of ingredients with specified amounts. Mixtures are commonly used for buffers, media, reagent preparations, and other multi
  name: Benchling Mixture API
  phrasing_intents:
  - id: Mixture.List
    intent: List mixtures
    question: Which mixtures were created in a given project?
  - id: Mixture.Get
    intent: Get a mixture
    question: How do I fetch one mixture by its ID?
  - id: Mixture.authors.List
    intent: List the authors of a mixture
    question: Who are the authors of a given mixture?
  phrasing_ops: 3
  slug: benchling-mixture-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Defines the structure, field definitions, and configuration options for Mixtures.
  name: Benchling Mixture Schema API
  phrasing_intents:
  - id: MixtureSchema.Create
    intent: Create a mixture schema
    question: How do I define a new mixture schema for recipes?
  - id: MixtureSchema.List
    intent: List mixture schemas
    question: Which mixture schemas are defined for my lab?
  - id: MixtureSchema.Get
    intent: Get a mixture schema
    question: How do I look up one mixture schema by ID?
  - id: MixtureSchema.Update
    intent: Update a mixture schema
    question: Can I change the prefix of an existing mixture schema?
  - id: MixtureSchema.fieldDefinitions.List
    intent: List a mixture schema's field definitions
    question: What field definitions does a mixture schema have?
  - id: MixtureSchema.fieldsets.List
    intent: List a mixture schema's fieldsets
    question: Which fieldsets are applied to a mixture schema?
  - id: MixtureSchema.validationRules.List
    intent: List a mixture schema's validation rules
    question: What validation rules apply to a mixture schema?
  - id: MixtureSchema.ApplyFieldset
    intent: Apply a fieldset to a mixture schema
    question: How do I apply a fieldset to a mixture schema?
  phrasing_ops: 18
  slug: benchling-mixtureschema-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A Molecule represents a small molecule chemical compound in Benchling that is imported either as a MolFile or using SMILES (Simplified Molecular Input Line Entry System) notation. Molecules are regist
  name: Benchling Molecule API
  phrasing_intents:
  - id: Molecule.Create
    intent: Create a molecule from a structure
    question: How do I create a new molecule from its chemical structure?
  - id: Molecule.List
    intent: List molecules
    question: Which molecules were created in a project last month?
  - id: Molecule.Get
    intent: Get a molecule
    question: What is the chemical structure of a specific molecule?
  - id: Molecule.Update
    intent: Update a molecule
    question: How do I change the name or structure of an existing molecule?
  - id: Molecule.authors.List
    intent: List a molecule's authors
    question: Who are the authors of a given molecule?
  - id: Molecule.BatchCreate
    intent: Create several molecules in one request
    question: Can I create many molecules in a single batch request?
  - id: Molecule.BatchUpdate
    intent: Update several molecules in one request
    question: How do I update a batch of molecules in one call?
  - id: Molecule.BulkCreate
    intent: Import molecules from a scratch file
    question: How do I import a large batch of molecules from a file?
  phrasing_ops: 10
  slug: benchling-molecule-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Defines the structure, field definitions, and configuration options for Molecule schemas.
  name: Benchling Molecule Schema API
  phrasing_intents:
  - id: MoleculeSchema.Create
    intent: Create a molecule schema
    question: How do I define a new molecule schema with its own field definitions?
  - id: MoleculeSchema.List
    intent: List molecule schema items
    question: What molecule schemas have I saved?
  - id: MoleculeSchema.Get
    intent: Get a molecule schema
    question: What field definitions and fieldsets does one molecule schema have?
  - id: MoleculeSchema.Update
    intent: Update a molecule schema
    question: How do I change the description or icon of an existing molecule schema?
  - id: MoleculeSchema.fieldDefinitions.List
    intent: List a schema's field definitions
    question: What field definitions are set on a molecule schema?
  - id: MoleculeSchema.fieldsets.List
    intent: List a schema's fieldsets
    question: Which fieldsets are applied to a molecule schema?
  - id: MoleculeSchema.validationRules.List
    intent: List a schema's validation rules
    question: What validation rules apply to a molecule schema?
  - id: MoleculeSchema.ApplyFieldset
    intent: Apply a fieldset to a molecule schema
    question: How do I apply a fieldset to a molecule schema?
  phrasing_ops: 18
  slug: benchling-moleculeschema-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Represents a multiple sequence alignment of nucleotide sequences (DNA or RNA). Nucleotide alignments are used to compare sequence reads against a reference template for verification (see AlignmentType
  name: Benchling Nucleotide Alignment API
  phrasing_intents:
  - id: NucleotideAlignment.List
    intent: List nucleotide alignments
    question: Which nucleotide alignments match a given reference sequence?
  - id: NucleotideAlignment.Delete
    intent: Delete a nucleotide alignment
    question: How do I delete a nucleotide alignment?
  - id: NucleotideAlignment.Get
    intent: Get a nucleotide alignment
    question: How do I view one nucleotide alignment by ID?
  - id: NucleotideAlignment.alignedNucleotideSequences.List
    intent: List aligned sequences in an alignment
    question: Which aligned nucleotide sequences make up a nucleotide alignment?
  - id: NucleotideAlignment.BatchDelete
    intent: Delete several nucleotide alignments at once
    question: Can I delete many nucleotide alignments in one request?
  - id: NucleotideAlignment.CreateConsensusAlignment
    intent: Align sequences into a consensus alignment
    question: How do I align several sequences into a consensus alignment?
  - id: NucleotideAlignment.CreateTemplateAlignment
    intent: Align sequences against a template
    question: How do I align sequences against a reference template sequence?
  - id: NucleotideAlignment.CreateConsensusAlignment.Get
    intent: Check a consensus alignment task
    question: Is my consensus alignment task finished?
  phrasing_ops: 9
  slug: benchling-nucleotidealignment-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A building block component of modified oligonucleotides, representing a sugar, phosphate, or base subunit. Monomers are the chemical units that assemble to form nucleotides in therapeutic oligonucleot
  name: Benchling Nucleotide Monomer API
  phrasing_intents:
  - id: NucleotideMonomer.List
    intent: List nucleotide monomers
    question: Which nucleotide monomers are in my library?
  - id: NucleotideMonomer.Get
    intent: Get a nucleotide monomer
    question: How do I look up one nucleotide monomer by ID?
  phrasing_ops: 2
  slug: benchling-nucleotidemonomer-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: 'An oligo conjugate is a therapeutic modality consisting of a single-stranded oligonucleotide backbone with one or more attached conjugate molecules. Common examples include antisense oligonucleotides '
  name: Benchling Oligo Conjugate API
  phrasing_intents:
  - id: OligoConjugate.Create
    intent: Create an oligo conjugate
    question: How do I build a conjugate of oligonucleotides and proteins?
  - id: OligoConjugate.List
    intent: List oligo conjugates
    question: Which oligo conjugates have been created in a project?
  - id: OligoConjugate.Get
    intent: Get an oligo conjugate
    question: How do I look up one oligo conjugate by ID?
  - id: OligoConjugate.Update
    intent: Update an oligo conjugate
    question: Can I change the connections of an existing oligo conjugate?
  - id: OligoConjugate.authors.List
    intent: List authors of an oligo conjugate
    question: Who are the authors of a given oligo conjugate?
  - id: OligoConjugate.BatchCreate
    intent: Create several oligo conjugates at once
    question: Can I create many oligo conjugates in one request?
  - id: OligoConjugate.BatchUpdate
    intent: Update several oligo conjugates at once
    question: Can I update multiple oligo conjugates in a single request?
  - id: OligoConjugate.BulkCreate
    intent: Import oligo conjugates from a scratch file
    question: How do I import a batch of oligo conjugates from a file?
  phrasing_ops: 9
  slug: benchling-oligoconjugate-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Defines the structure, field definitions, and configuration options for Oligo Conjugates.
  name: Benchling Oligo Conjugate Schema API
  phrasing_intents:
  - id: OligoConjugateSchema.Create
    intent: Create an oligo conjugate schema
    question: How do I define a new schema for oligo-conjugated molecules?
  - id: OligoConjugateSchema.List
    intent: List oligo conjugate schemas
    question: What conjugate schemas are set up for oligo conjugates?
  - id: OligoConjugateSchema.Get
    intent: Get an oligo conjugate schema
    question: What field definitions and validation rules does a conjugate schema have?
  - id: OligoConjugateSchema.Update
    intent: Update an oligo conjugate schema
    question: How do I rename an existing oligo conjugate schema?
  - id: OligoConjugateSchema.fieldDefinitions.List
    intent: List field definitions of a conjugate schema
    question: What fields are defined on an oligo conjugate schema?
  - id: OligoConjugateSchema.fieldsets.List
    intent: List fieldsets of a conjugate schema
    question: Which fieldsets are applied to an oligo conjugate schema?
  - id: OligoConjugateSchema.validationRules.List
    intent: List validation rules of a conjugate schema
    question: What validation rules apply to an oligo conjugate schema?
  - id: OligoConjugateSchema.ApplyFieldset
    intent: Apply a fieldset to a conjugate schema
    question: How do I apply a fieldset to an oligo conjugate schema?
  phrasing_ops: 18
  slug: benchling-oligoconjugateschema-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: An oligo duplex is a therapeutic modality consisting of two complementary oligonucleotide strands (forward and reverse) with optional conjugate molecules attached to either strand. The classic example
  name: Benchling Oligo Duplex API
  phrasing_intents:
  - id: OligoDuplex.Create
    intent: Create an oligo duplex
    question: How do I create a DNA duplex from its component mapping and connections?
  - id: OligoDuplex.List
    intent: List oligo duplexes
    question: Which oligo duplexes have been created in a project recently?
  - id: OligoDuplex.Get
    intent: Get an oligo duplex
    question: How do I view one oligo duplex by its ID?
  - id: OligoDuplex.Update
    intent: Update an oligo duplex
    question: How do I change the duplex structure of an existing oligo duplex?
  - id: OligoDuplex.authors.List
    intent: List authors of an oligo duplex
    question: Who are the authors of a given oligo duplex?
  - id: OligoDuplex.BatchCreate
    intent: Create oligo duplexes in one batch
    question: Can I create many oligo duplexes in a single request?
  - id: OligoDuplex.BatchUpdate
    intent: Update oligo duplexes in one batch
    question: Can I update several oligo duplexes in a single request?
  - id: OligoDuplex.BulkCreate
    intent: Import oligo duplexes from a scratch file
    question: How do I import a large batch of oligo duplexes from a file?
  phrasing_ops: 9
  slug: benchling-oligoduplex-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Defines the structure, field definitions, and configuration options for Oligo Duplexes.
  name: Benchling Oligo Duplex Schema API
  phrasing_intents:
  - id: OligoDuplexSchema.Create
    intent: Create an oligo duplex schema
    question: How do I define a new oligo duplex schema with forward and reverse strand fields?
  - id: OligoDuplexSchema.List
    intent: List oligo duplex schemas
    question: What duplex schemas are archived versus unarchived?
  - id: OligoDuplexSchema.Get
    intent: Get an oligo duplex schema
    question: What fields and prefixes does a specific oligo duplex schema have?
  - id: OligoDuplexSchema.Update
    intent: Update an oligo duplex schema
    question: How do I rename an existing oligo duplex schema?
  - id: OligoDuplexSchema.fieldDefinitions.List
    intent: List field definitions of an oligo duplex schema
    question: Which field definitions are set on an oligo duplex schema?
  - id: OligoDuplexSchema.fieldsets.List
    intent: List fieldsets of an oligo duplex schema
    question: What fieldsets are applied to an oligo duplex schema?
  - id: OligoDuplexSchema.validationRules.List
    intent: List validation rules of an oligo duplex schema
    question: Which validation rules apply to an oligo duplex schema?
  - id: OligoDuplexSchema.ApplyFieldset
    intent: Apply a fieldset to an oligo duplex schema
    question: How do I apply a fieldset to an oligo duplex schema?
  phrasing_ops: 18
  slug: benchling-oligoduplexschema-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: 'Represents a group of users within Benchling, typically corresponding to a company, department, or research group. Organizations provide a many-to-many relationship between users—each user can belong '
  name: Benchling Organization API
  phrasing_intents:
  - id: Organization.Create
    intent: Create an organization
    question: How do I create a new organization?
  - id: Organization.List
    intent: List organizations
    question: Which organizations exist in Benchling?
  - id: Organization.Get
    intent: Get an organization
    question: What are the details of one organization?
  - id: Organization.Update
    intent: Rename an organization
    question: How do I rename an existing organization?
  - id: Organization.memberships.List
    intent: List an organization's memberships
    question: Who are the members of an organization?
  - id: Organization.BatchCreate
    intent: Create organizations in one batch
    question: Can I create several organizations in one request?
  - id: Organization.BatchUpdate
    intent: Update organizations in one batch
    question: Can I update several organizations in a single request?
  - id: Organization.BulkCreate
    intent: Import organizations from a scratch file
    question: How do I import many organizations from a scratch file?
  phrasing_ops: 9
  slug: benchling-organization-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Represents actual data attached to an input or output slot of a PipelineStep during execution. Each PipelineStepData corresponds to a defined data shape (input or output) on the step's configuration a
  name: Benchling Pipeline Step Data API
  phrasing_intents:
  - id: PipelineStepData.List
    intent: List pipeline step data
    question: Which pipeline step data items were created in a given time window?
  - id: PipelineStepData.Get
    intent: Get a pipeline step data item
    question: How do I look up one pipeline step data item by ID?
  phrasing_ops: 2
  slug: benchling-pipelinestepdata-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A Plate is a legacy unified type representing both well plates and tube racks in Benchling's inventory system. The type field (see PlateType) indicates whether this is a FIXED_PLATE (wells permanently
  name: Benchling Plate API
  phrasing_intents:
  - id: Plate.List
    intent: List legacy plate and tube rack items
    question: How do I find all the old-style plates and tube racks in my inventory?
  - id: Plate.Get
    intent: Get a legacy plate or tube rack
    question: How do I look up one legacy plate by ID?
  - id: Plate.wells.List
    intent: List the containers in a legacy plate
    question: Which containers are in a legacy plate?
  phrasing_ops: 3
  slug: benchling-plate-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A named plate design template backed by a scratch plate that lives in a template collection. Plate design templates allow scratch plates to be organized and reused as templates.
  name: Benchling Plate Design Template API
  phrasing_intents:
  - id: PlateDesignTemplate.Create
    intent: Create a plate design template
    question: How do I create a new plate design template from a plate record?
  - id: PlateDesignTemplate.List
    intent: List plate design templates
    question: Which plate design templates exist in my account?
  - id: PlateDesignTemplate.Get
    intent: Get a plate design template
    question: How do I look up one plate design template by ID?
  - id: PlateDesignTemplate.Update
    intent: Update a plate design template
    question: How do I rename an existing plate design template?
  - id: PlateDesignTemplate.BatchCreate
    intent: Create several plate design templates at once
    question: Can I create many plate design templates in one request?
  - id: PlateDesignTemplate.BatchUpdate
    intent: Update several plate design templates at once
    question: Can I update many plate design templates in a single request?
  - id: PlateDesignTemplate.BulkCreate
    intent: Import plate design templates from a scratch file
    question: How do I bulk import plate design templates from a scratch file?
  - id: PlateDesignTemplate.BulkUpdate
    intent: Bulk update plate design templates from a scratch file
    question: Can I bulk update plate design templates using a scratch file?
  phrasing_ops: 8
  slug: benchling-platedesigntemplate-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Defines the structure and constraints for a category of Plates in Benchling's inventory system. A PlateSchema specifies the grid dimensions (height and width), the plate type (see PlateType), and opti
  name: Benchling Plate Schema API
  phrasing_intents:
  - id: PlateSchema.List
    intent: List plate schemas
    question: What plate schemas are defined for my registry?
  - id: PlateSchema.Get
    intent: Get a plate schema
    question: How do I look up one plate schema by ID?
  - id: PlateSchema.fieldDefinitions.List
    intent: List a plate schema's field definitions
    question: Which custom fields are defined on a plate schema?
  phrasing_ops: 3
  slug: benchling-plateschema-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Defines a named set of permissions that can be assigned to users or groups through collaborations. Policies contain PolicyStatements that specify allowed actions on different item types. When a user i
  name: Benchling Policy API
  phrasing_intents:
  - id: Policy.List
    intent: List data policies
    question: Which data policies exist in my tenant?
  - id: Policy.Delete
    intent: Delete a data policy
    question: Can I delete a data policy I no longer use?
  - id: Policy.Get
    intent: Get a data policy by ID
    question: What are the details of one data policy?
  - id: Policy.Update
    intent: Rename or redescribe a data policy
    question: Can I rename a data policy?
  - id: Policy.AddPolicyStatements
    intent: Add statements to a data policy
    question: How do I grant a new action on a data type in a policy?
  - id: Policy.RemovePolicyStatements
    intent: Remove statements from a data policy
    question: Can I revoke a specific action on a data type in a policy?
  - id: Policy.BatchDelete
    intent: Delete several data policies at once
    question: Can I delete many data policies in one transaction?
  - id: Policy.BatchUpdate
    intent: Rename or redescribe many data policies at once
    question: Can I rename several data policies in one request?
  phrasing_ops: 10
  slug: benchling-policy-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Represents an execution of a Model Hub model against multiple data inputs (resulting in multiple Predictions). A PredictionBatch tracks the input configuration, execution status, and results. Each bat
  name: Benchling Prediction Batch API
  phrasing_intents:
  - id: PredictionBatch.Create
    intent: Create a prediction batch
    question: How do I run a batch of predictions on a set of molecules?
  - id: PredictionBatch.List
    intent: List prediction batches
    question: Which prediction batches have I created?
  - id: PredictionBatch.Get
    intent: Get a prediction batch
    question: How do I look up one prediction batch by ID?
  - id: PredictionBatch.predictionJobs.List
    intent: List prediction jobs in a batch
    question: What prediction jobs are in a prediction batch?
  - id: PredictionBatch.BatchCreate
    intent: Create several prediction batches at once
    question: Can I create many prediction batches in one request?
  - id: PredictionBatch.BulkCreate
    intent: Import items into a prediction batch
    question: How do I load a scratch file's items into a prediction batch?
  phrasing_ops: 6
  slug: benchling-predictionbatch-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Represents a single prediction within a PredictionBatch. Each PredictionJob captures the input configuration for one prediction and its association with input components (e.g., AA sequences, molecules
  name: Benchling Prediction Job API
  phrasing_intents:
  - id: PredictionJob.List
    intent: List prediction jobs
    question: Which prediction jobs have been run on a particular prediction batch?
  - id: PredictionJob.Get
    intent: Get a prediction job
    question: How do I check the status of one prediction job?
  phrasing_ops: 2
  slug: benchling-predictionjob-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A Printer represents a network-connected label printer configured in Benchling for printing barcode labels on inventory items. Printers are associated with a Registry and work with LabelTemplates to g
  name: Benchling Printer API
  phrasing_intents:
  - id: Printer.List
    intent: List printers
    question: Which printers are registered in Benchling?
  - id: Printer.Get
    intent: Get a printer
    question: How do I look up one printer by ID?
  phrasing_ops: 2
  slug: benchling-printer-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A reusable template that defines a structured experimental workflow. Procedures specify a sequence of method steps (see `ProcedureMethodDefinitionVersion`) connected in a flowchart (see `workflowFlowc
  name: Benchling Procedure API
  phrasing_intents:
  - id: Procedure.List
    intent: List procedures
    question: Which lab procedures have been archived?
  - id: Procedure.Get
    intent: Get a procedure
    question: How do I look up one procedure by its ID?
  phrasing_ops: 2
  slug: benchling-procedure-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: 'Contains the flowchart configuration for a Procedure or TemplateCollection. A ProcedureFlowchart acts as a container for flowchart versions (see `ProcedureFlowchartVersion`), tracking both the latest '
  name: Benchling Procedure Flowchart API
  phrasing_intents:
  - id: ProcedureFlowchart.List
    intent: List procedure flowcharts
    question: Which procedure flowcharts have I created?
  - id: ProcedureFlowchart.Get
    intent: Get a procedure flowchart
    question: How do I view one procedure flowchart?
  phrasing_ops: 2
  slug: benchling-procedureflowchart-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Represents a snapshot of a procedure's flowchart configuration at a specific point in time. The flowchart defines the structure of a procedure as a directed graph, where nodes represent method steps (
  name: Benchling Procedure Flowchart Config Version Proxy API
  phrasing_intents:
  - id: ProcedureFlowchartConfigVersionProxy.List
    intent: List procedure flowchart config versions
    question: Which flowchart config versions exist for a procedure?
  - id: ProcedureFlowchartConfigVersionProxy.Get
    intent: Get a procedure flowchart config version
    question: How do I look up one flowchart config version by ID?
  - id: ProcedureFlowchartConfigVersionProxy.nodes.List
    intent: List method steps in a flowchart config version
    question: What method steps make up a procedure's flowchart config version?
  phrasing_ops: 3
  slug: benchling-procedureflowchartconfigversionproxy-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: An immutable snapshot of a procedure's flowchart structure at a specific point in time. Each version contains the complete graph of method steps (see `nodes` and `ProcedureMethodDefinitionVersion`) an
  name: Benchling Procedure Flowchart Version API
  phrasing_intents:
  - id: ProcedureFlowchartVersion.List
    intent: List flowchart versions of a procedure
    question: What flowchart versions exist for a procedure?
  - id: ProcedureFlowchartVersion.Get
    intent: Get a procedure flowchart version
    question: How do I read one flowchart version of a procedure?
  - id: ProcedureFlowchartVersion.nodes.List
    intent: List the steps in a flowchart version
    question: What steps make up a procedure flowchart version?
  phrasing_ops: 3
  slug: benchling-procedureflowchartversion-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: 'A versioned method within a procedure flowchart. Methods are the building blocks of procedures, representing discrete experimental operations that scientists perform. Each method contains step groups '
  name: Benchling Procedure Method Definition Version API
  phrasing_intents:
  - id: ProcedureMethodDefinitionVersion.List
    intent: List procedure method definition versions
    question: Which versions of a procedure method definition have been created?
  - id: ProcedureMethodDefinitionVersion.Get
    intent: Get a procedure method definition version
    question: How do I look up one procedure method definition version by ID?
  phrasing_ops: 2
  slug: benchling-proceduremethoddefinitionversion-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: An instance of a method being executed within a procedure run. When a scientist runs a procedure, each method in the flowchart becomes a ProcedureMethodExecutionInstance that tracks the actual executi
  name: Benchling Procedure Method Execution Instance API
  phrasing_intents:
  - id: ProcedureMethodExecutionInstance.List
    intent: List procedure method execution instances
    question: Which procedure method executions were run in a given procedure run?
  - id: ProcedureMethodExecutionInstance.Get
    intent: Get a procedure method execution instance
    question: How do I look up one procedure method execution by ID?
  - id: ProcedureMethodExecutionInstance.dataParameterActualValues.List
    intent: List measured values of a procedure method execution
    question: What actual measurements were recorded for a procedure method execution?
  - id: ProcedureMethodExecutionInstance.dataParameterConfirmationValues.List
    intent: List confirmation values of a procedure method execution
    question: What values did the operator confirm for a procedure method execution?
  - id: ProcedureMethodExecutionInstance.dataParameterPlannedValues.List
    intent: List planned values of a procedure method execution
    question: What values were planned for a procedure method execution?
  - id: ProcedureMethodExecutionInstance.equipmentConfirmationValues.List
    intent: List equipment confirmation values
    question: What equipment did my technician confirm during an execution?
  - id: ProcedureMethodExecutionInstance.equipmentPlannedValues.List
    intent: List planned equipment values
    question: What equipment was planned, not yet confirmed, on an execution?
  - id: ProcedureMethodExecutionInstance.materialInputConfirmationValues.List
    intent: List material input confirmation values
    question: Which materials were actually used during a procedure execution?
  phrasing_ops: 10
  slug: benchling-proceduremethodexecutioninstance-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: 'Links two method execution instances across procedure runs to represent an intended connection within a study. This allows scientists to coordinate their analyses across runs, even when the flowchart '
  name: Benchling Procedure Method Execution Instance Association API
  phrasing_intents:
  - id: ProcedureMethodExecutionInstanceAssociation.Create
    intent: Link two procedure method execution instances
    question: How do I link a source procedure method execution to a target one?
  - id: ProcedureMethodExecutionInstanceAssociation.List
    intent: List procedure method execution instance associations
    question: Which procedure method execution instances are linked together?
  - id: ProcedureMethodExecutionInstanceAssociation.Delete
    intent: Delete a procedure method execution instance association
    question: How do I unlink two procedure method execution instances?
  - id: ProcedureMethodExecutionInstanceAssociation.Get
    intent: Get a procedure method execution instance association
    question: What source and target does a particular execution instance association connect?
  - id: ProcedureMethodExecutionInstanceAssociation.BatchCreate
    intent: Link several execution instances in one request
    question: Can I link many procedure method execution instances in a single transaction?
  - id: ProcedureMethodExecutionInstanceAssociation.BatchDelete
    intent: Delete several execution instance associations
    question: Can I unlink many procedure method execution instances at once?
  - id: ProcedureMethodExecutionInstanceAssociation.BulkCreate
    intent: Import execution instance associations from a scratch file
    question: Can I import a batch of procedure method execution instance associations from a scratch file?
  phrasing_ops: 7
  slug: benchling-proceduremethodexecutioninstanceassociation-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Represents a parameter entity within a procedure template. Parameters define the data, materials, or equipment that scientists interact with during procedure execution. The `parameterType` field class
  name: Benchling Procedure Parameter API
  phrasing_intents:
  - id: ProcedureParameter.List
    intent: List procedure parameters
    question: Which procedure parameters have been created recently?
  - id: ProcedureParameter.Get
    intent: Get a procedure parameter
    question: How do I look up one procedure parameter by ID?
  phrasing_ops: 2
  slug: benchling-procedureparameter-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: 'Records a scientist''s confirmation of a parameter value during procedure execution. When running a procedure, scientists confirm that inputs (such as materials, equipment, or data) match expectations '
  name: Benchling Procedure Parameter Confirmation Value API
  phrasing_intents:
  - id: ProcedureParameterConfirmationValue.List
    intent: List procedure parameter confirmation values
    question: Which values did a user confirm for a procedure parameter?
  - id: ProcedureParameterConfirmationValue.Get
    intent: Get a procedure parameter confirmation value
    question: How do I look up one parameter confirmation value by ID?
  phrasing_ops: 2
  slug: benchling-procedureparameterconfirmationvalue-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Records the actual measured or observed value for a parameter during procedure execution. Scientists enter measured values after performing an experimental step—for example, recording a temperature re
  name: Benchling Procedure Parameter Measured Value API
  phrasing_intents:
  - id: ProcedureParameterMeasuredValue.List
    intent: List measured values of a procedure parameter
    question: How do I pull the recorded values of a parameter from a procedure run?
  - id: ProcedureParameterMeasuredValue.Get
    intent: Get one measured value of a procedure parameter
    question: How do I fetch a single measured value from a procedure parameter?
  phrasing_ops: 2
  slug: benchling-procedureparametermeasuredvalue-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Stores the expected or planned value for a parameter, set during procedure setup or run planning. Used to specify anticipated inputs before execution begins—for example, the target concentration for a
  name: Benchling Procedure Parameter Planned Value API
  phrasing_intents:
  - id: ProcedureParameterPlannedValue.List
    intent: List planned values for procedure parameters
    question: What planned values were set for a procedure parameter?
  - id: ProcedureParameterPlannedValue.Get
    intent: Get a planned value for a procedure parameter
    question: What value was planned for a procedure parameter?
  phrasing_ops: 2
  slug: benchling-procedureparameterplannedvalue-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A versioned definition of a procedure parameter. Each version specifies the parameter's name, description, data type configuration (`dataType`), and how values are entered (`confirmationMethod`). Para
  name: Benchling Procedure Parameter Version API
  phrasing_intents:
  - id: ProcedureParameterVersion.List
    intent: List procedure parameter versions
    question: Which versions of a procedure parameter exist?
  - id: ProcedureParameterVersion.Get
    intent: Get a procedure parameter version
    question: How do I look up one version of a procedure parameter?
  phrasing_ops: 2
  slug: benchling-procedureparameterversion-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: An active execution of a procedure template. Created when scientists start running an experiment based on a `Procedure`. Contains experimental conditions (`conditions` via `ProcedureRunCondition`) and
  name: Benchling Procedure Run API
  phrasing_intents:
  - id: ProcedureRun.List
    intent: List procedure runs
    question: Which procedure runs have been run in my study?
  - id: ProcedureRun.Get
    intent: Get a procedure run
    question: How do I look up one procedure run by its ID?
  - id: ProcedureRun.conditions.List
    intent: List conditions of a procedure run
    question: What conditions were recorded during a procedure run?
  - id: ProcedureRun.methodExecutionInstances.List
    intent: List method executions in a procedure run
    question: Which method execution instances happened inside a procedure run?
  phrasing_ops: 4
  slug: benchling-procedurerun-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A ProcedureRunCondition represents a configuration of the methods of a Procedure that is being executed within a ProcedureRun. The values associated with the ProcedureRunCondition are not exposed on t
  name: Benchling Procedure Run Condition API
  phrasing_intents:
  - id: ProcedureRunCondition.List
    intent: List procedure run conditions
    question: Which procedure run conditions were created after a certain date?
  - id: ProcedureRunCondition.Get
    intent: Get a procedure run condition
    question: How do I look up one procedure run condition by its ID?
  - id: ProcedureRunCondition.procedureRunConditionReplicates.List
    intent: List replicates of a procedure run condition
    question: What replicates exist for a procedure run condition?
  phrasing_ops: 3
  slug: benchling-procedureruncondition-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A replicate of a `ProcedureRunCondition`, representing one execution of a condition's configuration. Scientists often run the same experimental condition multiple times to obtain statistically signifi
  name: Benchling Procedure Run Condition Replicate API
  phrasing_intents:
  - id: ProcedureRunConditionReplicate.List
    intent: List condition replicate records
    question: Which condition replicate records exist for a procedure run condition?
  - id: ProcedureRunConditionReplicate.Get
    intent: Get a condition replicate record
    question: What does one condition replicate record contain?
  phrasing_ops: 2
  slug: benchling-procedurerunconditionreplicate-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A draft experiment plan that can be promoted to a `ProcedureRun` for execution. Scientists use run plans to configure experimental conditions, parameter values, and replicates before starting an actua
  name: Benchling Procedure Run Plan API
  phrasing_intents:
  - id: ProcedureRunPlan.Create
    intent: Create a draft assay run plan
    question: How do I create a draft recipe or assay run plan in a study?
  - id: ProcedureRunPlan.List
    intent: List assay run plans
    question: Which assay run plans exist in my studies?
  - id: ProcedureRunPlan.Get
    intent: Get an assay run plan
    question: How do I view one assay run plan by ID?
  - id: ProcedureRunPlan.Update
    intent: Update an assay run plan
    question: Can I change the data entry mode of a run plan?
  - id: ProcedureRunPlan.procedureRunPlanConditions.List
    intent: List conditions in a run plan
    question: What conditions are in a particular assay run plan?
  - id: ProcedureRunPlan.Promote
    intent: Turn a run plan into an active run
    question: How do I turn a draft run plan into an active procedure run?
  - id: ProcedureRunPlan.BatchCreate
    intent: Create several run plans at once
    question: Can I create many assay run plans in one request?
  - id: ProcedureRunPlan.BatchUpdate
    intent: Update several run plans at once
    question: Can I update many run plans in a single request?
  phrasing_ops: 12
  slug: benchling-procedurerunplan-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A planned experimental condition within a `ProcedureRunPlan`, representing how a procedure's methods will be configured when the plan is promoted to an actual `ProcedureRun`. Each condition contains p
  name: Benchling Procedure Run Plan Condition API
  phrasing_intents:
  - id: ProcedureRunPlanCondition.Create
    intent: Create a condition in a run plan
    question: How do I add a new condition to a procedure run plan?
  - id: ProcedureRunPlanCondition.List
    intent: List conditions in a run plan
    question: Which conditions are defined in a procedure run plan?
  - id: ProcedureRunPlanCondition.Get
    intent: Get one run plan condition
    question: What replicates and parameters does a specific run plan condition have?
  - id: ProcedureRunPlanCondition.Update
    intent: Update a condition in a draft run plan
    question: How do I rename a condition in a draft procedure run plan?
  - id: ProcedureRunPlanCondition.BatchCreate
    intent: Create several run plan conditions at once
    question: Can I create many run plan conditions in a single request?
  - id: ProcedureRunPlanCondition.BatchUpdate
    intent: Update several run plan conditions at once
    question: Can I update many run plan conditions in one request?
  - id: ProcedureRunPlanCondition.BulkCreate
    intent: Import run plan conditions from a scratch file
    question: Can I bulk import run plan conditions from a scratch file?
  - id: ProcedureRunPlanCondition.BulkUpdate
    intent: Bulk update run plan conditions
    question: How do I update many run plan conditions in one request?
  phrasing_ops: 8
  slug: benchling-procedurerunplancondition-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A versioned definition of a procedure step within a procedure flowchart. Steps represent documentation or instructions that guide scientists through a procedure but do not collect data—they differ fro
  name: Benchling Procedure Step Definition Version API
  phrasing_intents:
  - id: ProcedureStepDefinitionVersion.List
    intent: List procedure step definition versions
    question: Which versions of a procedure step definition exist?
  - id: ProcedureStepDefinitionVersion.Get
    intent: Get a procedure step definition version
    question: How do I look up one version of a procedure step definition?
  phrasing_ops: 2
  slug: benchling-procedurestepdefinitionversion-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: An execution instance of a procedure step within a `ProcedureMethodExecutionInstance`. Created when a procedure run is started, representing a step where scientists can document their work. The `docum
  name: Benchling Procedure Step Execution Instance API
  phrasing_intents:
  - id: ProcedureStepExecutionInstance.List
    intent: List procedure step execution instances
    question: Which steps in a procedure method execution were run?
  - id: ProcedureStepExecutionInstance.Get
    intent: Get a procedure step execution instance
    question: What happened in a specific procedure step execution instance?
  phrasing_ops: 2
  slug: benchling-procedurestepexecutioninstance-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A top-level organizational container in Benchling that groups related work and controls access permissions. Projects contain Folders (see `Folder`) which in turn hold entities, notebook entries, and o
  name: Benchling Project API
  phrasing_intents:
  - id: Project.Create
    intent: Create a project
    question: How do I create a new project owned by a specific user?
  - id: Project.List
    intent: List projects
    question: Which projects have been modified recently?
  - id: Project.Get
    intent: Get a project
    question: How do I look up one project by its ID?
  - id: Project.Update
    intent: Update a project
    question: How do I rename an existing project?
  - id: Project.collaborations.List
    intent: List a project's collaborations
    question: Who has access to a given project and when were they added?
  - id: Project.reviewProcesses.List
    intent: List a project's review processes
    question: Which review processes are attached to a project?
  - id: Project.BatchCreate
    intent: Create several projects in one request
    question: Can I create many projects in a single transaction?
  - id: Project.BatchUpdate
    intent: Update several projects in one request
    question: Can I update many projects in one request?
  phrasing_ops: 10
  slug: benchling-project-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A Protein is a complex biomolecule entity in Benchling representing immunoglobulins or related therapeutic proteins like T-cell receptors. Proteins are defined by an `ProteinFormat` that specifies the
  name: Benchling Protein API
  phrasing_intents:
  - id: Protein.Create
    intent: Create a protein
    question: How do I create a new protein from its chains and domains?
  - id: Protein.List
    intent: List proteins
    question: Which proteins were created in a folder last month?
  - id: Protein.Get
    intent: Get a protein
    question: How do I fetch one protein by its ID?
  - id: Protein.Update
    intent: Update a protein
    question: Can I rename an existing protein?
  - id: Protein.authors.List
    intent: List a protein's authors
    question: Who are the authors of a given protein?
  - id: Protein.fullHistory.List
    intent: List a protein's full version history
    question: How do I see every version of a protein, including old ones?
  - id: Protein.history.List
    intent: List a protein's version history entries
    question: How do I page through the version items recorded for a protein?
  - id: Protein.BatchCreate
    intent: Create proteins in one batch
    question: Can I create many proteins in a single transaction?
  phrasing_ops: 14
  slug: benchling-protein-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A ProteinFormat defines the structural template for a class of proteins, specifying the arrangement of chains and domains. Formats can be built-in (e.g., IgG1, Fab, scFv) or custom-defined by users.
  name: Benchling Protein Format API
  phrasing_intents:
  - id: ProteinFormat.Create
    intent: Create a protein format
    question: How do I add a new protein format for my protein sequences?
  - id: ProteinFormat.List
    intent: List protein formats
    question: Which protein formats are defined in my account?
  - id: ProteinFormat.Get
    intent: Get a protein format
    question: How do I look up one protein format by ID?
  - id: ProteinFormat.Update
    intent: Update a protein format
    question: Can I rename an existing protein format?
  - id: ProteinFormat.BatchCreate
    intent: Create protein formats in bulk
    question: Can I create several protein formats in one request?
  - id: ProteinFormat.BatchUpdate
    intent: Update protein formats in bulk
    question: Can I update many protein formats in a single request?
  - id: ProteinFormat.BulkCreate
    intent: Import protein formats from a scratch file
    question: How do I import protein formats from a scratch file?
  - id: ProteinFormat.BulkUpdate
    intent: Update protein formats from a scratch file
    question: How do I update existing protein formats from a scratch file?
  phrasing_ops: 8
  slug: benchling-proteinformat-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Defines the structure, field definitions, and configuration options for Proteins.
  name: Benchling Protein Schema API
  phrasing_intents:
  - id: ProteinSchema.Create
    intent: Create a protein schema
    question: How do I define a new protein schema for my organization?
  - id: ProteinSchema.List
    intent: List protein schemas
    question: Which protein schemas exist in my organization?
  - id: ProteinSchema.Get
    intent: Get a protein schema
    question: How do I look up one protein schema by ID?
  - id: ProteinSchema.Update
    intent: Update a protein schema
    question: How do I rename an existing protein schema?
  - id: ProteinSchema.fieldDefinitions.List
    intent: List a protein schema's field definitions
    question: What fields are defined on a protein schema?
  - id: ProteinSchema.fieldsets.List
    intent: List a protein schema's fieldsets
    question: Which fieldsets are applied to a protein schema?
  - id: ProteinSchema.validationRules.List
    intent: List a protein schema's validation rules
    question: What validation rules are defined on a protein schema?
  - id: ProteinSchema.ApplyFieldset
    intent: Apply a fieldset to a protein schema
    question: How do I apply a fieldset to a protein schema?
  phrasing_ops: 18
  slug: benchling-proteinschema-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A historical snapshot of an `Protein` at a specific point in time, preserving the complete structural state including domains, chains, and HELM notation. Protein versions form a lineage that tracks ch
  name: Benchling Protein Version API
  phrasing_intents:
  - id: ProteinVersion.List
    intent: List protein version history
    question: How do I see the history of a protein version?
  - id: ProteinVersion.Get
    intent: Get a protein version
    question: How do I look up one protein version by ID?
  phrasing_ops: 2
  slug: benchling-proteinversion-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A Chemical Reaction is a process where molecules are transformed into new molecules.
  name: Benchling Reaction API
  phrasing_intents:
  - id: Reaction.List
    intent: List reactions
    question: Which reactions do I have in Benchling?
  - id: Reaction.Get
    intent: Get a reaction
    question: How do I look up one reaction by its ID?
  - id: Reaction.Update
    intent: Archive or unarchive a reaction
    question: How do I archive a reaction?
  - id: Reaction.authors.List
    intent: List the authors of a reaction
    question: Who are the authors of a reaction?
  - id: Reaction.BatchUpdate
    intent: Archive or unarchive many reactions at once
    question: Can I archive several reactions in one request?
  - id: Reaction.BulkUpdate
    intent: Import reactions from a scratch file
    question: How do I bulk import reactions from a scratch file?
  phrasing_ops: 6
  slug: benchling-reaction-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A reusable template that defines the structure and configuration for requests in Benchling. Also known as a "Request Template" in the UI. Each RequestV2Definition specifies a `templateDocument` that s
  name: Benchling Request V2 Definition API
  phrasing_intents:
  - id: RequestV2Definition.Create
    intent: Create a request template
    question: How do I create a request template for my workflows?
  - id: RequestV2Definition.List
    intent: List request templates
    question: Which request templates are in my account?
  - id: RequestV2Definition.Get
    intent: Get a request template
    question: How do I look up one request template by ID?
  - id: RequestV2Definition.Update
    intent: Update a request template
    question: Can I change the prefix on an existing request template?
  - id: RequestV2Definition.BatchCreate
    intent: Create many request templates in one transaction
    question: Can I create several request templates in one batch?
  - id: RequestV2Definition.BatchUpdate
    intent: Update many request templates in one transaction
    question: Can I update several request templates in one change?
  - id: RequestV2Definition.BulkCreate
    intent: Import request templates from a scratch file
    question: How do I import request templates from a scratch file?
  - id: RequestV2Definition.BulkUpdate
    intent: Bulk update request templates from a scratch file
    question: Can I bulk update existing request templates from a scratch file?
  phrasing_ops: 8
  slug: benchling-requestv2definition-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A workflow request submitted from a `RequestV2Definition` (known as "Request Template" in the UI). When a request is submitted (status transitions to SENT), a `WorkflowTaskGroup` is automatically crea
  name: Benchling Request V2 Submission API
  phrasing_intents:
  - id: RequestV2Submission.List
    intent: List request v2 submissions
    question: Which request v2 submissions were created in the last month?
  - id: RequestV2Submission.Get
    intent: Get a request v2 submission
    question: How do I look up one request v2 submission by ID?
  - id: RequestV2Submission.authors.List
    intent: List authors of a request v2 submission
    question: Who are the authors on a request v2 submission?
  phrasing_ops: 3
  slug: benchling-requestv2submission-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A Result represents a single row of experimental measurement data in Benchling's lab automation system. Results conform to a ResultSchema that defines their field structure, enabling standardized capt
  name: Benchling Result API
  phrasing_intents:
  - id: Result.Create
    intent: Create a result in a project
    question: How do I add a new result to a project?
  - id: Result.List
    intent: List results in a project
    question: Which results are in a project?
  - id: Result.Get
    intent: Get a result by ID
    question: How do I fetch one result by its ID?
  - id: Result.Update
    intent: Update a result
    question: How do I archive a result?
  - id: Result.BatchCreate
    intent: Create many results in one transaction
    question: Can I create several results in a single request?
  - id: Result.BatchUpdate
    intent: Update many results in one transaction
    question: Can I update several results in a single request?
  - id: Result.BulkCreate
    intent: Import results from a scratch file
    question: How do I import results from a scratch file?
  - id: Result.BulkUpdate
    intent: Bulk update results from a scratch file
    question: How do I bulk update results from a scratch file?
  phrasing_ops: 8
  slug: benchling-result-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Defines the structure and metadata fields for a category of assay Results in Benchling's lab automation system. A ResultSchema specifies the field definitions that capture measurement data, calculated
  name: Benchling Result Schema API
  phrasing_intents:
  - id: ResultSchema.Create
    intent: Create a result schema
    question: How do I define a new result schema with its own metadata fields?
  - id: ResultSchema.List
    intent: List result schemas
    question: Which result schemas exist in my organization?
  - id: ResultSchema.Get
    intent: Get a result schema
    question: How do I look up one result schema by ID?
  - id: ResultSchema.Update
    intent: Update a result schema
    question: How do I rename an existing result schema?
  - id: ResultSchema.fieldDefinitions.List
    intent: List field definitions of a result schema
    question: What field types and choices make up a result schema?
  - id: ResultSchema.SetFieldDefinitions
    intent: Set a result schema's field definitions
    question: How do I replace all field definitions on a result schema at once?
  - id: ResultSchema.BatchCreate
    intent: Create many result schemas in one transaction
    question: How do I create several result schemas in a single request?
  - id: ResultSchema.BatchUpdate
    intent: Update many result schemas in one transaction
    question: Can I update several result schemas in a single atomic request?
  phrasing_ops: 11
  slug: benchling-resultschema-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Represents an active or completed review of a reviewable item such as an Entry or StageEntry. A Review tracks the overall status, the assigned reviewers (see `Reviewer`), and links back to the reviewa
  name: Benchling Review API
  phrasing_intents:
  - id: Review.List
    intent: List review items
    question: Which review items have been created since a given date?
  - id: Review.Get
    intent: Get a review item
    question: How do I fetch one review item by its ID?
  - id: Review.reviewHistory.List
    intent: List a review's change history
    question: What changes have been made to a review over time?
  phrasing_ops: 3
  slug: benchling-review-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Represents a single action taken within a review. ReviewChanges form an ordered history of all changes made to a review, including status transitions, reviewer assignments, and comments. Each ReviewCh
  name: Benchling Review Change API
  phrasing_intents:
  - id: ReviewChange.List
    intent: List review change items
    question: What changes have been made across my reviews?
  - id: ReviewChange.Get
    intent: Get a review change
    question: What did a reviewer change in a review change?
  phrasing_ops: 2
  slug: benchling-reviewchange-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Defines a review process configuration that specifies how entries and other reviewable items should be reviewed. A ReviewProcess belongs to an Organization and can be associated with one or more Proje
  name: Benchling Review Process API
  phrasing_intents:
  - id: ReviewProcess.List
    intent: List review processes
    question: Which review processes are set up in my Benchling account?
  - id: ReviewProcess.Get
    intent: Get a review process
    question: What are the details of one review process?
  - id: ReviewProcess.projects.List
    intent: List projects in a review process
    question: Which projects are attached to a review process?
  phrasing_ops: 3
  slug: benchling-reviewprocess-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A single stage within a ReviewProcess that defines a required step in the review workflow. Each stage specifies what action reviewers must take (see `ReviewProcessActionType`), who is eligible to be a
  name: Benchling Review Process Stage API
  phrasing_intents:
  - id: ReviewProcessStage.List
    intent: List review process stages
    question: Which review stages are defined in my review processes?
  - id: ReviewProcessStage.Get
    intent: Get a review process stage
    question: How do I look up one review stage by ID?
  phrasing_ops: 2
  slug: benchling-reviewprocessstage-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Represents a short single-stranded RNA oligonucleotide in Benchling's molecular biology platform. RNA oligos are synthetic sequences used in applications such as RNA interference (siRNA, shRNA), antis
  name: Benchling Rna Oligo API
  phrasing_intents:
  - id: RnaOligo.Create
    intent: Create an RNA oligo
    question: How do I create an RNA oligo from its bases in a folder?
  - id: RnaOligo.List
    intent: List RNA oligos
    question: Which RNA oligos are in a particular folder?
  - id: RnaOligo.Get
    intent: Get an RNA oligo
    question: How do I look up one RNA oligo by ID?
  - id: RnaOligo.Update
    intent: Update an RNA oligo
    question: How do I change the sequence of an existing RNA oligo?
  - id: RnaOligo.annotations.List
    intent: List annotations on an RNA oligo
    question: What annotations are on a given RNA oligo?
  - id: RnaOligo.authors.List
    intent: List authors of an RNA oligo
    question: Who are the authors of a given RNA oligo?
  - id: RnaOligo.modifiedNucleotides.List
    intent: List modified nucleotides on an RNA oligo
    question: Which modified nucleotides are in a given RNA oligo?
  - id: RnaOligo.BatchCreate
    intent: Create several RNA oligos in one transaction
    question: Can I create many RNA oligos in one synchronous request?
  phrasing_ops: 11
  slug: benchling-rnaoligo-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Defines the structure, field definitions, and configuration options for RNA oligos.
  name: Benchling Rna Oligo Schema API
  phrasing_intents:
  - id: RnaOligoSchema.Create
    intent: Create an RNA oligo schema
    question: How do I define a new RNA oligo schema with its own item ID prefix?
  - id: RnaOligoSchema.List
    intent: List RNA oligo schemas
    question: Which RNA oligo schemas have been modified since a given date?
  - id: RnaOligoSchema.Get
    intent: Get an RNA oligo schema
    question: What field definitions and fieldsets does a specific RNA oligo schema have?
  - id: RnaOligoSchema.Update
    intent: Update an RNA oligo schema
    question: How do I rename an existing RNA oligo schema?
  - id: RnaOligoSchema.fieldDefinitions.List
    intent: List field definitions of an RNA oligo schema
    question: What field definitions are defined on an RNA oligo schema?
  - id: RnaOligoSchema.fieldsets.List
    intent: List fieldsets of an RNA oligo schema
    question: Which fieldsets are applied to an RNA oligo schema?
  - id: RnaOligoSchema.validationRules.List
    intent: List validation rules of an RNA oligo schema
    question: What validation rules are defined on an RNA oligo schema?
  - id: RnaOligoSchema.ApplyFieldset
    intent: Apply a fieldset to an RNA oligo schema
    question: How do I apply a fieldset to an RNA oligo schema?
  phrasing_ops: 18
  slug: benchling-rnaoligoschema-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Represents an RNA sequence in Benchling's molecular biology platform. An RnaSequence stores the nucleotide bases (using A, C, G, U) along with annotations marking functional regions, translation annot
  name: Benchling Rna Sequence API
  phrasing_intents:
  - id: RnaSequence.Create
    intent: Create an RNA sequence in a folder
    question: How do I add a new RNA sequence to a folder?
  - id: RnaSequence.List
    intent: List RNA sequences
    question: Which RNA sequences are in a folder?
  - id: RnaSequence.Get
    intent: Get an RNA sequence
    question: How do I fetch one RNA sequence by ID?
  - id: RnaSequence.Update
    intent: Update an RNA sequence
    question: How do I change the sequence of an existing RNA sequence?
  - id: RnaSequence.annotations.List
    intent: List annotations on an RNA sequence
    question: What annotations are on a given RNA sequence?
  - id: RnaSequence.authors.List
    intent: List authors of an RNA sequence
    question: Who are the authors of an RNA sequence?
  - id: RnaSequence.modifiedNucleotides.List
    intent: List modified nucleotides on an RNA sequence
    question: Which nucleotides in an RNA sequence are modified?
  - id: RnaSequence.nucleotideAlignments.List
    intent: List nucleotide alignments to an RNA sequence
    question: Which other sequences align to a given RNA sequence?
  phrasing_ops: 15
  slug: benchling-rnasequence-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Defines the structure, field definitions, and configuration options for RNA sequences
  name: Benchling Rna Sequence Schema API
  phrasing_intents:
  - id: RnaSequenceSchema.Create
    intent: Create an RNA sequence schema
    question: How do I create a new RNA sequence schema for my organization?
  - id: RnaSequenceSchema.List
    intent: List RNA sequence schemas
    question: Which RNA sequence schemas exist in my organization?
  - id: RnaSequenceSchema.Get
    intent: Get an RNA sequence schema
    question: How do I look up one RNA sequence schema by its ID?
  - id: RnaSequenceSchema.Update
    intent: Update an RNA sequence schema
    question: How do I rename an existing RNA sequence schema?
  - id: RnaSequenceSchema.fieldDefinitions.List
    intent: List field definitions on a schema
    question: What field definitions are defined on a RNA sequence schema?
  - id: RnaSequenceSchema.fieldsets.List
    intent: List fieldsets on a schema
    question: Which fieldsets are applied to a RNA sequence schema?
  - id: RnaSequenceSchema.validationRules.List
    intent: List validation rules on a schema
    question: What validation rules apply to a RNA sequence schema?
  - id: RnaSequenceSchema.ApplyFieldset
    intent: Apply a fieldset to a schema
    question: How do I apply a fieldset to an RNA sequence schema?
  phrasing_ops: 18
  slug: benchling-rnasequenceschema-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A Run represents an execution instance of a lab automation workflow in Benchling, capturing the inputs, outputs, and metadata for a single assay or instrument operation. Runs conform to a RunSchema th
  name: Benchling Run API
  phrasing_intents:
  - id: Run.List
    intent: List runs
    question: Which runs were created by a given user?
  - id: Run.Get
    intent: Get a run
    question: How do I look up one run by its ID?
  phrasing_ops: 2
  slug: benchling-run-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Defines the structure and automation configuration for a category of Runs in Benchling's lab automation system. A RunSchema specifies field definitions for run metadata, input generator configurations
  name: Benchling Run Schema API
  phrasing_intents:
  - id: RunSchema.List
    intent: List run schemas
    question: Which run schemas are defined for my runs?
  - id: RunSchema.Get
    intent: Get a run schema
    question: What are the details of one run schema?
  - id: RunSchema.automationInputFileConfigs.List
    intent: List input file configs for a run schema
    question: Which input files are configured for a run schema?
  - id: RunSchema.automationOutputFileConfigs.List
    intent: List output file configs for a run schema
    question: Which output files does a run schema produce?
  - id: RunSchema.fieldDefinitions.List
    intent: List field definitions of a run schema
    question: What fields make up a run schema?
  phrasing_ops: 5
  slug: benchling-runschema-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A ScratchFile represents raw file content used as intermediate input or output of pipeline steps (see PipelineStepData). Unlike File, ScratchFiles are not surfaced in the Data Catalog because they typ
  name: Benchling Scratch File API
  phrasing_intents:
  - id: ScratchFile.Create
    intent: Create a scratch file
    question: How do I create a scratch file from a filename?
  - id: ScratchFile.Get
    intent: Get a scratch file
    question: How do I fetch one scratch file by ID?
  - id: ScratchFile.Update
    intent: Update a scratch file's upload status
    question: How do I mark a scratch file as uploaded?
  - id: ScratchFile.BatchCreate
    intent: Create several scratch files at once
    question: Can I create many scratch files in one request?
  - id: ScratchFile.BatchUpdate
    intent: Update several scratch files at once
    question: Can I update many scratch files in one request?
  - id: ScratchFile.BulkCreate
    intent: Import scratch files from a scratch file
    question: How do I bulk import scratch files from an uploaded scratch file?
  - id: ScratchFile.BulkUpdate
    intent: Bulk update scratch files from a scratch file
    question: How do I bulk update scratch files using an imported scratch file?
  - id: ScratchFile.CreateAndUpload
    intent: Create a scratch file from uploaded contents
    question: How do I create a scratch file and upload its contents in one call?
  phrasing_ops: 9
  slug: benchling-scratchfile-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: 'A plate design or record used for designing, tracking, and analyzing experimental plates outside of the inventory. Scratch plates are the working surface for plate-based workflows: you build up a plat'
  name: Benchling Scratch Plate API
  phrasing_intents:
  - id: ScratchPlate.Create
    intent: Create a scratch plate
    question: How do I design a new scratch plate from scratch?
  - id: ScratchPlate.List
    intent: List scratch plates
    question: Which scratch plates have I created recently?
  - id: ScratchPlate.Get
    intent: Get a scratch plate
    question: What wells and concentrations are on a scratch plate?
  - id: ScratchPlate.Update
    intent: Update a scratch plate
    question: How do I change the wells on an existing scratch plate?
  - id: ScratchPlate.BatchCreate
    intent: Create several scratch plates at once
    question: Can I create many scratch plates in one request?
  - id: ScratchPlate.BatchUpdate
    intent: Batch update scratch plates
    question: Can I update several scratch plates in one request?
  - id: ScratchPlate.BulkCreate
    intent: Create scratch plates from a JSONL file
    question: How do I import many scratch plates from a JSONL file?
  - id: ScratchPlate.BulkPutInInventory
    intent: Convert scratch plates to registry plates
    question: How do I turn my scratch plates into registry plates?
  phrasing_ops: 12
  slug: benchling-scratchplate-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: The Search API from Benchling — 1 operation(s) for search.
  name: Benchling Search API
  phrasing_intents:
  - id: Search.Search.SyncCustom
    intent: Search Benchling objects across types
    question: How do I search across Benchling objects I can see?
  phrasing_ops: 1
  slug: benchling-search-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Represents a non-human identity used for system integrations and automated processes within Benchling. Service principals act as the identity for service accounts that perform actions via APIs or back
  name: Benchling Service Principal API
  phrasing_intents:
  - id: ServicePrincipal.List
    intent: List service principals
    question: Which service principals exist in Benchling?
  - id: ServicePrincipal.Get
    intent: Get a service principal
    question: What are the details of one service principal?
  phrasing_ops: 2
  slug: benchling-serviceprincipal-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A SqlDashboard is a configurable analytics page that displays one or more SQL-driven visualizations within Benchling Insights. Dashboards belong to a Project and contain ordered blocks (see SqlDashboa
  name: Benchling Sql Dashboard API
  phrasing_intents:
  - id: SqlDashboard.List
    intent: List SQL dashboards
    question: Which SQL dashboards have been created in my Benchling account?
  - id: SqlDashboard.Get
    intent: Get a SQL dashboard
    question: How do I view one SQL dashboard by its ID?
  - id: SqlDashboard.blocks.List
    intent: List blocks in a SQL dashboard
    question: What blocks are in a SQL dashboard?
  phrasing_ops: 3
  slug: benchling-sqldashboard-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: 'Represents a single query and visualization pane within a SqlDashboard. Each block contains a SQL query (sqlQuery) that runs against the Benchling data warehouse, along with a BlockVisualization that '
  name: Benchling Sql Dashboard Block API
  phrasing_intents:
  - id: SqlDashboardBlock.List
    intent: List SQL dashboard blocks
    question: Which SQL dashboard blocks have been added since a date?
  - id: SqlDashboardBlock.Get
    intent: Get a SQL dashboard block
    question: What SQL query does a specific dashboard block run?
  - id: SqlDashboardBlock.Update
    intent: Update a SQL dashboard block
    question: How do I rename a SQL dashboard block?
  - id: SqlDashboardBlock.BatchUpdate
    intent: Update several SQL dashboard blocks at once
    question: Can I update many SQL dashboard blocks in one request?
  - id: SqlDashboardBlock.BulkUpdate
    intent: Import SQL dashboard blocks from a scratch file
    question: How do I bulk import SQL dashboard blocks from a scratch file?
  phrasing_ops: 5
  slug: benchling-sqldashboardblock-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A StageEntry is an Entry that is associated with a specific stage in a legacy Workflow. Unlike regular Entries which exist independently in folders, StageEntries are created as part of workflow execut
  name: Benchling Stage Entry API
  phrasing_intents:
  - id: StageEntry.List
    intent: List stage entries
    question: Which stage entries have been archived?
  - id: StageEntry.Get
    intent: Get a stage entry
    question: How do I fetch one stage entry by its ID?
  - id: StageEntry.applicableReviewProcesses.List
    intent: List review processes for a stage entry
    question: Which review processes can be run on a stage entry?
  - id: StageEntry.authors.List
    intent: List authors of a stage entry
    question: Who are the authors of a stage entry?
  phrasing_ops: 4
  slug: benchling-stageentry-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A structured unit used to plan and organize research in Benchling. Each study progresses through phases (see `StudyPhase`) sequentially from design to execution to completion. The current phase determ
  name: Benchling Study API
  phrasing_intents:
  - id: Study.Create
    intent: Create a study in a folder
    question: How do I create a new study in a Benchling folder?
  - id: Study.List
    intent: List studies
    question: Which studies are in a particular folder?
  - id: Study.Get
    intent: Get a study by ID
    question: How do I look up one study by its ID?
  - id: Study.Update
    intent: Update a study
    question: How do I change a study's phase or description?
  - id: Study.authors.List
    intent: List a study's authors
    question: Who are the authors of a study?
  - id: Study.BatchCreate
    intent: Create several studies in one transaction
    question: Can I create many studies in a single request?
  - id: Study.BatchUpdate
    intent: Update several studies in one transaction
    question: Can I update many studies in one request?
  - id: Study.BulkCreate
    intent: Import studies from a scratch file
    question: How do I import a batch of studies from a scratch file?
  phrasing_ops: 9
  slug: benchling-study-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Represents the link between a Study and a Studyable item (such as entities or molecules). Each association is identified by id and links a specific `study` to a specific `item`, and records when the l
  name: Benchling Study Item Association API
  phrasing_intents:
  - id: StudyItemAssociation.Create
    intent: Associate an item with a study
    question: How do I link a sample or collection to a study?
  - id: StudyItemAssociation.List
    intent: List item-to-study associations
    question: Which items are associated with a given study?
  - id: StudyItemAssociation.Delete
    intent: Remove an item-to-study association
    question: How do I unlink an item from a study?
  - id: StudyItemAssociation.Get
    intent: Get one item-to-study association
    question: What item and study does a specific association link?
  - id: StudyItemAssociation.BatchCreate
    intent: Create several item-to-study associations at once
    question: Can I link many items to a study in one request?
  - id: StudyItemAssociation.BatchDelete
    intent: Delete several item-to-study associations at once
    question: Can I unlink many items from their studies in one request?
  - id: StudyItemAssociation.BulkCreate
    intent: Import item-to-study associations from a scratch file
    question: Can I import study associations from a scratch file asynchronously?
  phrasing_ops: 7
  slug: benchling-studyitemassociation-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A configuration template that defines the structure and behavior of Studies within an organization. Each `StudySchema` specifies the `studyType`, which determines available features and workflow capab
  name: Benchling Study Schema API
  phrasing_intents:
  - id: StudySchema.Create
    intent: Create a study schema
    question: How do I create a study schema for a new study type?
  - id: StudySchema.List
    intent: List study schema items
    question: Which study schema items exist in my Benchling environment?
  - id: StudySchema.Get
    intent: Get a study schema
    question: What field definitions and entry templates does a study schema have?
  - id: StudySchema.Update
    intent: Update a study schema
    question: Can I change the ID prefix on an existing study schema?
  - id: StudySchema.entryTemplates.List
    intent: List entry templates for a study schema
    question: Which entry templates are attached to a study schema?
  - id: StudySchema.fieldDefinitions.List
    intent: List field definitions of a study schema
    question: What fields does a study schema define?
  - id: StudySchema.BatchCreate
    intent: Create several study schemas at once
    question: Can I create many study schemas in one request?
  - id: StudySchema.BatchUpdate
    intent: Update several study schemas at once
    question: Can I update many study schemas in one request?
  phrasing_ops: 10
  slug: benchling-studyschema-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Represents a subgroup of users within an `Organization`, enabling finer-grained user management and data sharing. Teams belong to exactly one organization, and users may only join a team if they are a
  name: Benchling Team API
  phrasing_intents:
  - id: Team.Create
    intent: Create a team
    question: How do I create a new team for my organization?
  - id: Team.List
    intent: List Team items
    question: Which Team items have been modified in the last week?
  - id: Team.Get
    intent: Get a team
    question: How do I look up one team by its ID?
  - id: Team.Update
    intent: Update a team
    question: How do I rename an existing team?
  - id: Team.memberships.List
    intent: List a team's memberships
    question: Who belongs to a particular team?
  - id: Team.BatchCreate
    intent: Create Team items in a batch
    question: How do I create several Team items in one v3 call?
  - id: Team.BatchUpdate
    intent: Update Team items in a batch
    question: Can I update many Team items in a single v3 request?
  - id: Team.BulkCreate
    intent: Import Team items from a scratch file
    question: How do I add many Team items by uploading a scratch file?
  phrasing_ops: 9
  slug: benchling-team-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A container that organizes related templates, subtemplates, and other template-like items. Template Collections provide a way to group and manage reusable content that teams use to create standardized
  name: Benchling Template Collection API
  phrasing_intents:
  - id: TemplateCollection.List
    intent: List template collections
    question: Which template collections exist in my account?
  - id: TemplateCollection.Get
    intent: Get a template collection
    question: How do I look up one template collection by its ID?
  - id: TemplateCollection.items.List
    intent: List items in a template collection
    question: What template items are inside a template collection?
  phrasing_ops: 3
  slug: benchling-templatecollection-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A Test Definition is a configuration object that specifies a type of test or assay that can be ordered against samples. Each Test Definition is associated with a `ResultSchema` that defines the struct
  name: Benchling Test Definition API
  phrasing_intents:
  - id: TestDefinition.Create
    intent: Create a test definition
    question: How do I create a test definition that assay workflows can reference?
  - id: TestDefinition.List
    intent: List test definitions
    question: Which test definitions exist in my organization?
  - id: TestDefinition.Get
    intent: Get a test definition
    question: What result schema and description does one test definition have?
  - id: TestDefinition.Update
    intent: Update a test definition
    question: Can I rename an existing test definition?
  - id: TestDefinition.BatchCreate
    intent: Create several test definitions at once
    question: Can I create many test definitions in one request?
  - id: TestDefinition.BatchUpdate
    intent: Update several test definitions at once
    question: Can I update many test definitions in one request?
  - id: TestDefinition.BulkCreate
    intent: Import test definitions from a file
    question: Can I import test definitions from a file asynchronously?
  - id: TestDefinition.BulkUpdate
    intent: Update test definitions from a file
    question: Can I bulk update test definitions from a file?
  phrasing_ops: 8
  slug: benchling-testdefinition-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A Test Order represents an individual request to perform a specific test on a sample. Each Test Order references a `TestDefinition` that specifies what type of test to perform, and a `sample` (Entity)
  name: Benchling Test Order API
  phrasing_intents:
  - id: TestOrder.List
    intent: List test orders
    question: Which test orders have been placed in Benchling?
  - id: TestOrder.Get
    intent: Get a test order
    question: How do I look up one test order by its ID?
  phrasing_ops: 2
  slug: benchling-testorder-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: 'A Unit is a specific measure of a physical quantity within Benchling''s tenant-specific unit dictionary, used to capture and convert scientific measurements across the platform. Each Unit belongs to a '
  name: Benchling Unit API
  phrasing_intents:
  - id: Unit.Create
    intent: Create a unit of measure
    question: How do I add a new unit like milliliter with its symbol mL?
  - id: Unit.List
    intent: List units of measure
    question: Which units of measure exist in my account?
  - id: Unit.Get
    intent: Get a unit of measure
    question: What symbol and conversion factor does one unit have?
  - id: Unit.Update
    intent: Update a unit of measure
    question: How do I rename an existing unit?
  - id: Unit.BatchCreate
    intent: Create several units in one request
    question: Can I create many units in a single transaction?
  - id: Unit.BatchUpdate
    intent: Update several units in one request
    question: Can I update many units in a single transaction?
  - id: Unit.BulkCreate
    intent: Import units from a scratch file
    question: How do I import a large list of units from a file?
  - id: Unit.BulkUpdate
    intent: Bulk update units from a scratch file
    question: Can I bulk update units using a scratch file I uploaded?
  phrasing_ops: 8
  slug: benchling-unit-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A UnitType is a dimensional category that groups inter-convertible `Unit` objects within Benchling's tenant-specific unit dictionary. Examples include Volume, Mass, Time, Molar Concentration, and cust
  name: Benchling Unit Type API
  phrasing_intents:
  - id: UnitType.Create
    intent: Create a unit type
    question: How do I define a new unit type like volume or mass?
  - id: UnitType.List
    intent: List unit types
    question: Which unit types have been created or modified in my Benchling environment?
  - id: UnitType.Get
    intent: Get a unit type
    question: What base unit and formula does a given unit type have?
  - id: UnitType.Update
    intent: Update a unit type
    question: Can I change the formula of an existing unit type?
  - id: UnitType.units.List
    intent: List units of a unit type
    question: What units are defined for a given unit type?
  - id: UnitType.BatchCreate
    intent: Create several unit types at once
    question: Can I create many unit types in one request?
  - id: UnitType.BatchUpdate
    intent: Update several unit types at once
    question: Can I update many unit types in a single request?
  - id: UnitType.BulkCreate
    intent: Import unit types from a scratch file
    question: How do I import a large number of unit types from a file?
  phrasing_ops: 9
  slug: benchling-unittype-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Represents a human user in Benchling who can log in, perform actions, and own data. Users belong to one or more Organizations and may be members of Teams within those organizations. As an Owner, users
  name: Benchling User API
  phrasing_intents:
  - id: User.Create
    intent: Create a user
    question: How do I add a new user to Benchling?
  - id: User.List
    intent: List users
    question: Who are the users in my organization?
  - id: User.Get
    intent: Get a user
    question: How do I look up one user by ID?
  - id: User.Update
    intent: Update a user
    question: How do I deactivate a user?
  - id: User.BatchCreate
    intent: Create users in bulk
    question: Can I create many users in one request?
  - id: User.BatchUpdate
    intent: Update users in bulk
    question: Can I update several users' statuses in one request?
  - id: User.BulkCreate
    intent: Import users from a scratch file
    question: How do I import a list of users from a CSV file?
  - id: User.BulkUpdate
    intent: Import users from a scratch file
    question: Can I import a batch of user accounts from a scratch file?
  phrasing_ops: 8
  slug: benchling-user-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: 'Represents credentials for connecting to Benchling''s data warehouse, enabling users to query data using SQL tools like database clients or BI platforms. This includes all warehouse login types: user-g'
  name: Benchling Warehouse Credential API
  phrasing_intents:
  - id: WarehouseCredential.List
    intent: List warehouse credentials
    question: Which warehouse credentials have been revoked?
  - id: WarehouseCredential.Get
    intent: Get a warehouse credential
    question: What are the details of one warehouse credential?
  - id: WarehouseCredential.Update
    intent: Revoke a warehouse credential
    question: How do I revoke a single warehouse credential?
  - id: WarehouseCredential.BatchUpdate
    intent: Revoke several warehouse credentials at once
    question: Can I revoke many warehouse credentials in one request?
  - id: WarehouseCredential.BulkUpdate
    intent: Revoke warehouse credentials from a scratch file
    question: How do I revoke warehouse credentials imported from a scratch file?
  - id: WarehouseCredential.CreateWarehouseCredential
    intent: Create a warehouse credential
    question: How do I generate a username and password for a warehouse?
  phrasing_ops: 6
  slug: benchling-warehousecredential-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A custom SQL view created by users in Benchling's data warehouse, allowing them to define reusable queries that can be accessed like tables. Views appear in a dedicated schema and can be queried via I
  name: Benchling Warehouse Custom View API
  phrasing_intents:
  - id: WarehouseCustomView.List
    intent: List warehouse custom views
    question: Which custom views have been created in my warehouse?
  - id: WarehouseCustomView.Get
    intent: Get a warehouse custom view
    question: How do I look up one warehouse custom view by ID?
  phrasing_ops: 2
  slug: benchling-warehousecustomview-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A WellPlate is a multi-well plate in Benchling's inventory system where wells are permanently fixed to the plate structure. This is the standard plate type for laboratory multi-well formats such as 96
  name: Benchling Well Plate API
  phrasing_intents:
  - id: WellPlate.Create
    intent: Create a well plate
    question: How do I create a new well plate with a barcode and schema?
  - id: WellPlate.List
    intent: List well plates
    question: Which well plates were created in a given date range?
  - id: WellPlate.Get
    intent: Get a well plate
    question: What barcode and schema does a specific well plate have?
  - id: WellPlate.Update
    intent: Update a well plate
    question: How do I archive a well plate?
  - id: WellPlate.BatchCreate
    intent: Create several well plates at once
    question: Can I create many well plates in one request?
  - id: WellPlate.BatchUpdate
    intent: Update several well plates at once
    question: Can I update many existing plates in one request?
  - id: WellPlate.BulkCreate
    intent: Import well plates from a scratch file
    question: How do I import a large number of well plates from a file?
  - id: WellPlate.BulkUpdate
    intent: Bulk update well plates from a scratch file
    question: Can I bulk update existing plates from a scratch file?
  phrasing_ops: 9
  slug: benchling-wellplate-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Represents a single well within a WellPlate, functioning as a fixed container at a specific grid position. Each WellPlatePosition has coordinates identifying its row and column, can hold sample conten
  name: Benchling Well Plate Position API
  phrasing_intents:
  - id: WellPlatePosition.List
    intent: List positions in a well plate
    question: Which wells are in a given well plate?
  - id: WellPlatePosition.Get
    intent: Get one well plate position
    question: What row and column is a specific well plate position at?
  phrasing_ops: 2
  slug: benchling-wellplateposition-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Defines the structure and constraints for a category of WellPlates in Benchling's inventory system. A WellPlateSchema specifies the grid dimensions (height and width) determining how many wells the pl
  name: Benchling Well Plate Schema API
  phrasing_intents:
  - id: WellPlateSchema.Create
    intent: Create a well plate schema
    question: How do I define a new 96-well plate layout for my lab?
  - id: WellPlateSchema.List
    intent: List well plate schemas
    question: How do I see the standard well plate formats available in Benchling?
  - id: WellPlateSchema.Get
    intent: Get a well plate schema
    question: What are the dimensions and container schema of a specific plate layout?
  - id: WellPlateSchema.Update
    intent: Update a well plate schema
    question: How do I change the row count of an existing plate schema?
  - id: WellPlateSchema.fieldDefinitions.List
    intent: List a plate schema's field definitions
    question: What fields are defined on a plate schema?
  - id: WellPlateSchema.BatchCreate
    intent: Create several well plate schemas at once
    question: Can I create many plate schemas in one request?
  - id: WellPlateSchema.BatchUpdate
    intent: Update several well plate schemas at once
    question: Can I update many plate schemas in one request?
  - id: WellPlateSchema.BulkCreate
    intent: Import plate schemas from a scratch file
    question: How do I import a batch of plate schemas from a file?
  phrasing_ops: 9
  slug: benchling-wellplateschema-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Represents the result or product of completing a `WorkflowTask`. Each output is associated with a single task. Outputs can contain schema-defined fields that capture structured data from task executio
  name: Benchling Workflow Output API
  phrasing_intents:
  - id: WorkflowOutput.Create
    intent: Create a workflow output
    question: How do I save the result of a workflow task as a workflow output?
  - id: WorkflowOutput.List
    intent: List workflow outputs
    question: Which workflow outputs have been created in my workflow?
  - id: WorkflowOutput.Get
    intent: Get a workflow output
    question: How do I fetch one workflow output by ID?
  - id: WorkflowOutput.Update
    intent: Update a workflow output
    question: How do I edit the fields of an existing workflow output?
  - id: WorkflowOutput.BatchCreate
    intent: Create many workflow outputs in one request
    question: Can I create several workflow outputs in a single transaction?
  - id: WorkflowOutput.BatchUpdate
    intent: Update many workflow outputs in one request
    question: Can I update several workflow outputs in one request?
  - id: WorkflowOutput.BulkCreate
    intent: Import workflow outputs from a scratch file
    question: How do I import a large number of workflow outputs from a scratch file?
  - id: WorkflowOutput.BulkUpdate
    intent: Import workflow outputs from a scratch file
    question: Can I bulk-import outputs from a workflow into my project?
  phrasing_ops: 8
  slug: benchling-workflowoutput-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Defines the structure of `WorkflowOutput` instances produced by tasks of a given `WorkflowTaskSchema`. Each output schema specifies `fieldDefinitions` for the data to be captured, an optional `prefix`
  name: Benchling Workflow Output Schema API
  phrasing_intents:
  - id: WorkflowOutputSchema.List
    intent: List workflow output schemas
    question: Which workflow output schemas have I defined?
  - id: WorkflowOutputSchema.Get
    intent: Get a workflow output schema
    question: How do I read one workflow output schema by ID?
  - id: WorkflowOutputSchema.fieldDefinitions.List
    intent: List field definitions of a schema
    question: What field definitions make up a workflow output schema?
  phrasing_ops: 3
  slug: benchling-workflowoutputschema-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A container that groups related `WorkflowTask` instances together, representing a cohesive unit of work. Task groups are created from a `WorkflowTaskSchema` (via `workflowTaskSchema`). They are stored
  name: Benchling Workflow Task Group API
  phrasing_intents:
  - id: WorkflowTaskGroup.Create
    intent: Create a workflow task group
    question: How do I create a new workflow task group in a folder?
  - id: WorkflowTaskGroup.List
    intent: List workflow task groups
    question: Which workflow task groups exist in my project?
  - id: WorkflowTaskGroup.Get
    intent: Get a workflow task group
    question: How do I look up one workflow task group by ID?
  - id: WorkflowTaskGroup.Update
    intent: Rename or archive a workflow task group
    question: Can I rename an existing workflow task group?
  - id: WorkflowTaskGroup.authors.List
    intent: List the authors of a workflow task group
    question: Who are the authors of a workflow task group?
  - id: WorkflowTaskGroup.childWorkflowTaskGroups.List
    intent: List child workflow task groups
    question: What child workflow task groups sit under a workflow task group?
  - id: WorkflowTaskGroup.workflowOutputs.List
    intent: List the outputs of a workflow task group
    question: What outputs were generated by a workflow task group?
  - id: WorkflowTaskGroup.workflowTasks.List
    intent: List the tasks in a workflow task group
    question: What tasks are in a workflow task group?
  phrasing_ops: 12
  slug: benchling-workflowtaskgroup-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A configuration template that defines the structure and behavior of `WorkflowTask` instances. Each schema specifies an `executionType` (direct, entry, or flowchart) and custom `fieldDefinitions` for t
  name: Benchling Workflow Task Schema API
  phrasing_intents:
  - id: WorkflowTaskSchema.SetFieldDefinitions.Get
    intent: Poll a task that sets a workflow task schema's fields
    question: How do I check whether the async task setting a workflow task schema's field definitions has finished?
  - id: WorkflowTaskSchema.SetOutputFieldDefinitions.Get
    intent: Check a workflow output schema task
    question: Has my async request to set output field definitions finished?
  - id: WorkflowTaskSchema.Create
    intent: Create a workflow task schema
    question: How do I create a new workflow task schema for my organization?
  - id: WorkflowTaskSchema.List
    intent: List workflow task schemas
    question: Which workflow task schemas exist in my organization?
  - id: WorkflowTaskSchema.Get
    intent: Get a workflow task schema
    question: How do I look up one workflow task schema by ID?
  - id: WorkflowTaskSchema.Update
    intent: Update a workflow task schema
    question: How do I rename an existing workflow task schema?
  - id: WorkflowTaskSchema.fieldDefinitions.List
    intent: List field definitions of a workflow task schema
    question: What fields does a workflow task schema define?
  - id: WorkflowTaskSchema.validationRules.List
    intent: List validation rules of a workflow task schema
    question: Which validation rules apply to a workflow task schema?
  phrasing_ops: 14
  slug: benchling-workflowtaskschema-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A typed collection of items used to group related objects for batch operations. Unlike folders, items can belong to multiple worklists simultaneously, making worklists useful as temporary holding grou
  name: Benchling Worklist API
  phrasing_intents:
  - id: Worklist.Create
    intent: Create a worklist
    question: How do I create a new worklist of a given item type?
  - id: Worklist.List
    intent: List worklist items
    question: Which worklist items were created after a certain date?
  - id: Worklist.Delete
    intent: Delete a worklist
    question: How do I delete a worklist?
  - id: Worklist.Get
    intent: Get a worklist
    question: How do I look up one worklist by its ID?
  - id: Worklist.Update
    intent: Update a worklist
    question: How do I rename an existing worklist?
  - id: Worklist.items.List
    intent: List the items in a worklist
    question: What items are inside a given worklist?
  - id: Worklist.BatchCreate
    intent: Create several worklists at once
    question: Can I create many worklists in one request?
  - id: Worklist.BatchDelete
    intent: Delete several worklists at once
    question: How do I delete a batch of worklists?
  phrasing_ops: 11
  slug: benchling-worklist-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A structured document container used to organize and execute procedural work within Benchling's notebook system. Worksheets contain ordered `WorksheetStepGroup`s, each holding `WorksheetStep`s that re
  name: Benchling Worksheet API
  phrasing_intents:
  - id: Worksheet.List
    intent: List worksheets
    question: Which worksheets have been archived with a particular reason?
  - id: Worksheet.Get
    intent: Get a worksheet
    question: How do I fetch one worksheet by its ID?
  - id: Worksheet.applicableReviewProcesses.List
    intent: List review processes on a worksheet
    question: Which review processes are applicable to a worksheet?
  - id: Worksheet.authors.List
    intent: List authors of a worksheet
    question: Who are the authors of a worksheet?
  phrasing_ops: 4
  slug: benchling-worksheet-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: An amino acid monomer is a building block for modified peptide sequences. Each AA monomer has a symbol identifier, chemical structure (SMILES/molfile), molecular weight, and attachment points defining
  name: Benchling Aa Monomer API
  phrasing_intents:
  - id: AaMonomer.Create
    intent: Create an amino acid monomer
    question: How do I add a non-standard amino acid monomer with its own SMILES and molecular weight?
  - id: AaMonomer.List
    intent: List amino acid monomers
    question: What non-standard amino acid monomers do we have?
  - id: AaMonomer.Get
    intent: Get an amino acid monomer
    question: What is the molecular weight and structure of one amino acid monomer?
  - id: AaMonomer.Update
    intent: Update an amino acid monomer
    question: How do I change the structure of an existing amino acid monomer?
  - id: AaMonomer.BatchCreate
    intent: Create several amino acid monomers at once
    question: Can I add many non-standard amino acid monomers in one request?
  - id: AaMonomer.BatchUpdate
    intent: Update several amino acid monomers at once
    question: How do I change the structure of many amino acid monomers in one request?
  - id: AaMonomer.BulkCreate
    intent: Import amino acid monomers from a scratch file
    question: How do I import a large batch of amino acid monomers from a scratch file?
  - id: AaMonomer.BulkUpdate
    intent: Bulk update amino acid monomers from a scratch file
    question: Can I bulk update amino acid monomers using a scratch file?
  phrasing_ops: 8
  slug: benchling-aamonomer-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Represents a Benchling App definition, which is the developer-side configuration for an application that can be installed on Benchling tenants. App definitions specify webhook endpoints, configuration
  name: Benchling App Definition API
  phrasing_intents:
  - id: AppDefinition.Create
    intent: Create an app definition
    question: How do I register a new app definition with Benchling?
  - id: AppDefinition.List
    intent: List app definitions
    question: Which app definitions have I created?
  - id: AppDefinition.Get
    intent: Get an app definition
    question: What are the details of one app definition?
  - id: AppDefinition.Update
    intent: Update an app definition
    question: How do I change the webhook URL of an existing app definition?
  - id: AppDefinition.versions.List
    intent: List versions of an app definition
    question: What versions exist for one app definition?
  - id: AppDefinition.UpsertVersion
    intent: Create or update an app definition version
    question: How do I add a new version to an app definition?
  - id: AppDefinition.BatchCreate
    intent: Create several app definitions at once
    question: Can I create many app definitions in one request?
  - id: AppDefinition.BatchUpdate
    intent: Update several app definitions at once
    question: Can I update many app definitions in a single request?
  phrasing_ops: 10
  slug: benchling-appdefinition-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A specific version of an `AppDefinition`, containing the app's name, description, features, message subscriptions, and configuration schema. Versions allow apps to evolve while maintaining compatibili
  name: Benchling App Definition Version API
  phrasing_intents:
  - id: AppDefinitionVersion.Get
    intent: Get an app definition version
    question: What features and schema does a published app definition version have?
  phrasing_ops: 1
  slug: benchling-appdefinitionversion-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A file that can be set into an attachment schema field. In the V2 API the same model is named Blob.
  name: Benchling Attachment API
  phrasing_intents:
  - id: Attachment.Create
    intent: Create an attachment from a scratch file
    question: How do I turn a scratch file into an attachment?
  - id: Attachment.Get
    intent: Get an attachment
    question: How do I fetch an attachment by ID?
  - id: Attachment.BatchCreate
    intent: Create attachments in one transaction
    question: Can I create several attachments in a single transaction?
  - id: Attachment.BulkCreate
    intent: Bulk import attachments from a scratch file
    question: How do I bulk import attachments from a scratch file?
  phrasing_ops: 4
  slug: benchling-attachment-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Represents a single operation node within a Pipeline's directed acyclic graph (DAG). Each step performs a specific transformation determined by its stepType, with configuration stored in the config fi
  name: Benchling Automation Step API
  phrasing_intents:
  - id: AutomationStep.Get
    intent: Get an automation step
    question: What does a specific step in my pipeline do?
  - id: AutomationStep.inputStepDatas.List
    intent: List input data for a step
    question: Where does a step get its input data from?
  - id: AutomationStep.outputStepDatas.List
    intent: List output data from a step
    question: What data does a step produce?
  phrasing_ops: 3
  slug: benchling-automationstep-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Represents actual data attached to an input or output slot of an AutomationStep during execution. Each AutomationStepData corresponds to a defined data shape (input or output) on the step's configurat
  name: Benchling Automation Step Data API
  phrasing_intents:
  - id: AutomationStepData.Get
    intent: Get an automation step's data
    question: How do I read the data attached to an input or output slot of an automation step?
  phrasing_ops: 1
  slug: benchling-automationstepdata-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A reusable pipeline configuration that can be instantiated to create new Analysis objects. AutomationTemplates define a data processing workflow with AutomationSteps (see `steps`) that can be paramete
  name: Benchling Automation Template API
  phrasing_intents:
  - id: AutomationTemplate.Create
    intent: Create an automation template
    question: How do I create a reusable analysis pipeline template?
  - id: AutomationTemplate.List
    intent: List automation templates
    question: Which automation templates have been published for use in analyses?
  - id: AutomationTemplate.Get
    intent: Get an automation template
    question: How do I view one analysis pipeline template?
  - id: AutomationTemplate.Update
    intent: Update an automation template
    question: How do I rename an analysis pipeline template?
  - id: AutomationTemplate.configVariables.List
    intent: List a template's config variables
    question: What configuration variables does an analysis pipeline template accept?
  - id: AutomationTemplate.dataFrameVariables.List
    intent: List a template's data frame variables
    question: Which data frame variables does a template define?
  - id: AutomationTemplate.steps.List
    intent: List a template's steps
    question: What processing steps make up an analysis pipeline template?
  - id: AutomationTemplate.BatchCreate
    intent: Create several automation templates at once
    question: Can I create many analysis pipeline templates in one request?
  phrasing_ops: 11
  slug: benchling-automationtemplate-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Defines a data frame placeholder within an AutomationTemplate that users must provide when applying the template. Each variable specifies which AutomationStep input (replaceStep, replaceStepData, repl
  name: Benchling Automation Template Data Frame Variable API
  phrasing_intents:
  - id: AutomationTemplateDataFrameVariable.Get
    intent: Get a data frame variable in an automation template
    question: What column structure does a data frame variable in an automation template expect?
  phrasing_ops: 1
  slug: benchling-automationtemplatedataframevariable-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Defines a configuration parameter within an AutomationTemplate that users can customize when applying the template. Unlike AutomationTemplateDataFrameVariable which handles data frame inputs, this typ
  name: Benchling Automation Template Variable API
  phrasing_intents:
  - id: AutomationTemplateVariable.Get
    intent: Get an automation template variable
    question: How do I look up one variable in an automation template?
  phrasing_ops: 1
  slug: benchling-automationtemplatevariable-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A results structured table promoted to a first-class, individually-fetchable document part. Captures experimental data against a result schema and supports row submission workflows.
  name: Benchling Document Part Results Table API
  phrasing_intents:
  - id: DocumentPartResultsTable.Get
    intent: Get a results table
    question: How do I fetch a structured results table by ID?
  - id: DocumentPartResultsTable.rows.List
    intent: List rows of a results table
    question: How do I list the data rows in a results table?
  phrasing_ops: 2
  slug: benchling-documentpartresultstable-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Represents an unstructured table embedded within a notebook entry or other document. Unstructured tables use freeform cells without schema-backed columns. Cells may contain text, formulas with evaluat
  name: Benchling Document Part Unstructured Table API
  phrasing_intents:
  - id: DocumentPartUnstructuredTable.rows.List
    intent: List rows of an unstructured table
    question: How do I read the rows of an unstructured table in a notebook?
  phrasing_ops: 1
  slug: benchling-documentpartunstructuredtable-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: 'A plate design or record used for designing, tracking, and analyzing experimental plates outside of the inventory. Plate records are the working surface for plate-based workflows: you build up a plate'
  name: Benchling Plate Record API
  phrasing_intents:
  - id: PlateRecord.Create
    intent: Create a plate record
    question: How do I create a plate record from scratch with wells and concentrations?
  - id: PlateRecord.List
    intent: List plate records
    question: Which plate records were created in the last month?
  - id: PlateRecord.Get
    intent: Get a plate record
    question: What wells and concentrations are in a specific plate record?
  - id: PlateRecord.Update
    intent: Update a plate record
    question: How do I rename an existing plate record?
  - id: PlateRecord.BatchCreate
    intent: Create several plate records at once
    question: Can I create many plate records in one request?
  - id: PlateRecord.BatchUpdate
    intent: Update several plate records at once
    question: Can I update many plate records in a single request?
  - id: PlateRecord.BulkCreate
    intent: Import plate records from a JSONL file
    question: How do I import a large batch of plate records from a JSONL file?
  - id: PlateRecord.BulkPutInInventory
    intent: Convert plate records into inventory plates
    question: How do I turn my plate records into actual inventory plates?
  phrasing_ops: 13
  slug: benchling-platerecord-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Represents a snapshot of a procedure's flowchart configuration at a specific point in time. The flowchart defines the structure of a procedure as a directed graph, where nodes represent method steps (
  name: Benchling Procedure Flowchart Config Version API
  phrasing_intents:
  - id: ProcedureFlowchartConfigVersion.List
    intent: List procedure flowchart config versions
    question: Which flowchart versions exist for a procedure?
  - id: ProcedureFlowchartConfigVersion.Get
    intent: Get a procedure flowchart config version
    question: How do I look up one flowchart config version by ID?
  - id: ProcedureFlowchartConfigVersion.nodes.List
    intent: List the steps in a flowchart config version
    question: What method steps make up a procedure's flowchart version?
  phrasing_ops: 3
  slug: benchling-procedureflowchartconfigversion-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A Salt is an ionic compound used to represent the salt form of a chemical compound in a tenant's salt library. Salts are referenced when creating molecules to describe the final form of a compound (e.
  name: Benchling Salt API
  phrasing_intents:
  - id: Salt.Create
    intent: Create a salt form
    question: How do I add a salt form like hydrochloride to the salt library?
  - id: Salt.List
    intent: List salt forms
    question: Which salt forms are in the library?
  - id: Salt.Get
    intent: Get a salt form
    question: What is the SMILES of a given salt form?
  - id: Salt.Update
    intent: Rename, re-code or archive a salt form
    question: Can I rename a salt form or change its code?
  - id: Salt.BatchCreate
    intent: Create several salts in one request
    question: Can I create multiple salt forms in a single transaction?
  - id: Salt.BatchUpdate
    intent: Update several salts in one request
    question: Can I rename or archive several salts in one request?
  - id: Salt.BulkCreate
    intent: Import salts from a scratch file
    question: Can I bulk import salt forms from a scratch file?
  - id: Salt.BulkUpdate
    intent: Bulk update salts from a scratch file
    question: Can I bulk update salt forms from a scratch file?
  phrasing_ops: 8
  slug: benchling-salt-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: A Solvent is a compound in which solvent molecules are incorporated into the crystal lattice, used to represent the solvent form of a chemical compound in a tenant's solvent library. Solvents are refe
  name: Benchling Solvent API
  phrasing_intents:
  - id: Solvent.Create
    intent: Add a solvent to the solvent library
    question: How do I add a new solvent to my tenant's solvent library?
  - id: Solvent.List
    intent: List solvents in the solvent library
    question: Which solvents are in my solvent library?
  - id: Solvent.Get
    intent: Get a solvent by ID
    question: What is the SMILES and code of a particular solvent?
  - id: Solvent.Update
    intent: Rename, re-code or archive a solvent
    question: How do I rename a solvent in the library?
  - id: Solvent.BatchCreate
    intent: Create several solvents in one request
    question: Can I create multiple solvents in a single transaction?
  - id: Solvent.BatchUpdate
    intent: Update several solvents in one request
    question: Can I update many solvents in a single request?
  - id: Solvent.BulkCreate
    intent: Import solvents from a scratch file
    question: How do I import a batch of solvents from a scratch file?
  - id: Solvent.BulkUpdate
    intent: Bulk update solvents from a scratch file
    question: Can I bulk update solvents using a scratch file?
  phrasing_ops: 8
  slug: benchling-solvent-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: 'Schema interfaces created by Benchling developers that are read-only to users: They cannot be created, modified, or archived by tenants. System categories enable built-in platform features on schemas,'
  name: Benchling System Category API
  phrasing_intents:
  - id: SystemCategory.List
    intent: List system categories
    question: Which system categories exist for features like expiration tracking?
  - id: SystemCategory.Get
    intent: Get a system category by ID
    question: What is the definition of a specific system category?
  phrasing_ops: 2
  slug: benchling-systemcategory-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Represents an installed Benchling App on a tenant, created from an `AppDefinitionVersion`. App installations store tenant-specific configuration values and feature bindings. As a Principal, app instal
  name: Benchling App Installation API
  phrasing_intents:
  - id: AppInstallation.List
    intent: List app installations
    question: Which apps have been installed in my Benchling account?
  - id: AppInstallation.Get
    intent: Get an app installation
    question: What are the details of one installed app?
  - id: AppInstallation.configurationValues.List
    intent: List an app installation's configuration values
    question: What configuration values does an installed app have?
  phrasing_ops: 3
  slug: benchling-app-installation-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Represents a single entry in an object's audit log. Each entry captures what changed, who made the change, and contextual information about the affected object hierarchy.
  name: Benchling Audit Log API
  phrasing_intents:
  - id: AuditLog.List
    intent: List audit log entries
    question: Who changed what in Benchling over a date range?
  - id: AuditLog.Get
    intent: Get one audit log entry
    question: What exactly happened in a single audit log entry?
  - id: AuditLog.Export
    intent: Export an object's audit log
    question: Can I export the full audit log for an object as CSV or PDF?
  - id: AuditLog.Export.Get
    intent: Check an audit log export task
    question: Has my audit log export finished?
  phrasing_ops: 4
  slug: benchling-audit-log-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: The Bulk Export API from Benchling — 1 operation(s) for bulk export.
  name: Benchling Bulk Export API
  phrasing_intents:
  - id: BulkExport.Create
    intent: Export a list of models to files
    question: How do I export a batch of models to JSON files?
  phrasing_ops: 1
  slug: benchling-bulk-export-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Represents a single operation node within a Pipeline's directed acyclic graph (DAG). Each step performs a specific transformation determined by its stepType (see `PipelineStepType`), with configuratio
  name: Benchling Pipeline Step API
  phrasing_intents:
  - id: PipelineStep.List
    intent: List steps in a pipeline
    question: Which steps are in my pipeline?
  - id: PipelineStep.Get
    intent: Get a pipeline step
    question: What type and config does a specific pipeline step have?
  - id: PipelineStep.inputStepDatas.List
    intent: List input data to a pipeline step
    question: What data flows into a given step?
  - id: PipelineStep.outputStepDatas.List
    intent: List output data from a pipeline step
    question: What does a pipeline step produce?
  phrasing_ops: 4
  slug: benchling-pipeline-step-api
- baseURL: https://{tenant}.benchling.com/api/v2
  baseurl_source: declared
  description: Represents a unit of work within a `WorkflowTaskGroup`. Each task has a `status`, an optional `assignee` and `responsibleParties` for ownership, and a `scheduledOn` date for planning. Tasks may or may
  name: Benchling Workflow Task API
  phrasing_intents:
  - id: WorkflowTask.Create
    intent: Create a workflow task
    question: How do I create a new workflow task in a workflow task group?
  - id: WorkflowTask.List
    intent: List workflow tasks
    question: Which workflow tasks have been created in my account?
  - id: WorkflowTask.Get
    intent: Get a workflow task
    question: How do I look up one workflow task by its ID?
  - id: WorkflowTask.Update
    intent: Update a workflow task
    question: How do I change the assignee or schedule of an existing workflow task?
  - id: WorkflowTask.childTasks.List
    intent: List child tasks of a workflow task
    question: What child tasks belong to a given workflow task?
  - id: WorkflowTask.rootWorkflowTasks.List
    intent: List root workflow tasks of a workflow task
    question: Which root workflow tasks point to a given workflow task?
  - id: WorkflowTask.workflowOutputs.List
    intent: List outputs of a workflow task
    question: What outputs were generated by a workflow task?
  - id: WorkflowTask.BatchCreate
    intent: Create workflow tasks in one batch
    question: Can I create many workflow tasks in a single request?
  phrasing_ops: 11
  slug: benchling-workflow-task-api
artifact_total: 1339
asyncapis:
- description: ''
  name: Benchling Webhooks
  slug: benchling-webhooks
collections:
- collection_type: open
  name: Benchling AA Sequences API
  slug: open-benchling-aa-sequences-api
- collection_type: open
  name: Benchling AA Sequences Apps API
  slug: open-benchling-apps-api
- collection_type: open
  name: Benchling AA Sequences Assay Results API
  slug: open-benchling-assay-results-api
- collection_type: open
  name: Benchling AA Sequences Assay Runs API
  slug: open-benchling-assay-runs-api
- collection_type: open
  name: Benchling AA Sequences Audit API
  slug: open-benchling-audit-api
- collection_type: open
  name: Benchling AA Sequences Authentication API
  slug: open-benchling-authentication-api
- collection_type: open
  name: Benchling AA Sequences Blobs API
  slug: open-benchling-blobs-api
- collection_type: open
  name: Benchling AA Sequences Boxes API
  slug: open-benchling-boxes-api
- collection_type: open
  name: Benchling AA Sequences Codon Usage Tables API
  slug: open-benchling-codon-usage-tables-api
- collection_type: open
  name: Benchling AA Sequences Connect API
  slug: open-benchling-connect-api
- collection_type: open
  name: Benchling AA Sequences Containers API
  slug: open-benchling-containers-api
- collection_type: open
  name: Benchling AA Sequences Custom Entities API
  slug: open-benchling-custom-entities-api
- collection_type: open
  name: Benchling AA Sequences Custom Notations API
  slug: open-benchling-custom-notations-api
- collection_type: open
  name: Benchling AA Sequences Data Frames API
  slug: open-benchling-data-frames-api
- collection_type: open
  name: Benchling AA Sequences Datasets API
  slug: open-benchling-datasets-api
- collection_type: open
  name: Benchling AA Sequences DNA Alignments API
  slug: open-benchling-dna-alignments-api
- collection_type: open
  name: Benchling AA Sequences DNA Oligos API
  slug: open-benchling-dna-oligos-api
- collection_type: open
  name: Benchling AA Sequences DNA Sequences API
  slug: open-benchling-dna-sequences-api
- collection_type: open
  name: Benchling AA Sequences Dropdowns API
  slug: open-benchling-dropdowns-api
- collection_type: open
  name: Benchling AA Sequences Entities API
  slug: open-benchling-entities-api
- collection_type: open
  name: Benchling AA Sequences Entries API
  slug: open-benchling-entries-api
- collection_type: open
  name: Benchling AA Sequences Enzymes API
  slug: open-benchling-enzymes-api
- collection_type: open
  name: Benchling AA Sequences Events API
  slug: open-benchling-events-api
- collection_type: open
  name: Benchling AA Sequences Exports API
  slug: open-benchling-exports-api
- collection_type: open
  name: Benchling AA Sequences Feature Libraries API
  slug: open-benchling-feature-libraries-api
- collection_type: open
  name: Benchling AA Sequences Files API
  slug: open-benchling-files-api
- collection_type: open
  name: Benchling AA Sequences Folders API
  slug: open-benchling-folders-api
- collection_type: open
  name: Benchling AA Sequences Instrument Queries API
  slug: open-benchling-instrument-queries-api
- collection_type: open
  name: Benchling AA Sequences Inventory API
  slug: open-benchling-inventory-api
- collection_type: open
  name: Benchling AA Sequences Lab Automation API
  slug: open-benchling-lab-automation-api
- collection_type: open
  name: Benchling AA Sequences Label Templates API
  slug: open-benchling-label-templates-api
- collection_type: open
  name: Benchling AA Sequences Legacy Requests API
  slug: open-benchling-legacy-requests-api
- collection_type: open
  name: Benchling AA Sequences Legacy Workflows API
  slug: open-benchling-legacy-workflows-api
- collection_type: open
  name: Benchling AA Sequences Legacy Workflows (deprecated) API
  slug: open-benchling-legacy-workflows-deprecated-api
- collection_type: open
  name: Benchling AA Sequences Locations API
  slug: open-benchling-locations-api
- collection_type: open
  name: Benchling AA Sequences Mixtures API
  slug: open-benchling-mixtures-api
- collection_type: open
  name: Benchling AA Sequences Molecules API
  slug: open-benchling-molecules-api
- collection_type: open
  name: Benchling AA Sequences Monomers API
  slug: open-benchling-monomers-api
- collection_type: open
  name: Benchling AA Sequences Nucleotide Alignments API
  slug: open-benchling-nucleotide-alignments-api
- collection_type: open
  name: Benchling AA Sequences Oligos API
  slug: open-benchling-oligos-api
- collection_type: open
  name: Benchling AA Sequences Organizations API
  slug: open-benchling-organizations-api
- collection_type: open
  name: Benchling AA Sequences Plates API
  slug: open-benchling-plates-api
- collection_type: open
  name: Benchling AA Sequences Printers API
  slug: open-benchling-printers-api
- collection_type: open
  name: Benchling AA Sequences Projects API
  slug: open-benchling-projects-api
- collection_type: open
  name: Benchling AA Sequences Registry API
  slug: open-benchling-registry-api
- collection_type: open
  name: Benchling AA Sequences RNA Oligos API
  slug: open-benchling-rna-oligos-api
- collection_type: open
  name: Benchling AA Sequences RNA Sequences API
  slug: open-benchling-rna-sequences-api
- collection_type: open
  name: Benchling AA Sequences Schemas API
  slug: open-benchling-schemas-api
- collection_type: open
  name: Benchling AA Sequences Tasks API
  slug: open-benchling-tasks-api
- collection_type: open
  name: Benchling AA Sequences Teams API
  slug: open-benchling-teams-api
- collection_type: open
  name: Benchling AA Sequences Users API
  slug: open-benchling-users-api
- collection_type: open
  name: Benchling AA Sequences Warehouse API
  slug: open-benchling-warehouse-api
- collection_type: open
  name: Benchling AA Sequences Workflow Flowchart Config Versions API
  slug: open-benchling-workflow-flowchart-config-versions-api
- collection_type: open
  name: Benchling AA Sequences Workflow Flowcharts API
  slug: open-benchling-workflow-flowcharts-api
- collection_type: open
  name: Benchling AA Sequences Workflow Outputs API
  slug: open-benchling-workflow-outputs-api
- collection_type: open
  name: Benchling AA Sequences Workflow Task Groups API
  slug: open-benchling-workflow-task-groups-api
- collection_type: open
  name: Benchling AA Sequences Workflow Tasks API
  slug: open-benchling-workflow-tasks-api
common:
- group: auth
  href: https://artifacts.apis.io/benchling/scopes/benchling-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/benchling-scopes.yml
- group: design
  href: https://artifacts.apis.io/benchling/rules/benchling-rules.yml
  title: ''
  type: Spectral
  url: rules/benchling-rules.yml
- group: design
  href: https://artifacts.apis.io/benchling/rules/benchling-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/benchling-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/benchling/json-ld/benchling-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/benchling-context.jsonld
- group: design
  href: https://artifacts.apis.io/benchling/vocabulary/benchling-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/benchling-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/benchling/hosts/benchling-hosts.yml
  title: ''
  type: Hosts
  url: hosts/benchling-hosts.yml
- group: other
  href: https://artifacts.apis.io/benchling/vendors/benchling-vendors.yml
  title: ''
  type: Vendors
  url: vendors/benchling-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.benchling.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.benchling.com/leadership
- group: company
  title: ''
  type: Blog
  url: https://www.benchling.com/insights
- group: company
  title: ''
  type: BlogRSS
  url: https://www.benchling.com/feed.rss
- group: company
  title: ''
  type: Website
  url: https://www.benchling.com/
- group: other
  href: https://artifacts.apis.io/benchling/capabilities/benchling-capability-edges.yml
  title: Benchling Business Capability Map
  type: CapabilityMap
  url: capabilities/benchling-capability-edges.yml
- group: docs
  href: https://artifacts.apis.io/benchling/openapi/_original/benchling-v3-openapi.yaml
  title: ''
  type: OpenAPI
  url: openapi/_original/benchling-v3-openapi.yaml
- group: other
  href: https://artifacts.apis.io/benchling/overlays/benchling-v3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/benchling-v3-overlay.yaml
- group: build
  href: https://artifacts.apis.io/benchling/packages/benchling-packages.yml
  title: ''
  type: Packages
  url: packages/benchling-packages.yml
- group: build
  href: https://artifacts.apis.io/benchling/packages/benchling-packages.yml
  title: ''
  type: SDKs
  url: packages/benchling-packages.yml
- group: agent
  href: https://artifacts.apis.io/benchling/mcp/benchling-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/benchling-mcp.yml
- group: agent
  href: https://artifacts.apis.io/benchling/llms/benchling-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/benchling-llms.txt
- group: design
  href: https://artifacts.apis.io/benchling/conventions/benchling-conventions.yml
  title: ''
  type: Conventions
  url: conventions/benchling-conventions.yml
- group: design
  href: https://artifacts.apis.io/benchling/errors/benchling-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/benchling-problem-types.yml
- group: design
  href: https://artifacts.apis.io/benchling/data-model/benchling-data-model.yml
  title: ''
  type: DataModel
  url: data-model/benchling-data-model.yml
- group: design
  href: https://artifacts.apis.io/benchling/asyncapi/benchling-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/benchling-webhooks.yml
- group: design
  href: https://artifacts.apis.io/benchling/lifecycle/benchling-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/benchling-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/benchling/lifecycle/benchling-lifecycle.yml
  title: ''
  type: StatusPage
  url: lifecycle/benchling-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/benchling/lifecycle/benchling-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/benchling-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/benchling/changelog/benchling-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/benchling-changelog.yml
- group: design
  href: https://artifacts.apis.io/benchling/conformance/benchling-conformance.yml
  title: ''
  type: Conformance
  url: conformance/benchling-conformance.yml
- group: auth
  href: https://artifacts.apis.io/benchling/security/benchling-trust-center.yml
  title: ''
  type: Compliance
  url: security/benchling-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/benchling/security/benchling-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/benchling-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/benchling/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.benchling.com/developer-platform
- group: docs
  title: ''
  type: APIReference
  url: https://benchling.com/api/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.benchling.com/docs/getting-started-benchling-apps
- group: operate
  title: ''
  type: Support
  url: https://help.benchling.com/hc/en-us/requests/new
- group: commercial
  title: ''
  type: Pricing
  url: https://www.benchling.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://benchling.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.benchling.com/agreements-and-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.benchling.com/privacy
- group: operate
  title: ''
  type: Community
  url: https://community.benchling.com/
- group: agent
  href: https://artifacts.apis.io/benchling/agentic-access/benchling-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/benchling-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/benchling/security/benchling-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/benchling-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/benchling/authentication/benchling-authentication.yml
  title: ''
  type: Authentication
  url: authentication/benchling-authentication.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.benchling.com/docs/developer-platform-overview
- group: docs
  title: ''
  type: Reference
  url: https://benchling.com/api/reference
- group: auth
  title: ''
  type: Authentication
  url: https://docs.benchling.com/docs/getting-started-benchling-apps
- group: build
  title: ''
  type: SDKs
  url: https://docs.benchling.com/docs/getting-started-with-the-sdk
- group: build
  title: ''
  type: SDKPython
  url: https://pypi.org/project/benchling-sdk/
- group: design
  title: ''
  type: Webhooks
  url: https://docs.benchling.com/docs/getting-started-with-webhooks
- group: docs
  title: ''
  type: WebhookReference
  url: https://benchling.com/webhooks/reference
- group: other
  title: ''
  type: Events
  url: https://docs.benchling.com/docs/events-getting-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.benchling.com/changelog
- group: operate
  title: ''
  type: DeveloperChangelog
  url: https://docs.benchling.com/changelog/benchling-developer-changelog
- group: company
  title: ''
  type: Blog
  url: https://www.benchling.com/blog
- group: operate
  title: ''
  type: Status
  url: https://benchling.betteruptime.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/benchling
- group: other
  title: ''
  type: DeveloperPlatform
  url: https://www.benchling.com/developer-platform
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.benchling.com/docs/rate-limiting
- group: commercial
  href: https://artifacts.apis.io/benchling/plans/benchling-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/benchling-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/benchling/rate-limits/benchling-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/benchling-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/benchling/finops/benchling-finops.yml
  title: ''
  type: FinOps
  url: finops/benchling-finops.yml
created: '2026-06-13'
description: Benchling is a life sciences R&D cloud platform offering a comprehensive REST API for programmatically managing molecular biology entities, assay results and runs, electronic lab notebook entries, DNA/RNA/protein sequences, inventory, and experiment workflows. The API enables integrations with lab instruments, ERP systems, LIMS, and external databases, as well as bulk data ingest/export and event-driven automation via webhooks and AWS EventBridge. API access is available to Professional and Enterprise tenants and supports user API keys, OAuth 2.0 client credentials, and OIDC authentication.
examples:
- key_count: 5
  name: Createappconfigurationitem Request
  slug: createAppConfigurationItem-request
- key_count: 6
  name: Createappconfigurationitem Response 201
  slug: createAppConfigurationItem-response-201
- key_count: 5
  name: Createblob Request
  slug: createBlob-request
- key_count: 6
  name: Createdataframe Response 200
  slug: createDataFrame-response-200
- key_count: 6
  name: Createfile Response 200
  slug: createFile-response-200
- key_count: 6
  name: Getappconfigurationitembyid Response 200
  slug: getAppConfigurationItemById-response-200
- key_count: 6
  name: Getdataframe Response 200
  slug: getDataFrame-response-200
- key_count: 6
  name: Gettask Response 200
  slug: getTask-response-200
- key_count: 6
  name: Patchdataframe Response 202
  slug: patchDataFrame-response-202
- key_count: 5
  name: Updateappconfigurationitem Request
  slug: updateAppConfigurationItem-request
finops:
- has_sources: true
  method: derived
  name: Benchling Finops
  primary_unit: ''
  service_category: ''
  slug: benchling-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/benchling.png
json_schemas:
- name: AIGGenerateInputAsyncTask
  property_count: 1
  slug: AIGGenerateInputAsyncTask
- name: AOPProcessOutputAsyncTask
  property_count: 1
  slug: AOPProcessOutputAsyncTask
- name: AaAnnotation
  property_count: 7
  slug: AaAnnotation
- name: AaSequence
  property_count: 21
  slug: AaSequence
- name: AaSequenceBaseRequest
  property_count: 9
  slug: AaSequenceBaseRequest
- name: AaSequenceBaseRequestForCreate
  property_count: 0
  slug: AaSequenceBaseRequestForCreate
- name: AaSequenceBulkCreate
  property_count: 0
  slug: AaSequenceBulkCreate
- name: AaSequenceBulkUpdate
  property_count: 1
  slug: AaSequenceBulkUpdate
- name: AaSequenceBulkUpsertRequest
  property_count: 0
  slug: AaSequenceBulkUpsertRequest
- name: AaSequenceCreate
  property_count: 0
  slug: AaSequenceCreate
- name: AaSequenceRequestRegistryFields
  property_count: 1
  slug: AaSequenceRequestRegistryFields
- name: AaSequenceSummary
  property_count: 3
  slug: AaSequenceSummary
- name: AaSequenceUpdate
  property_count: 0
  slug: AaSequenceUpdate
- name: AaSequenceUpsert
  property_count: 0
  slug: AaSequenceUpsert
- name: AaSequenceWithEntityType
  property_count: 1
  slug: AaSequenceWithEntityType
- name: AaSequencesArchivalChange
  property_count: 2
  slug: AaSequencesArchivalChange
- name: AaSequencesArchive
  property_count: 2
  slug: AaSequencesArchive
- name: AaSequencesBulkCreateRequest
  property_count: 1
  slug: AaSequencesBulkCreateRequest
- name: AaSequencesBulkGet
  property_count: 1
  slug: AaSequencesBulkGet
- name: AaSequencesBulkUpdateRequest
  property_count: 1
  slug: AaSequencesBulkUpdateRequest
- name: AaSequencesBulkUpsertRequest
  property_count: 1
  slug: AaSequencesBulkUpsertRequest
- name: AaSequencesFindMatchingRegion
  property_count: 3
  slug: AaSequencesFindMatchingRegion
- name: AaSequencesMatchBases
  property_count: 6
  slug: AaSequencesMatchBases
- name: AaSequencesPaginatedList
  property_count: 2
  slug: AaSequencesPaginatedList
- name: AaSequencesSearchBases
  property_count: 6
  slug: AaSequencesSearchBases
- name: AaSequencesUnarchive
  property_count: 1
  slug: AaSequencesUnarchive
- name: AlignedNucleotideSequence
  property_count: 7
  slug: AlignedNucleotideSequence
- name: AlignedSequence
  property_count: 7
  slug: AlignedSequence
- name: AppCanvas
  property_count: 2
  slug: AppCanvas
- name: AppCanvasBase
  property_count: 6
  slug: AppCanvasBase
- name: AppCanvasCreate
  property_count: 1
  slug: AppCanvasCreate
- name: AppCanvasCreateBase
  property_count: 0
  slug: AppCanvasCreateBase
- name: AppCanvasCreateUiBlockList
  property_count: 1
  slug: AppCanvasCreateUiBlockList
- name: AppCanvasLeafNodeUiBlockList
  property_count: 1
  slug: AppCanvasLeafNodeUiBlockList
- name: AppCanvasNotePart
  property_count: 4
  slug: AppCanvasNotePart
- name: AppCanvasUiBlockList
  property_count: 1
  slug: AppCanvasUiBlockList
- name: AppCanvasUpdate
  property_count: 0
  slug: AppCanvasUpdate
- name: AppCanvasUpdateBase
  property_count: 0
  slug: AppCanvasUpdateBase
- name: AppCanvasUpdateUiBlockList
  property_count: 1
  slug: AppCanvasUpdateUiBlockList
- name: AppCanvasWriteBase
  property_count: 5
  slug: AppCanvasWriteBase
- name: AppCanvasesArchivalChange
  property_count: 1
  slug: AppCanvasesArchivalChange
- name: AppCanvasesArchive
  property_count: 2
  slug: AppCanvasesArchive
- name: AppCanvasesArchiveReason
  property_count: 0
  slug: AppCanvasesArchiveReason
- name: AppCanvasesUnarchive
  property_count: 1
  slug: AppCanvasesUnarchive
- name: AppConfigItem
  property_count: 0
  slug: AppConfigItem
- name: AppConfigItemApiMixin
  property_count: 7
  slug: AppConfigItemApiMixin
- name: AppConfigItemBooleanBulkUpdate
  property_count: 0
  slug: AppConfigItemBooleanBulkUpdate
- name: AppConfigItemBooleanCreate
  property_count: 2
  slug: AppConfigItemBooleanCreate
- name: AppConfigItemBooleanUpdate
  property_count: 2
  slug: AppConfigItemBooleanUpdate
- name: AppConfigItemBulkUpdate
  property_count: 0
  slug: AppConfigItemBulkUpdate
- name: AppConfigItemBulkUpdateMixin
  property_count: 1
  slug: AppConfigItemBulkUpdateMixin
- name: AppConfigItemCreate
  property_count: 0
  slug: AppConfigItemCreate
- name: AppConfigItemCreateMixin
  property_count: 2
  slug: AppConfigItemCreateMixin
- name: AppConfigItemDateBulkUpdate
  property_count: 0
  slug: AppConfigItemDateBulkUpdate
- name: AppConfigItemDateCreate
  property_count: 2
  slug: AppConfigItemDateCreate
- name: AppConfigItemDateUpdate
  property_count: 2
  slug: AppConfigItemDateUpdate
- name: AppConfigItemDatetimeBulkUpdate
  property_count: 0
  slug: AppConfigItemDatetimeBulkUpdate
- name: AppConfigItemDatetimeCreate
  property_count: 2
  slug: AppConfigItemDatetimeCreate
- name: AppConfigItemDatetimeUpdate
  property_count: 2
  slug: AppConfigItemDatetimeUpdate
- name: AppConfigItemFloatBulkUpdate
  property_count: 0
  slug: AppConfigItemFloatBulkUpdate
- name: AppConfigItemFloatCreate
  property_count: 2
  slug: AppConfigItemFloatCreate
- name: AppConfigItemFloatUpdate
  property_count: 2
  slug: AppConfigItemFloatUpdate
- name: AppConfigItemGenericBulkUpdate
  property_count: 0
  slug: AppConfigItemGenericBulkUpdate
- name: AppConfigItemGenericCreate
  property_count: 2
  slug: AppConfigItemGenericCreate
- name: AppConfigItemGenericUpdate
  property_count: 2
  slug: AppConfigItemGenericUpdate
- name: AppConfigItemIntegerBulkUpdate
  property_count: 0
  slug: AppConfigItemIntegerBulkUpdate
- name: AppConfigItemIntegerCreate
  property_count: 2
  slug: AppConfigItemIntegerCreate
- name: AppConfigItemIntegerUpdate
  property_count: 2
  slug: AppConfigItemIntegerUpdate
- name: AppConfigItemJsonBulkUpdate
  property_count: 0
  slug: AppConfigItemJsonBulkUpdate
- name: AppConfigItemJsonCreate
  property_count: 2
  slug: AppConfigItemJsonCreate
- name: AppConfigItemJsonUpdate
  property_count: 2
  slug: AppConfigItemJsonUpdate
- name: AppConfigItemUpdate
  property_count: 0
  slug: AppConfigItemUpdate
- name: AppConfigItemsBulkCreateRequest
  property_count: 1
  slug: AppConfigItemsBulkCreateRequest
- name: AppConfigItemsBulkUpdateRequest
  property_count: 1
  slug: AppConfigItemsBulkUpdateRequest
- name: AppConfigurationPaginatedList
  property_count: 1
  slug: AppConfigurationPaginatedList
- name: AppSession
  property_count: 8
  slug: AppSession
- name: AppSessionCreate
  property_count: 4
  slug: AppSessionCreate
- name: AppSessionMessage
  property_count: 0
  slug: AppSessionMessage
- name: AppSessionMessageCreate
  property_count: 2
  slug: AppSessionMessageCreate
- name: AppSessionMessageStyle
  property_count: 0
  slug: AppSessionMessageStyle
- name: AppSessionStatus
  property_count: 0
  slug: AppSessionStatus
- name: AppSessionUpdate
  property_count: 3
  slug: AppSessionUpdate
- name: AppSessionUpdateStatus
  property_count: 0
  slug: AppSessionUpdateStatus
- name: AppSummary
  property_count: 1
  slug: AppSummary
- name: ArchiveRecord
  property_count: 1
  slug: ArchiveRecord
- name: ArchiveRecordSet
  property_count: 0
  slug: ArchiveRecordSet
- name: ArrayElementAppConfigItem
  property_count: 0
  slug: ArrayElementAppConfigItem
- name: AssayFieldsCreate
  property_count: 0
  slug: AssayFieldsCreate
- name: AssayResult
  property_count: 14
  slug: AssayResult
- name: AssayResultCreate
  property_count: 5
  slug: AssayResultCreate
- name: AssayResultIdsRequest
  property_count: 1
  slug: AssayResultIdsRequest
- name: AssayResultIdsResponse
  property_count: 1
  slug: AssayResultIdsResponse
- name: AssayResultSchema
  property_count: 2
  slug: AssayResultSchema
- name: AssayResultSchemasPaginatedList
  property_count: 2
  slug: AssayResultSchemasPaginatedList
- name: AssayResultTransactionCreateResponse
  property_count: 1
  slug: AssayResultTransactionCreateResponse
- name: AssayResultsArchive
  property_count: 1
  slug: AssayResultsArchive
- name: AssayResultsBulkCreateInTableRequest
  property_count: 1
  slug: AssayResultsBulkCreateInTableRequest
- name: AssayResultsBulkCreateRequest
  property_count: 1
  slug: AssayResultsBulkCreateRequest
- name: AssayResultsBulkGet
  property_count: 1
  slug: AssayResultsBulkGet
- name: AssayResultsCreateErrorResponse
  property_count: 2
  slug: AssayResultsCreateErrorResponse
- name: AssayResultsCreateResponse
  property_count: 2
  slug: AssayResultsCreateResponse
- name: AssayResultsPaginatedList
  property_count: 2
  slug: AssayResultsPaginatedList
- name: AssayRun
  property_count: 14
  slug: AssayRun
- name: AssayRunCreate
  property_count: 6
  slug: AssayRunCreate
- name: AssayRunCreatedEvent
  property_count: 2
  slug: AssayRunCreatedEvent
- name: AssayRunNotePart
  property_count: 3
  slug: AssayRunNotePart
- name: AssayRunSchema
  property_count: 4
  slug: AssayRunSchema
- name: AssayRunSchemasPaginatedList
  property_count: 2
  slug: AssayRunSchemasPaginatedList
- name: AssayRunUpdate
  property_count: 2
  slug: AssayRunUpdate
- name: AssayRunUpdatedFieldsEvent
  property_count: 2
  slug: AssayRunUpdatedFieldsEvent
- name: AssayRunValidationStatus
  property_count: 0
  slug: AssayRunValidationStatus
- name: AssayRunsArchivalChange
  property_count: 1
  slug: AssayRunsArchivalChange
- name: AssayRunsArchive
  property_count: 2
  slug: AssayRunsArchive
- name: AssayRunsBulkCreateErrorResponse
  property_count: 2
  slug: AssayRunsBulkCreateErrorResponse
- name: AssayRunsBulkCreateRequest
  property_count: 1
  slug: AssayRunsBulkCreateRequest
- name: AssayRunsBulkCreateResponse
  property_count: 2
  slug: AssayRunsBulkCreateResponse
- name: AssayRunsBulkGet
  property_count: 1
  slug: AssayRunsBulkGet
- name: AssayRunsPaginatedList
  property_count: 2
  slug: AssayRunsPaginatedList
- name: AssayRunsUnarchive
  property_count: 1
  slug: AssayRunsUnarchive
- name: AsyncTask
  property_count: 4
  slug: AsyncTask
- name: AsyncTaskLink
  property_count: 1
  slug: AsyncTaskLink
- name: AuditLogExport
  property_count: 1
  slug: AuditLogExport
- name: AutoAnnotateAaSequences
  property_count: 2
  slug: AutoAnnotateAaSequences
- name: AutoAnnotateDnaSequences
  property_count: 2
  slug: AutoAnnotateDnaSequences
- name: AutoAnnotateRnaSequences
  property_count: 2
  slug: AutoAnnotateRnaSequences
- name: AutofillPartsAsyncTask
  property_count: 1
  slug: AutofillPartsAsyncTask
- name: AutofillRnaSequences
  property_count: 1
  slug: AutofillRnaSequences
- name: AutofillSequences
  property_count: 1
  slug: AutofillSequences
- name: AutofillTranscriptionsAsyncTask
  property_count: 1
  slug: AutofillTranscriptionsAsyncTask
- name: AutofillTranslationsAsyncTask
  property_count: 1
  slug: AutofillTranslationsAsyncTask
- name: AutomationFile
  property_count: 5
  slug: AutomationFile
- name: AutomationFileInputsPaginatedList
  property_count: 2
  slug: AutomationFileInputsPaginatedList
- name: AutomationInputGenerator
  property_count: 5
  slug: AutomationInputGenerator
- name: AutomationInputGeneratorCompletedV2BetaEvent
  property_count: 2
  slug: AutomationInputGeneratorCompletedV2BetaEvent
- name: AutomationInputGeneratorCompletedV2Event
  property_count: 2
  slug: AutomationInputGeneratorCompletedV2Event
- name: AutomationInputGeneratorUpdate
  property_count: 1
  slug: AutomationInputGeneratorUpdate
- name: AutomationOutputProcessor
  property_count: 9
  slug: AutomationOutputProcessor
- name: AutomationOutputProcessorArchivalChange
  property_count: 2
  slug: AutomationOutputProcessorArchivalChange
- name: AutomationOutputProcessorCompletedV2BetaEvent
  property_count: 2
  slug: AutomationOutputProcessorCompletedV2BetaEvent
- name: AutomationOutputProcessorCompletedV2Event
  property_count: 2
  slug: AutomationOutputProcessorCompletedV2Event
- name: AutomationOutputProcessorCreate
  property_count: 7
  slug: AutomationOutputProcessorCreate
- name: AutomationOutputProcessorUpdate
  property_count: 1
  slug: AutomationOutputProcessorUpdate
- name: AutomationOutputProcessorUploadedV2BetaEvent
  property_count: 2
  slug: AutomationOutputProcessorUploadedV2BetaEvent
- name: AutomationOutputProcessorUploadedV2Event
  property_count: 2
  slug: AutomationOutputProcessorUploadedV2Event
- name: AutomationOutputProcessorsArchive
  property_count: 2
  slug: AutomationOutputProcessorsArchive
- name: AutomationOutputProcessorsPaginatedList
  property_count: 2
  slug: AutomationOutputProcessorsPaginatedList
- name: AutomationOutputProcessorsUnarchive
  property_count: 1
  slug: AutomationOutputProcessorsUnarchive
- name: AutomationProgressStats
  property_count: 3
  slug: AutomationProgressStats
- name: AutomationTransformStatusFailedEventV2Event
  property_count: 2
  slug: AutomationTransformStatusFailedEventV2Event
- name: AutomationTransformStatusPendingEventV2Event
  property_count: 2
  slug: AutomationTransformStatusPendingEventV2Event
- name: AutomationTransformStatusRunningEventV2Event
  property_count: 2
  slug: AutomationTransformStatusRunningEventV2Event
- name: AutomationTransformStatusSucceededEventV2Event
  property_count: 2
  slug: AutomationTransformStatusSucceededEventV2Event
- name: BackTranslate
  property_count: 11
  slug: BackTranslate
- name: BadRequestError
  property_count: 1
  slug: BadRequestError
- name: BadRequestErrorBulk
  property_count: 1
  slug: BadRequestErrorBulk
- name: BarcodeValidationResult
  property_count: 3
  slug: BarcodeValidationResult
- name: BarcodeValidationResults
  property_count: 1
  slug: BarcodeValidationResults
- name: BarcodesList
  property_count: 1
  slug: BarcodesList
- name: BaseAppConfigItem
  property_count: 2
  slug: BaseAppConfigItem
- name: BaseAssaySchema
  property_count: 3
  slug: BaseAssaySchema
- name: BaseDropdownUIBlock
  property_count: 2
  slug: BaseDropdownUIBlock
- name: BaseError
  property_count: 3
  slug: BaseError
- name: BaseNotePart
  property_count: 2
  slug: BaseNotePart
- name: BaseSearchInputUIBlock
  property_count: 3
  slug: BaseSearchInputUIBlock
- name: BaseSelectorInputUIBlock
  property_count: 2
  slug: BaseSelectorInputUIBlock
- name: Batch
  property_count: 11
  slug: Batch
- name: BatchOrInaccessibleResource
  property_count: 0
  slug: BatchOrInaccessibleResource
- name: BatchSchema
  property_count: 2
  slug: BatchSchema
- name: BatchSchemasList
  property_count: 1
  slug: BatchSchemasList
- name: BatchSchemasPaginatedList
  property_count: 1
  slug: BatchSchemasPaginatedList
- name: BenchlingApp
  property_count: 7
  slug: BenchlingApp
- name: BenchlingAppCreate
  property_count: 2
  slug: BenchlingAppCreate
- name: BenchlingAppUpdate
  property_count: 2
  slug: BenchlingAppUpdate
- name: BenchlingAppsArchivalChange
  property_count: 1
  slug: BenchlingAppsArchivalChange
- name: BenchlingAppsArchive
  property_count: 2
  slug: BenchlingAppsArchive
- name: BenchlingAppsPaginatedList
  property_count: 1
  slug: BenchlingAppsPaginatedList
- name: BenchlingAppsUnarchive
  property_count: 1
  slug: BenchlingAppsUnarchive
- name: Blob
  property_count: 5
  slug: Blob
- name: BlobComplete
  property_count: 1
  slug: BlobComplete
- name: BlobCreate
  property_count: 5
  slug: BlobCreate
- name: BlobMultipartCreate
  property_count: 3
  slug: BlobMultipartCreate
- name: BlobPart
  property_count: 2
  slug: BlobPart
- name: BlobPartCreate
  property_count: 3
  slug: BlobPartCreate
- name: BlobUrl
  property_count: 2
  slug: BlobUrl
- name: BlobsBulkGet
  property_count: 1
  slug: BlobsBulkGet
- name: BooleanAppConfigItem
  property_count: 2
  slug: BooleanAppConfigItem
- name: Box
  property_count: 19
  slug: Box
- name: BoxContentsPaginatedList
  property_count: 2
  slug: BoxContentsPaginatedList
- name: BoxCreate
  property_count: 6
  slug: BoxCreate
- name: BoxCreationTableNotePart
  property_count: 2
  slug: BoxCreationTableNotePart
- name: BoxSchema
  property_count: 5
  slug: BoxSchema
- name: BoxSchemasList
  property_count: 1
  slug: BoxSchemasList
- name: BoxSchemasPaginatedList
  property_count: 1
  slug: BoxSchemasPaginatedList
- name: BoxUpdate
  property_count: 4
  slug: BoxUpdate
- name: BoxesArchivalChange
  property_count: 2
  slug: BoxesArchivalChange
- name: BoxesArchive
  property_count: 3
  slug: BoxesArchive
- name: BoxesBulkGet
  property_count: 1
  slug: BoxesBulkGet
- name: BoxesPaginatedList
  property_count: 2
  slug: BoxesPaginatedList
- name: BoxesUnarchive
  property_count: 1
  slug: BoxesUnarchive
- name: BulkCreateAaSequencesAsyncTask
  property_count: 1
  slug: BulkCreateAaSequencesAsyncTask
- name: BulkCreateContainersAsyncTask
  property_count: 1
  slug: BulkCreateContainersAsyncTask
- name: BulkCreateCustomEntitiesAsyncTask
  property_count: 1
  slug: BulkCreateCustomEntitiesAsyncTask
- name: BulkCreateDnaOligosAsyncTask
  property_count: 1
  slug: BulkCreateDnaOligosAsyncTask
- name: BulkCreateDnaSequencesAsyncTask
  property_count: 1
  slug: BulkCreateDnaSequencesAsyncTask
- name: BulkCreateFeaturesAsyncTask
  property_count: 1
  slug: BulkCreateFeaturesAsyncTask
- name: BulkCreateRnaOligosAsyncTask
  property_count: 1
  slug: BulkCreateRnaOligosAsyncTask
- name: BulkCreateRnaSequencesAsyncTask
  property_count: 1
  slug: BulkCreateRnaSequencesAsyncTask
- name: BulkRegisterEntitiesAsyncTask
  property_count: 1
  slug: BulkRegisterEntitiesAsyncTask
- name: BulkUpdateAaSequencesAsyncTask
  property_count: 1
  slug: BulkUpdateAaSequencesAsyncTask
- name: BulkUpdateContainersAsyncTask
  property_count: 1
  slug: BulkUpdateContainersAsyncTask
- name: BulkUpdateCustomEntitiesAsyncTask
  property_count: 1
  slug: BulkUpdateCustomEntitiesAsyncTask
- name: BulkUpdateDnaOligosAsyncTask
  property_count: 1
  slug: BulkUpdateDnaOligosAsyncTask
- name: BulkUpdateDnaSequencesAsyncTask
  property_count: 1
  slug: BulkUpdateDnaSequencesAsyncTask
- name: BulkUpdateRnaOligosAsyncTask
  property_count: 1
  slug: BulkUpdateRnaOligosAsyncTask
- name: BulkUpdateRnaSequencesAsyncTask
  property_count: 1
  slug: BulkUpdateRnaSequencesAsyncTask
- name: ButtonUiBlock
  property_count: 2
  slug: ButtonUiBlock
- name: ButtonUiBlockCreate
  property_count: 0
  slug: ButtonUiBlockCreate
- name: ButtonUiBlockUpdate
  property_count: 0
  slug: ButtonUiBlockUpdate
- name: ChartNotePart
  property_count: 2
  slug: ChartNotePart
- name: CheckboxNotePart
  property_count: 4
  slug: CheckboxNotePart
- name: CheckoutRecord
  property_count: 4
  slug: CheckoutRecord
- name: ChipUiBlock
  property_count: 3
  slug: ChipUiBlock
- name: ChipUiBlockCreate
  property_count: 0
  slug: ChipUiBlockCreate
- name: ChipUiBlockUpdate
  property_count: 0
  slug: ChipUiBlockUpdate
- name: ClustaloOptions
  property_count: 5
  slug: ClustaloOptions
- name: CodonUsageTable
  property_count: 2
  slug: CodonUsageTable
- name: CodonUsageTablesPaginatedList
  property_count: 1
  slug: CodonUsageTablesPaginatedList
- name: ConflictError
  property_count: 1
  slug: ConflictError
- name: Container
  property_count: 21
  slug: Container
- name: ContainerBulkUpdateItem
  property_count: 5
  slug: ContainerBulkUpdateItem
- name: ContainerContent
  property_count: 3
  slug: ContainerContent
- name: ContainerContentUpdate
  property_count: 1
  slug: ContainerContentUpdate
- name: ContainerContentsList
  property_count: 1
  slug: ContainerContentsList
- name: ContainerCreate
  property_count: 3
  slug: ContainerCreate
- name: ContainerLabels
  property_count: 3
  slug: ContainerLabels
- name: ContainerQuantity
  property_count: 2
  slug: ContainerQuantity
- name: ContainerSchema
  property_count: 2
  slug: ContainerSchema
- name: ContainerSchemasList
  property_count: 1
  slug: ContainerSchemasList
- name: ContainerSchemasPaginatedList
  property_count: 1
  slug: ContainerSchemasPaginatedList
- name: ContainerTransfer
  property_count: 3
  slug: ContainerTransfer
- name: ContainerTransferBase
  property_count: 8
  slug: ContainerTransferBase
- name: ContainerTransferDestinationContentsItem
  property_count: 2
  slug: ContainerTransferDestinationContentsItem
- name: ContainerUpdate
  property_count: 4
  slug: ContainerUpdate
- name: ContainerWithCoordinates
  property_count: 2
  slug: ContainerWithCoordinates
- name: ContainerWriteBase
  property_count: 6
  slug: ContainerWriteBase
- name: ContainersArchivalChange
  property_count: 1
  slug: ContainersArchivalChange
- name: ContainersArchive
  property_count: 3
  slug: ContainersArchive
- name: ContainersBulkCreateRequest
  property_count: 1
  slug: ContainersBulkCreateRequest
- name: ContainersBulkUpdateRequest
  property_count: 1
  slug: ContainersBulkUpdateRequest
- name: ContainersCheckin
  property_count: 2
  slug: ContainersCheckin
- name: ContainersCheckout
  property_count: 3
  slug: ContainersCheckout
- name: ContainersList
  property_count: 1
  slug: ContainersList
- name: ContainersPaginatedList
  property_count: 0
  slug: ContainersPaginatedList
- name: ContainersUnarchive
  property_count: 1
  slug: ContainersUnarchive
- name: ConvertToASM
  property_count: 3
  slug: ConvertToASM
- name: ConvertToCSV
  property_count: 6
  slug: ConvertToCSV
- name: CreateConsensusAlignmentAsyncTask
  property_count: 1
  slug: CreateConsensusAlignmentAsyncTask
- name: CreateEntityIntoRegistry
  property_count: 4
  slug: CreateEntityIntoRegistry
- name: CreateNucleotideConsensusAlignmentAsyncTask
  property_count: 1
  slug: CreateNucleotideConsensusAlignmentAsyncTask
- name: CreateNucleotideTemplateAlignmentAsyncTask
  property_count: 1
  slug: CreateNucleotideTemplateAlignmentAsyncTask
- name: CreateTemplateAlignmentAsyncTask
  property_count: 1
  slug: CreateTemplateAlignmentAsyncTask
- name: CreationOrigin
  property_count: 4
  slug: CreationOrigin
- name: CustomEntitiesArchivalChange
  property_count: 2
  slug: CustomEntitiesArchivalChange
- name: CustomEntitiesArchive
  property_count: 2
  slug: CustomEntitiesArchive
- name: CustomEntitiesBulkCreateRequest
  property_count: 1
  slug: CustomEntitiesBulkCreateRequest
- name: CustomEntitiesBulkUpdateRequest
  property_count: 1
  slug: CustomEntitiesBulkUpdateRequest
- name: CustomEntitiesBulkUpsertRequest
  property_count: 1
  slug: CustomEntitiesBulkUpsertRequest
- name: CustomEntitiesList
  property_count: 1
  slug: CustomEntitiesList
- name: CustomEntitiesPaginatedList
  property_count: 2
  slug: CustomEntitiesPaginatedList
- name: CustomEntitiesUnarchive
  property_count: 1
  slug: CustomEntitiesUnarchive
- name: CustomEntity
  property_count: 18
  slug: CustomEntity
- name: CustomEntityBaseRequest
  property_count: 7
  slug: CustomEntityBaseRequest
- name: CustomEntityBaseRequestForCreate
  property_count: 0
  slug: CustomEntityBaseRequestForCreate
- name: CustomEntityBulkCreate
  property_count: 0
  slug: CustomEntityBulkCreate
- name: CustomEntityBulkUpdate
  property_count: 1
  slug: CustomEntityBulkUpdate
- name: CustomEntityBulkUpsertRequest
  property_count: 0
  slug: CustomEntityBulkUpsertRequest
- name: CustomEntityCreate
  property_count: 0
  slug: CustomEntityCreate
- name: CustomEntityRequestRegistryFields
  property_count: 1
  slug: CustomEntityRequestRegistryFields
- name: CustomEntitySummary
  property_count: 3
  slug: CustomEntitySummary
- name: CustomEntityUpdate
  property_count: 0
  slug: CustomEntityUpdate
- name: CustomEntityUpsertRequest
  property_count: 0
  slug: CustomEntityUpsertRequest
- name: CustomEntityWithEntityType
  property_count: 1
  slug: CustomEntityWithEntityType
- name: CustomField
  property_count: 1
  slug: CustomField
- name: CustomFields
  property_count: 0
  slug: CustomFields
- name: CustomNotation
  property_count: 3
  slug: CustomNotation
- name: CustomNotationAlias
  property_count: 9
  slug: CustomNotationAlias
- name: CustomNotationRequest
  property_count: 2
  slug: CustomNotationRequest
- name: CustomNotationsPaginatedList
  property_count: 1
  slug: CustomNotationsPaginatedList
- name: DataFrame
  property_count: 3
  slug: DataFrame
- name: DataFrameColumnMetadata
  property_count: 2
  slug: DataFrameColumnMetadata
- name: DataFrameColumnTypeMetadata
  property_count: 3
  slug: DataFrameColumnTypeMetadata
- name: DataFrameColumnTypeNameEnum
  property_count: 1
  slug: DataFrameColumnTypeNameEnum
- name: DataFrameCreate
  property_count: 1
  slug: DataFrameCreate
- name: DataFrameCreateManifest
  property_count: 1
  slug: DataFrameCreateManifest
- name: DataFrameManifest
  property_count: 1
  slug: DataFrameManifest
- name: DataFrameUpdate
  property_count: 1
  slug: DataFrameUpdate
- name: Dataset
  property_count: 10
  slug: Dataset
- name: DatasetCreate
  property_count: 5
  slug: DatasetCreate
- name: DatasetUpdate
  property_count: 3
  slug: DatasetUpdate
- name: DatasetsArchivalChange
  property_count: 1
  slug: DatasetsArchivalChange
- name: DatasetsArchive
  property_count: 2
  slug: DatasetsArchive
- name: DatasetsPaginatedList
  property_count: 2
  slug: DatasetsPaginatedList
- name: DatasetsUnarchive
  property_count: 1
  slug: DatasetsUnarchive
- name: DateAppConfigItem
  property_count: 2
  slug: DateAppConfigItem
- name: DatetimeAppConfigItem
  property_count: 2
  slug: DatetimeAppConfigItem
- name: DeprecatedAutomationOutputProcessorsPaginatedList
  property_count: 2
  slug: DeprecatedAutomationOutputProcessorsPaginatedList
- name: DeprecatedContainerVolumeForInput
  property_count: 2
  slug: DeprecatedContainerVolumeForInput
- name: DeprecatedContainerVolumeForResponse
  property_count: 0
  slug: DeprecatedContainerVolumeForResponse
- name: DeprecatedEntitySchema
  property_count: 1
  slug: DeprecatedEntitySchema
- name: DeprecatedEntitySchemasList
  property_count: 1
  slug: DeprecatedEntitySchemasList
- name: DnaAlignment
  property_count: 1
  slug: DnaAlignment
- name: DnaAlignmentBase
  property_count: 5
  slug: DnaAlignmentBase
- name: DnaAlignmentSummary
  property_count: 7
  slug: DnaAlignmentSummary
- name: DnaAlignmentsPaginatedList
  property_count: 1
  slug: DnaAlignmentsPaginatedList
- name: DnaAnnotation
  property_count: 4
  slug: DnaAnnotation
- name: DnaConsensusAlignmentCreate
  property_count: 2
  slug: DnaConsensusAlignmentCreate
- name: DnaOligo
  property_count: 6
  slug: DnaOligo
- name: DnaOligoBulkUpdate
  property_count: 1
  slug: DnaOligoBulkUpdate
- name: DnaOligoCreate
  property_count: 2
  slug: DnaOligoCreate
- name: DnaOligoUpdate
  property_count: 2
  slug: DnaOligoUpdate
- name: DnaOligoWithEntityType
  property_count: 1
  slug: DnaOligoWithEntityType
- name: DnaOligosArchivalChange
  property_count: 2
  slug: DnaOligosArchivalChange
- name: DnaOligosArchive
  property_count: 2
  slug: DnaOligosArchive
- name: DnaOligosBulkCreateRequest
  property_count: 1
  slug: DnaOligosBulkCreateRequest
- name: DnaOligosBulkUpdateRequest
  property_count: 1
  slug: DnaOligosBulkUpdateRequest
- name: DnaOligosBulkUpsertRequest
  property_count: 1
  slug: DnaOligosBulkUpsertRequest
- name: DnaOligosPaginatedList
  property_count: 1
  slug: DnaOligosPaginatedList
- name: DnaOligosUnarchive
  property_count: 1
  slug: DnaOligosUnarchive
- name: DnaSequence
  property_count: 27
  slug: DnaSequence
- name: DnaSequenceBaseRequest
  property_count: 13
  slug: DnaSequenceBaseRequest
- name: DnaSequenceBaseRequestForCreate
  property_count: 0
  slug: DnaSequenceBaseRequestForCreate
- name: DnaSequenceBulkCreate
  property_count: 0
  slug: DnaSequenceBulkCreate
- name: DnaSequenceBulkUpdate
  property_count: 1
  slug: DnaSequenceBulkUpdate
- name: DnaSequenceBulkUpsertRequest
  property_count: 0
  slug: DnaSequenceBulkUpsertRequest
- name: DnaSequenceCreate
  property_count: 0
  slug: DnaSequenceCreate
- name: DnaSequencePart
  property_count: 1
  slug: DnaSequencePart
- name: DnaSequenceRequestRegistryFields
  property_count: 1
  slug: DnaSequenceRequestRegistryFields
- name: DnaSequenceSummary
  property_count: 3
  slug: DnaSequenceSummary
- name: DnaSequenceTranscription
  property_count: 4
  slug: DnaSequenceTranscription
- name: DnaSequenceUpdate
  property_count: 0
  slug: DnaSequenceUpdate
- name: DnaSequenceUpsertRequest
  property_count: 0
  slug: DnaSequenceUpsertRequest
- name: DnaSequenceWithEntityType
  property_count: 1
  slug: DnaSequenceWithEntityType
- name: DnaSequencesArchivalChange
  property_count: 2
  slug: DnaSequencesArchivalChange
- name: DnaSequencesArchive
  property_count: 2
  slug: DnaSequencesArchive
- name: DnaSequencesBulkCreateRequest
  property_count: 1
  slug: DnaSequencesBulkCreateRequest
- name: DnaSequencesBulkGet
  property_count: 1
  slug: DnaSequencesBulkGet
- name: DnaSequencesBulkUpdateRequest
  property_count: 1
  slug: DnaSequencesBulkUpdateRequest
- name: DnaSequencesBulkUpsertRequest
  property_count: 1
  slug: DnaSequencesBulkUpsertRequest
- name: DnaSequencesFindMatchingRegion
  property_count: 3
  slug: DnaSequencesFindMatchingRegion
- name: DnaSequencesPaginatedList
  property_count: 2
  slug: DnaSequencesPaginatedList
- name: DnaSequencesUnarchive
  property_count: 1
  slug: DnaSequencesUnarchive
- name: DnaTemplateAlignmentCreate
  property_count: 2
  slug: DnaTemplateAlignmentCreate
- name: DnaTemplateAlignmentFile
  property_count: 2
  slug: DnaTemplateAlignmentFile
- name: Dropdown
  property_count: 2
  slug: Dropdown
- name: DropdownCreate
  property_count: 3
  slug: DropdownCreate
- name: DropdownFieldDefinition
  property_count: 2
  slug: DropdownFieldDefinition
- name: DropdownMultiValueUiBlock
  property_count: 1
  slug: DropdownMultiValueUiBlock
- name: DropdownMultiValueUiBlockCreate
  property_count: 0
  slug: DropdownMultiValueUiBlockCreate
- name: DropdownMultiValueUiBlockUpdate
  property_count: 0
  slug: DropdownMultiValueUiBlockUpdate
- name: DropdownOption
  property_count: 3
  slug: DropdownOption
- name: DropdownOptionCreate
  property_count: 1
  slug: DropdownOptionCreate
- name: DropdownOptionUpdate
  property_count: 2
  slug: DropdownOptionUpdate
- name: DropdownOptionsArchivalChange
  property_count: 1
  slug: DropdownOptionsArchivalChange
- name: DropdownOptionsArchive
  property_count: 2
  slug: DropdownOptionsArchive
- name: DropdownOptionsUnarchive
  property_count: 1
  slug: DropdownOptionsUnarchive
- name: DropdownSummariesPaginatedList
  property_count: 2
  slug: DropdownSummariesPaginatedList
- name: DropdownSummary
  property_count: 2
  slug: DropdownSummary
- name: DropdownUiBlock
  property_count: 1
  slug: DropdownUiBlock
- name: DropdownUiBlockCreate
  property_count: 0
  slug: DropdownUiBlockCreate
- name: DropdownUiBlockUpdate
  property_count: 0
  slug: DropdownUiBlockUpdate
- name: DropdownUpdate
  property_count: 1
  slug: DropdownUpdate
- name: DropdownsRegistryList
  property_count: 1
  slug: DropdownsRegistryList
- name: EmptyObject
  property_count: 0
  slug: EmptyObject
- name: EntitiesBulkUpsertRequest
  property_count: 6
  slug: EntitiesBulkUpsertRequest
- name: Entity
  property_count: 0
  slug: Entity
- name: EntityArchiveReason
  property_count: 0
  slug: EntityArchiveReason
- name: EntityBulkUpsertBaseRequest
  property_count: 1
  slug: EntityBulkUpsertBaseRequest
- name: EntityLabels
  property_count: 3
  slug: EntityLabels
- name: EntityOrInaccessibleResource
  property_count: 0
  slug: EntityOrInaccessibleResource
- name: EntityRegisteredEvent
  property_count: 2
  slug: EntityRegisteredEvent
- name: EntitySchema
  property_count: 6
  slug: EntitySchema
- name: EntitySchemaAppConfigItem
  property_count: 3
  slug: EntitySchemaAppConfigItem
- name: EntitySchemasPaginatedList
  property_count: 2
  slug: EntitySchemasPaginatedList
- name: EntityUpsertBaseRequest
  property_count: 5
  slug: EntityUpsertBaseRequest
- name: Entries
  property_count: 1
  slug: Entries
- name: EntriesArchivalChange
  property_count: 1
  slug: EntriesArchivalChange
- name: EntriesArchive
  property_count: 2
  slug: EntriesArchive
- name: EntriesPaginatedList
  property_count: 2
  slug: EntriesPaginatedList
- name: EntriesUnarchive
  property_count: 1
  slug: EntriesUnarchive
- name: Entry
  property_count: 18
  slug: Entry
- name: EntryById
  property_count: 1
  slug: EntryById
- name: EntryCreate
  property_count: 8
  slug: EntryCreate
- name: EntryCreatedEvent
  property_count: 2
  slug: EntryCreatedEvent
- name: EntryDay
  property_count: 3
  slug: EntryDay
- name: EntryExternalFile
  property_count: 4
  slug: EntryExternalFile
- name: EntryExternalFileById
  property_count: 1
  slug: EntryExternalFileById
- name: EntryLink
  property_count: 3
  slug: EntryLink
- name: EntryNotePart
  property_count: 0
  slug: EntryNotePart
- name: EntryReviewProcess
  property_count: 5
  slug: EntryReviewProcess
- name: EntrySchema
  property_count: 3
  slug: EntrySchema
- name: EntrySchemaDetailed
  property_count: 2
  slug: EntrySchemaDetailed
- name: EntrySchemasPaginatedList
  property_count: 2
  slug: EntrySchemasPaginatedList
- name: EntryTable
  property_count: 3
  slug: EntryTable
- name: EntryTableCell
  property_count: 2
  slug: EntryTableCell
- name: EntryTableRow
  property_count: 1
  slug: EntryTableRow
- name: EntryTemplate
  property_count: 12
  slug: EntryTemplate
- name: EntryTemplateDay
  property_count: 3
  slug: EntryTemplateDay
- name: EntryTemplateUpdate
  property_count: 5
  slug: EntryTemplateUpdate
- name: EntryTemplatesPaginatedList
  property_count: 2
  slug: EntryTemplatesPaginatedList
- name: EntryUpdate
  property_count: 5
  slug: EntryUpdate
- name: EntryUpdatedAssignedReviewersEvent
  property_count: 2
  slug: EntryUpdatedAssignedReviewersEvent
- name: EntryUpdatedFieldsEvent
  property_count: 2
  slug: EntryUpdatedFieldsEvent
- name: EntryUpdatedReviewRecordEvent
  property_count: 2
  slug: EntryUpdatedReviewRecordEvent
- name: EntryUpdatedReviewSnapshotBetaEvent
  property_count: 2
  slug: EntryUpdatedReviewSnapshotBetaEvent
- name: Enzyme
  property_count: 6
  slug: Enzyme
- name: EnzymesPaginatedList
  property_count: 1
  slug: EnzymesPaginatedList
- name: Event
  property_count: 0
  slug: Event
- name: EventBase
  property_count: 5
  slug: EventBase
- name: EventsPaginatedList
  property_count: 2
  slug: EventsPaginatedList
- name: ExecuteSampleGroups
  property_count: 0
  slug: ExecuteSampleGroups
- name: ExperimentalWellRole
  property_count: 3
  slug: ExperimentalWellRole
- name: ExportAuditLogAsyncTask
  property_count: 1
  slug: ExportAuditLogAsyncTask
- name: ExportItemRequest
  property_count: 2
  slug: ExportItemRequest
- name: ExportsAsyncTask
  property_count: 1
  slug: ExportsAsyncTask
- name: ExternalFileNotePart
  property_count: 4
  slug: ExternalFileNotePart
- name: Feature
  property_count: 2
  slug: Feature
- name: FeatureBase
  property_count: 5
  slug: FeatureBase
- name: FeatureBulkCreate
  property_count: 0
  slug: FeatureBulkCreate
- name: FeatureCreate
  property_count: 1
  slug: FeatureCreate
- name: FeatureLibrariesPaginatedList
  property_count: 1
  slug: FeatureLibrariesPaginatedList
- name: FeatureLibrary
  property_count: 5
  slug: FeatureLibrary
- name: FeatureLibraryBase
  property_count: 2
  slug: FeatureLibraryBase
- name: FeatureLibraryCreate
  property_count: 1
  slug: FeatureLibraryCreate
- name: FeatureLibraryUpdate
  property_count: 0
  slug: FeatureLibraryUpdate
- name: FeatureUpdate
  property_count: 0
  slug: FeatureUpdate
- name: FeaturesBulkCreateRequest
  property_count: 1
  slug: FeaturesBulkCreateRequest
- name: FeaturesPaginatedList
  property_count: 1
  slug: FeaturesPaginatedList
- name: Field
  property_count: 5
  slug: Field
- name: FieldAppConfigItem
  property_count: 2
  slug: FieldAppConfigItem
- name: FieldDefinition
  property_count: 6
  slug: FieldDefinition
- name: FieldType
  property_count: 0
  slug: FieldType
- name: FieldValueWithResolution
  property_count: 0
  slug: FieldValueWithResolution
- name: FieldWithResolution
  property_count: 1
  slug: FieldWithResolution
- name: Fields
  property_count: 0
  slug: Fields
- name: FieldsWithResolution
  property_count: 0
  slug: FieldsWithResolution
- name: File
  property_count: 10
  slug: File
- name: FileCreate
  property_count: 4
  slug: FileCreate
- name: FileStatus
  property_count: 2
  slug: FileStatus
- name: FileUpdate
  property_count: 4
  slug: FileUpdate
- name: FileUploadUiBlock
  property_count: 3
  slug: FileUploadUiBlock
- name: FileUploadUiBlockCreate
  property_count: 0
  slug: FileUploadUiBlockCreate
- name: FileUploadUiBlockUpdate
  property_count: 0
  slug: FileUploadUiBlockUpdate
- name: FilesArchivalChange
  property_count: 1
  slug: FilesArchivalChange
- name: FilesArchive
  property_count: 2
  slug: FilesArchive
- name: FilesPaginatedList
  property_count: 2
  slug: FilesPaginatedList
- name: FilesUnarchive
  property_count: 1
  slug: FilesUnarchive
- name: FindMatchingRegionsAsyncTask
  property_count: 1
  slug: FindMatchingRegionsAsyncTask
- name: FindMatchingRegionsDnaAsyncTask
  property_count: 1
  slug: FindMatchingRegionsDnaAsyncTask
- name: FloatAppConfigItem
  property_count: 2
  slug: FloatAppConfigItem
- name: FloatFieldDefinition
  property_count: 6
  slug: FloatFieldDefinition
- name: Folder
  property_count: 5
  slug: Folder
- name: FolderCreate
  property_count: 2
  slug: FolderCreate
- name: FoldersArchivalChange
  property_count: 8
  slug: FoldersArchivalChange
- name: FoldersArchive
  property_count: 2
  slug: FoldersArchive
- name: FoldersPaginatedList
  property_count: 2
  slug: FoldersPaginatedList
- name: FoldersUnarchive
  property_count: 1
  slug: FoldersUnarchive
- name: ForbiddenError
  property_count: 1
  slug: ForbiddenError
- name: ForbiddenRestrictedSampleError
  property_count: 1
  slug: ForbiddenRestrictedSampleError
- name: GenericApiIdentifiedAppConfigItem
  property_count: 2
  slug: GenericApiIdentifiedAppConfigItem
- name: GenericEntity
  property_count: 17
  slug: GenericEntity
- name: InaccessibleResource
  property_count: 3
  slug: InaccessibleResource
- name: Ingredient
  property_count: 10
  slug: Ingredient
- name: IngredientMeasurementUnits
  property_count: 0
  slug: IngredientMeasurementUnits
- name: IngredientWriteParams
  property_count: 8
  slug: IngredientWriteParams
- name: InitialTable
  property_count: 2
  slug: InitialTable
- name: InstrumentQuery
  property_count: 8
  slug: InstrumentQuery
- name: IntegerAppConfigItem
  property_count: 2
  slug: IntegerAppConfigItem
- name: IntegerFieldDefinition
  property_count: 4
  slug: IntegerFieldDefinition
- name: InteractiveUiBlock
  property_count: 2
  slug: InteractiveUiBlock
- name: InventoryContainerTableNotePart
  property_count: 3
  slug: InventoryContainerTableNotePart
- name: InventoryPlateTableNotePart
  property_count: 4
  slug: InventoryPlateTableNotePart
- name: JsonAppConfigItem
  property_count: 2
  slug: JsonAppConfigItem
- name: LabAutomationBenchlingAppError
  property_count: 1
  slug: LabAutomationBenchlingAppError
- name: LabAutomationBenchlingAppErrors
  property_count: 1
  slug: LabAutomationBenchlingAppErrors
- name: LabAutomationTransform
  property_count: 9
  slug: LabAutomationTransform
- name: LabAutomationTransformUpdate
  property_count: 2
  slug: LabAutomationTransformUpdate
- name: LabelTemplate
  property_count: 3
  slug: LabelTemplate
- name: LabelTemplatesList
  property_count: 1
  slug: LabelTemplatesList
- name: LegacyWorkflow
  property_count: 6
  slug: LegacyWorkflow
- name: LegacyWorkflowList
  property_count: 1
  slug: LegacyWorkflowList
- name: LegacyWorkflowPatch
  property_count: 3
  slug: LegacyWorkflowPatch
- name: LegacyWorkflowSample
  property_count: 5
  slug: LegacyWorkflowSample
- name: LegacyWorkflowSampleList
  property_count: 1
  slug: LegacyWorkflowSampleList
- name: LegacyWorkflowStage
  property_count: 3
  slug: LegacyWorkflowStage
- name: LegacyWorkflowStageList
  property_count: 1
  slug: LegacyWorkflowStageList
- name: LegacyWorkflowStageRun
  property_count: 4
  slug: LegacyWorkflowStageRun
- name: LegacyWorkflowStageRunList
  property_count: 1
  slug: LegacyWorkflowStageRunList
- name: LinkedAppConfigResource
  property_count: 0
  slug: LinkedAppConfigResource
- name: LinkedAppConfigResourceMixin
  property_count: 1
  slug: LinkedAppConfigResourceMixin
- name: LinkedAppConfigResourceSummary
  property_count: 2
  slug: LinkedAppConfigResourceSummary
- name: ListingError
  property_count: 1
  slug: ListingError
- name: Location
  property_count: 14
  slug: Location
- name: LocationCreate
  property_count: 5
  slug: LocationCreate
- name: LocationSchema
  property_count: 2
  slug: LocationSchema
- name: LocationSchemasList
  property_count: 1
  slug: LocationSchemasList
- name: LocationSchemasPaginatedList
  property_count: 1
  slug: LocationSchemasPaginatedList
- name: LocationUpdate
  property_count: 3
  slug: LocationUpdate
- name: LocationsArchivalChange
  property_count: 4
  slug: LocationsArchivalChange
- name: LocationsArchive
  property_count: 3
  slug: LocationsArchive
- name: LocationsBulkGet
  property_count: 1
  slug: LocationsBulkGet
- name: LocationsPaginatedList
  property_count: 2
  slug: LocationsPaginatedList
- name: LocationsUnarchive
  property_count: 1
  slug: LocationsUnarchive
- name: LookupTableNotePart
  property_count: 1
  slug: LookupTableNotePart
- name: MafftOptions
  property_count: 6
  slug: MafftOptions
- name: MarkdownUiBlock
  property_count: 3
  slug: MarkdownUiBlock
- name: MarkdownUiBlockCreate
  property_count: 0
  slug: MarkdownUiBlockCreate
- name: MarkdownUiBlockUpdate
  property_count: 0
  slug: MarkdownUiBlockUpdate
- name: MatchBasesRequest
  property_count: 6
  slug: MatchBasesRequest
- name: Measurement
  property_count: 2
  slug: Measurement
- name: Membership
  property_count: 2
  slug: Membership
- name: MembershipCreate
  property_count: 2
  slug: MembershipCreate
- name: MembershipUpdate
  property_count: 1
  slug: MembershipUpdate
- name: MembershipsPaginatedList
  property_count: 1
  slug: MembershipsPaginatedList
- name: Mixture
  property_count: 21
  slug: Mixture
- name: MixtureBulkUpdate
  property_count: 1
  slug: MixtureBulkUpdate
- name: MixtureCreate
  property_count: 0
  slug: MixtureCreate
- name: MixtureMeasurementUnits
  property_count: 0
  slug: MixtureMeasurementUnits
- name: MixturePrepTableNotePart
  property_count: 2
  slug: MixturePrepTableNotePart
- name: MixtureUpdate
  property_count: 11
  slug: MixtureUpdate
- name: MixtureWithEntityType
  property_count: 1
  slug: MixtureWithEntityType
- name: MixturesArchivalChange
  property_count: 1
  slug: MixturesArchivalChange
- name: MixturesArchive
  property_count: 2
  slug: MixturesArchive
- name: MixturesBulkCreateRequest
  property_count: 1
  slug: MixturesBulkCreateRequest
- name: MixturesBulkUpdateRequest
  property_count: 1
  slug: MixturesBulkUpdateRequest
- name: MixturesPaginatedList
  property_count: 2
  slug: MixturesPaginatedList
- name: MixturesUnarchive
  property_count: 1
  slug: MixturesUnarchive
- name: Molecule
  property_count: 19
  slug: Molecule
- name: MoleculeBaseRequest
  property_count: 8
  slug: MoleculeBaseRequest
- name: MoleculeBaseRequestForCreate
  property_count: 0
  slug: MoleculeBaseRequestForCreate
- name: MoleculeBulkUpdate
  property_count: 1
  slug: MoleculeBulkUpdate
- name: MoleculeBulkUpsertRequest
  property_count: 0
  slug: MoleculeBulkUpsertRequest
- name: MoleculeCreate
  property_count: 0
  slug: MoleculeCreate
- name: MoleculeStructure
  property_count: 2
  slug: MoleculeStructure
- name: MoleculeUpdate
  property_count: 1
  slug: MoleculeUpdate
- name: MoleculeUpsertRequest
  property_count: 0
  slug: MoleculeUpsertRequest
- name: MoleculeWithEntityType
  property_count: 1
  slug: MoleculeWithEntityType
- name: MoleculesArchivalChange
  property_count: 2
  slug: MoleculesArchivalChange
- name: MoleculesArchive
  property_count: 2
  slug: MoleculesArchive
- name: MoleculesBulkCreateRequest
  property_count: 1
  slug: MoleculesBulkCreateRequest
- name: MoleculesBulkUpdateRequest
  property_count: 1
  slug: MoleculesBulkUpdateRequest
- name: MoleculesBulkUpsertRequest
  property_count: 1
  slug: MoleculesBulkUpsertRequest
- name: MoleculesPaginatedList
  property_count: 1
  slug: MoleculesPaginatedList
- name: MoleculesUnarchive
  property_count: 1
  slug: MoleculesUnarchive
- name: Monomer
  property_count: 17
  slug: Monomer
- name: MonomerBaseRequest
  property_count: 6
  slug: MonomerBaseRequest
- name: MonomerCreate
  property_count: 1
  slug: MonomerCreate
- name: MonomerPolymerType
  property_count: 0
  slug: MonomerPolymerType
- name: MonomerType
  property_count: 0
  slug: MonomerType
- name: MonomerUpdate
  property_count: 0
  slug: MonomerUpdate
- name: MonomerVisualSymbol
  property_count: 0
  slug: MonomerVisualSymbol
- name: MonomersArchivalChange
  property_count: 2
  slug: MonomersArchivalChange
- name: MonomersArchive
  property_count: 2
  slug: MonomersArchive
- name: MonomersPaginatedList
  property_count: 2
  slug: MonomersPaginatedList
- name: MonomersUnarchive
  property_count: 1
  slug: MonomersUnarchive
- name: MultipleContainersTransfer
  property_count: 4
  slug: MultipleContainersTransfer
- name: MultipleContainersTransfersList
  property_count: 1
  slug: MultipleContainersTransfersList
- name: NameTemplatePart
  property_count: 4
  slug: NameTemplatePart
- name: NamingStrategy
  property_count: 0
  slug: NamingStrategy
- name: NotFoundError
  property_count: 1
  slug: NotFoundError
- name: NucleotideAlignment
  property_count: 1
  slug: NucleotideAlignment
- name: NucleotideAlignmentBase
  property_count: 5
  slug: NucleotideAlignmentBase
- name: NucleotideAlignmentFile
  property_count: 2
  slug: NucleotideAlignmentFile
- name: NucleotideAlignmentSummary
  property_count: 7
  slug: NucleotideAlignmentSummary
- name: NucleotideAlignmentsPaginatedList
  property_count: 1
  slug: NucleotideAlignmentsPaginatedList
- name: NucleotideConsensusAlignmentCreate
  property_count: 2
  slug: NucleotideConsensusAlignmentCreate
- name: NucleotideSequencePart
  property_count: 3
  slug: NucleotideSequencePart
- name: NucleotideTemplateAlignmentCreate
  property_count: 1
  slug: NucleotideTemplateAlignmentCreate
- name: OAuthBadRequestError
  property_count: 1
  slug: OAuthBadRequestError
- name: OAuthUnauthorizedError
  property_count: 1
  slug: OAuthUnauthorizedError
- name: Oligo
  property_count: 20
  slug: Oligo
- name: OligoBaseRequest
  property_count: 8
  slug: OligoBaseRequest
- name: OligoBaseRequestForCreate
  property_count: 0
  slug: OligoBaseRequestForCreate
- name: OligoBulkUpsertRequest
  property_count: 0
  slug: OligoBulkUpsertRequest
- name: OligoCreate
  property_count: 0
  slug: OligoCreate
- name: OligoUpdate
  property_count: 0
  slug: OligoUpdate
- name: OligoUpsertRequest
  property_count: 0
  slug: OligoUpsertRequest
- name: OligosArchivalChange
  property_count: 2
  slug: OligosArchivalChange
- name: OligosArchive
  property_count: 2
  slug: OligosArchive
- name: OligosBulkCreateRequest
  property_count: 1
  slug: OligosBulkCreateRequest
- name: OligosBulkGet
  property_count: 1
  slug: OligosBulkGet
- name: OligosPaginatedList
  property_count: 1
  slug: OligosPaginatedList
- name: OligosUnarchive
  property_count: 1
  slug: OligosUnarchive
- name: OptimizeCodons
  property_count: 11
  slug: OptimizeCodons
- name: Organization
  property_count: 3
  slug: Organization
- name: OrganizationSummary
  property_count: 3
  slug: OrganizationSummary
- name: OrganizationsPaginatedList
  property_count: 1
  slug: OrganizationsPaginatedList
- name: Pagination
  property_count: 1
  slug: Pagination
- name: PartySummary
  property_count: 3
  slug: PartySummary
- name: Plate
  property_count: 17
  slug: Plate
- name: PlateCreate
  property_count: 8
  slug: PlateCreate
- name: PlateCreationTableNotePart
  property_count: 2
  slug: PlateCreationTableNotePart
- name: PlateSchema
  property_count: 6
  slug: PlateSchema
- name: PlateSchemasList
  property_count: 1
  slug: PlateSchemasList
- name: PlateSchemasPaginatedList
  property_count: 1
  slug: PlateSchemasPaginatedList
- name: PlateUpdate
  property_count: 4
  slug: PlateUpdate
- name: PlatesArchivalChange
  property_count: 2
  slug: PlatesArchivalChange
- name: PlatesArchive
  property_count: 3
  slug: PlatesArchive
- name: PlatesBulkGet
  property_count: 1
  slug: PlatesBulkGet
- name: PlatesPaginatedList
  property_count: 2
  slug: PlatesPaginatedList
- name: PlatesUnarchive
  property_count: 1
  slug: PlatesUnarchive
- name: Primer
  property_count: 9
  slug: Primer
- name: PrintLabels
  property_count: 3
  slug: PrintLabels
- name: Printer
  property_count: 6
  slug: Printer
- name: PrintersList
  property_count: 1
  slug: PrintersList
- name: Project
  property_count: 4
  slug: Project
- name: ProjectsArchivalChange
  property_count: 9
  slug: ProjectsArchivalChange
- name: ProjectsArchive
  property_count: 2
  slug: ProjectsArchive
- name: ProjectsPaginatedList
  property_count: 2
  slug: ProjectsPaginatedList
- name: ProjectsUnarchive
  property_count: 1
  slug: ProjectsUnarchive
- name: ReducedPattern
  property_count: 2
  slug: ReducedPattern
- name: RegisterEntities
  property_count: 2
  slug: RegisterEntities
- name: RegisteredEntitiesList
  property_count: 1
  slug: RegisteredEntitiesList
- name: RegistrationOrigin
  property_count: 2
  slug: RegistrationOrigin
- name: RegistrationTableNotePart
  property_count: 2
  slug: RegistrationTableNotePart
- name: RegistriesList
  property_count: 1
  slug: RegistriesList
- name: Registry
  property_count: 4
  slug: Registry
- name: RegistrySchema
  property_count: 2
  slug: RegistrySchema
- name: Request
  property_count: 15
  slug: Request
- name: RequestBase
  property_count: 0
  slug: RequestBase
- name: RequestCreate
  property_count: 1
  slug: RequestCreate
- name: RequestCreatedEvent
  property_count: 2
  slug: RequestCreatedEvent
- name: RequestFulfillment
  property_count: 7
  slug: RequestFulfillment
- name: RequestFulfillmentsPaginatedList
  property_count: 2
  slug: RequestFulfillmentsPaginatedList
- name: RequestResponse
  property_count: 2
  slug: RequestResponse
- name: RequestResponseSamplesItemBatch
  property_count: 0
  slug: RequestResponseSamplesItemBatch
- name: RequestResponseSamplesItemEntity
  property_count: 0
  slug: RequestResponseSamplesItemEntity
- name: RequestSampleGroup
  property_count: 2
  slug: RequestSampleGroup
- name: RequestSampleGroupCreate
  property_count: 1
  slug: RequestSampleGroupCreate
- name: RequestSampleGroupSamples
  property_count: 0
  slug: RequestSampleGroupSamples
- name: RequestSampleWithBatch
  property_count: 2
  slug: RequestSampleWithBatch
- name: RequestSampleWithEntity
  property_count: 2
  slug: RequestSampleWithEntity
- name: RequestSchema
  property_count: 4
  slug: RequestSchema
- name: RequestSchemasPaginatedList
  property_count: 2
  slug: RequestSchemasPaginatedList
- name: RequestStatus
  property_count: 0
  slug: RequestStatus
- name: RequestTask
  property_count: 1
  slug: RequestTask
- name: RequestTaskBase
  property_count: 1
  slug: RequestTaskBase
- name: RequestTaskBaseFields
  property_count: 2
  slug: RequestTaskBaseFields
- name: RequestTaskSchema
  property_count: 4
  slug: RequestTaskSchema
- name: RequestTaskSchemasPaginatedList
  property_count: 2
  slug: RequestTaskSchemasPaginatedList
- name: RequestTasksBulkCreate
  property_count: 1
  slug: RequestTasksBulkCreate
- name: RequestTasksBulkCreateRequest
  property_count: 1
  slug: RequestTasksBulkCreateRequest
- name: RequestTasksBulkCreateResponse
  property_count: 1
  slug: RequestTasksBulkCreateResponse
- name: RequestTasksBulkUpdateRequest
  property_count: 1
  slug: RequestTasksBulkUpdateRequest
- name: RequestTasksBulkUpdateResponse
  property_count: 1
  slug: RequestTasksBulkUpdateResponse
- name: RequestTeamAssignee
  property_count: 1
  slug: RequestTeamAssignee
- name: RequestUpdate
  property_count: 1
  slug: RequestUpdate
- name: RequestUpdatedFieldsEvent
  property_count: 2
  slug: RequestUpdatedFieldsEvent
- name: RequestUserAssignee
  property_count: 1
  slug: RequestUserAssignee
- name: RequestWriteBase
  property_count: 6
  slug: RequestWriteBase
- name: RequestWriteTeamAssignee
  property_count: 1
  slug: RequestWriteTeamAssignee
- name: RequestWriteUserAssignee
  property_count: 1
  slug: RequestWriteUserAssignee
- name: RequestsBulkGet
  property_count: 1
  slug: RequestsBulkGet
- name: RequestsPaginatedList
  property_count: 1
  slug: RequestsPaginatedList
- name: ResultsTableNotePart
  property_count: 2
  slug: ResultsTableNotePart
- name: ReviewChange
  property_count: 6
  slug: ReviewChange
- name: ReviewSnapshot
  property_count: 5
  slug: ReviewSnapshot
- name: RnaAnnotation
  property_count: 4
  slug: RnaAnnotation
- name: RnaOligo
  property_count: 7
  slug: RnaOligo
- name: RnaOligoBulkUpdate
  property_count: 1
  slug: RnaOligoBulkUpdate
- name: RnaOligoCreate
  property_count: 2
  slug: RnaOligoCreate
- name: RnaOligoUpdate
  property_count: 2
  slug: RnaOligoUpdate
- name: RnaOligoWithEntityType
  property_count: 1
  slug: RnaOligoWithEntityType
- name: RnaOligosArchivalChange
  property_count: 2
  slug: RnaOligosArchivalChange
- name: RnaOligosArchive
  property_count: 2
  slug: RnaOligosArchive
- name: RnaOligosBulkCreateRequest
  property_count: 1
  slug: RnaOligosBulkCreateRequest
- name: RnaOligosBulkUpdateRequest
  property_count: 1
  slug: RnaOligosBulkUpdateRequest
- name: RnaOligosBulkUpsertRequest
  property_count: 1
  slug: RnaOligosBulkUpsertRequest
- name: RnaOligosPaginatedList
  property_count: 1
  slug: RnaOligosPaginatedList
- name: RnaOligosUnarchive
  property_count: 1
  slug: RnaOligosUnarchive
- name: RnaSequence
  property_count: 29
  slug: RnaSequence
- name: RnaSequenceBaseRequest
  property_count: 14
  slug: RnaSequenceBaseRequest
- name: RnaSequenceBaseRequestForCreate
  property_count: 0
  slug: RnaSequenceBaseRequestForCreate
- name: RnaSequenceBulkCreate
  property_count: 0
  slug: RnaSequenceBulkCreate
- name: RnaSequenceBulkUpdate
  property_count: 1
  slug: RnaSequenceBulkUpdate
- name: RnaSequenceCreate
  property_count: 0
  slug: RnaSequenceCreate
- name: RnaSequencePart
  property_count: 1
  slug: RnaSequencePart
- name: RnaSequenceRequestRegistryFields
  property_count: 1
  slug: RnaSequenceRequestRegistryFields
- name: RnaSequenceUpdate
  property_count: 0
  slug: RnaSequenceUpdate
- name: RnaSequenceWithEntityType
  property_count: 1
  slug: RnaSequenceWithEntityType
- name: RnaSequencesArchivalChange
  property_count: 1
  slug: RnaSequencesArchivalChange
- name: RnaSequencesArchive
  property_count: 2
  slug: RnaSequencesArchive
- name: RnaSequencesBulkCreateRequest
  property_count: 1
  slug: RnaSequencesBulkCreateRequest
- name: RnaSequencesBulkGet
  property_count: 1
  slug: RnaSequencesBulkGet
- name: RnaSequencesBulkUpdateRequest
  property_count: 1
  slug: RnaSequencesBulkUpdateRequest
- name: RnaSequencesPaginatedList
  property_count: 2
  slug: RnaSequencesPaginatedList
- name: RnaSequencesUnarchive
  property_count: 1
  slug: RnaSequencesUnarchive
- name: SampleGroup
  property_count: 2
  slug: SampleGroup
- name: SampleGroupStatus
  property_count: 0
  slug: SampleGroupStatus
- name: SampleGroupStatusUpdate
  property_count: 2
  slug: SampleGroupStatusUpdate
- name: SampleGroupsStatusUpdate
  property_count: 1
  slug: SampleGroupsStatusUpdate
- name: SampleRestrictionStatus
  property_count: 0
  slug: SampleRestrictionStatus
- name: Schema
  property_count: 5
  slug: Schema
- name: SchemaDependencySubtypes
  property_count: 0
  slug: SchemaDependencySubtypes
- name: SchemaFieldsQueryParam
  property_count: 0
  slug: SchemaFieldsQueryParam
- name: SchemaLinkFieldDefinition
  property_count: 2
  slug: SchemaLinkFieldDefinition
- name: SchemaSummary
  property_count: 2
  slug: SchemaSummary
- name: SearchBasesRequest
  property_count: 7
  slug: SearchBasesRequest
- name: SearchInputMultiValueUiBlock
  property_count: 1
  slug: SearchInputMultiValueUiBlock
- name: SearchInputMultiValueUiBlockCreate
  property_count: 0
  slug: SearchInputMultiValueUiBlockCreate
- name: SearchInputMultiValueUiBlockUpdate
  property_count: 0
  slug: SearchInputMultiValueUiBlockUpdate
- name: SearchInputUiBlock
  property_count: 1
  slug: SearchInputUiBlock
- name: SearchInputUiBlockCreate
  property_count: 0
  slug: SearchInputUiBlockCreate
- name: SearchInputUiBlockItemType
  property_count: 0
  slug: SearchInputUiBlockItemType
- name: SearchInputUiBlockUpdate
  property_count: 0
  slug: SearchInputUiBlockUpdate
- name: SectionUiBlock
  property_count: 2
  slug: SectionUiBlock
- name: SectionUiBlockCreate
  property_count: 0
  slug: SectionUiBlockCreate
- name: SectionUiBlockUpdate
  property_count: 0
  slug: SectionUiBlockUpdate
- name: SecureTextAppConfigItem
  property_count: 2
  slug: SecureTextAppConfigItem
- name: SelectorInputMultiValueUiBlock
  property_count: 1
  slug: SelectorInputMultiValueUiBlock
- name: SelectorInputMultiValueUiBlockCreate
  property_count: 0
  slug: SelectorInputMultiValueUiBlockCreate
- name: SelectorInputMultiValueUiBlockUpdate
  property_count: 0
  slug: SelectorInputMultiValueUiBlockUpdate
- name: SelectorInputUiBlock
  property_count: 1
  slug: SelectorInputUiBlock
- name: SelectorInputUiBlockCreate
  property_count: 0
  slug: SelectorInputUiBlockCreate
- name: SelectorInputUiBlockUpdate
  property_count: 0
  slug: SelectorInputUiBlockUpdate
- name: SequenceFeatureBase
  property_count: 4
  slug: SequenceFeatureBase
- name: SequenceFeatureCustomField
  property_count: 2
  slug: SequenceFeatureCustomField
- name: SimpleFieldDefinition
  property_count: 1
  slug: SimpleFieldDefinition
- name: SimpleNotePart
  property_count: 3
  slug: SimpleNotePart
- name: StageEntry
  property_count: 16
  slug: StageEntry
- name: StageEntryCreatedEvent
  property_count: 0
  slug: StageEntryCreatedEvent
- name: StageEntryUpdatedAssignedReviewersEvent
  property_count: 2
  slug: StageEntryUpdatedAssignedReviewersEvent
- name: StageEntryUpdatedFieldsEvent
  property_count: 2
  slug: StageEntryUpdatedFieldsEvent
- name: StageEntryUpdatedReviewRecordEvent
  property_count: 2
  slug: StageEntryUpdatedReviewRecordEvent
- name: StructuredTableApiIdentifiers
  property_count: 3
  slug: StructuredTableApiIdentifiers
- name: StructuredTableColumnInfo
  property_count: 3
  slug: StructuredTableColumnInfo
- name: TableNotePart
  property_count: 4
  slug: TableNotePart
- name: TableUiBlock
  property_count: 3
  slug: TableUiBlock
- name: TableUiBlockCreate
  property_count: 0
  slug: TableUiBlockCreate
- name: TableUiBlockDataFrameSource
  property_count: 2
  slug: TableUiBlockDataFrameSource
- name: TableUiBlockDatasetSource
  property_count: 2
  slug: TableUiBlockDatasetSource
- name: TableUiBlockSource
  property_count: 0
  slug: TableUiBlockSource
- name: TableUiBlockUpdate
  property_count: 0
  slug: TableUiBlockUpdate
- name: Team
  property_count: 1
  slug: Team
- name: TeamCreate
  property_count: 3
  slug: TeamCreate
- name: TeamSummary
  property_count: 2
  slug: TeamSummary
- name: TeamUpdate
  property_count: 2
  slug: TeamUpdate
- name: TeamsPaginatedList
  property_count: 1
  slug: TeamsPaginatedList
- name: TextAppConfigItem
  property_count: 2
  slug: TextAppConfigItem
- name: TextBoxNotePart
  property_count: 4
  slug: TextBoxNotePart
- name: TextInputUiBlock
  property_count: 2
  slug: TextInputUiBlock
- name: TextInputUiBlockCreate
  property_count: 0
  slug: TextInputUiBlockCreate
- name: TextInputUiBlockUpdate
  property_count: 0
  slug: TextInputUiBlockUpdate
- name: TokenCreate
  property_count: 3
  slug: TokenCreate
- name: TokenResponse
  property_count: 3
  slug: TokenResponse
- name: TransfersAsyncTask
  property_count: 1
  slug: TransfersAsyncTask
- name: Translation
  property_count: 7
  slug: Translation
- name: UnitSummary
  property_count: 4
  slug: UnitSummary
- name: UnregisterEntities
  property_count: 2
  slug: UnregisterEntities
- name: UpdateEventMixin
  property_count: 1
  slug: UpdateEventMixin
- name: User
  property_count: 4
  slug: User
- name: UserActivity
  property_count: 2
  slug: UserActivity
- name: UserBulkCreateRequest
  property_count: 1
  slug: UserBulkCreateRequest
- name: UserBulkUpdate
  property_count: 1
  slug: UserBulkUpdate
- name: UserBulkUpdateRequest
  property_count: 1
  slug: UserBulkUpdateRequest
- name: UserCreate
  property_count: 3
  slug: UserCreate
- name: UserInputMultiValueUiBlock
  property_count: 3
  slug: UserInputMultiValueUiBlock
- name: UserInputUiBlock
  property_count: 3
  slug: UserInputUiBlock
- name: UserSummary
  property_count: 0
  slug: UserSummary
- name: UserUpdate
  property_count: 4
  slug: UserUpdate
- name: UserValidation
  property_count: 2
  slug: UserValidation
- name: UsersPaginatedList
  property_count: 1
  slug: UsersPaginatedList
- name: WarehouseCredentialSummary
  property_count: 6
  slug: WarehouseCredentialSummary
- name: WarehouseCredentials
  property_count: 3
  slug: WarehouseCredentials
- name: WarehouseCredentialsCreate
  property_count: 1
  slug: WarehouseCredentialsCreate
- name: Well
  property_count: 22
  slug: Well
- name: WellOrInaccessibleResource
  property_count: 0
  slug: WellOrInaccessibleResource
- name: WorkflowEndNodeDetails
  property_count: 3
  slug: WorkflowEndNodeDetails
- name: WorkflowFlowchart
  property_count: 7
  slug: WorkflowFlowchart
- name: WorkflowFlowchartConfigSummary
  property_count: 2
  slug: WorkflowFlowchartConfigSummary
- name: WorkflowFlowchartConfigVersion
  property_count: 4
  slug: WorkflowFlowchartConfigVersion
- name: WorkflowFlowchartEdgeConfig
  property_count: 3
  slug: WorkflowFlowchartEdgeConfig
- name: WorkflowFlowchartNodeConfig
  property_count: 3
  slug: WorkflowFlowchartNodeConfig
- name: WorkflowFlowchartPaginatedList
  property_count: 2
  slug: WorkflowFlowchartPaginatedList
- name: WorkflowList
  property_count: 1
  slug: WorkflowList
- name: WorkflowNodeTaskGroupSummary
  property_count: 1
  slug: WorkflowNodeTaskGroupSummary
- name: WorkflowOutput
  property_count: 12
  slug: WorkflowOutput
- name: WorkflowOutputArchiveReason
  property_count: 0
  slug: WorkflowOutputArchiveReason
- name: WorkflowOutputBulkCreate
  property_count: 0
  slug: WorkflowOutputBulkCreate
- name: WorkflowOutputBulkUpdate
  property_count: 1
  slug: WorkflowOutputBulkUpdate
- name: WorkflowOutputCreate
  property_count: 1
  slug: WorkflowOutputCreate
- name: WorkflowOutputCreatedEvent
  property_count: 2
  slug: WorkflowOutputCreatedEvent
- name: WorkflowOutputNodeDetails
  property_count: 3
  slug: WorkflowOutputNodeDetails
- name: WorkflowOutputSchema
  property_count: 1
  slug: WorkflowOutputSchema
- name: WorkflowOutputSummary
  property_count: 2
  slug: WorkflowOutputSummary
- name: WorkflowOutputUpdate
  property_count: 0
  slug: WorkflowOutputUpdate
- name: WorkflowOutputUpdatedFieldsEvent
  property_count: 2
  slug: WorkflowOutputUpdatedFieldsEvent
- name: WorkflowOutputWriteBase
  property_count: 1
  slug: WorkflowOutputWriteBase
- name: WorkflowOutputsArchivalChange
  property_count: 1
  slug: WorkflowOutputsArchivalChange
- name: WorkflowOutputsArchive
  property_count: 2
  slug: WorkflowOutputsArchive
- name: WorkflowOutputsBulkCreateRequest
  property_count: 1
  slug: WorkflowOutputsBulkCreateRequest
- name: WorkflowOutputsBulkUpdateRequest
  property_count: 1
  slug: WorkflowOutputsBulkUpdateRequest
- name: WorkflowOutputsPaginatedList
  property_count: 2
  slug: WorkflowOutputsPaginatedList
- name: WorkflowOutputsUnarchive
  property_count: 1
  slug: WorkflowOutputsUnarchive
- name: WorkflowPatch
  property_count: 3
  slug: WorkflowPatch
- name: WorkflowRootNodeDetails
  property_count: 3
  slug: WorkflowRootNodeDetails
- name: WorkflowRouterFunction
  property_count: 4
  slug: WorkflowRouterFunction
- name: WorkflowRouterNodeDetails
  property_count: 4
  slug: WorkflowRouterNodeDetails
- name: WorkflowSample
  property_count: 5
  slug: WorkflowSample
- name: WorkflowSampleList
  property_count: 1
  slug: WorkflowSampleList
- name: WorkflowStage
  property_count: 3
  slug: WorkflowStage
- name: WorkflowStageList
  property_count: 1
  slug: WorkflowStageList
- name: WorkflowStageRun
  property_count: 4
  slug: WorkflowStageRun
- name: WorkflowStageRunList
  property_count: 1
  slug: WorkflowStageRunList
- name: WorkflowTask
  property_count: 9
  slug: WorkflowTask
- name: WorkflowTaskArchiveReason
  property_count: 0
  slug: WorkflowTaskArchiveReason
- name: WorkflowTaskBase
  property_count: 15
  slug: WorkflowTaskBase
- name: WorkflowTaskBulkCreate
  property_count: 0
  slug: WorkflowTaskBulkCreate
- name: WorkflowTaskBulkUpdate
  property_count: 1
  slug: WorkflowTaskBulkUpdate
- name: WorkflowTaskCreate
  property_count: 1
  slug: WorkflowTaskCreate
- name: WorkflowTaskCreatedEvent
  property_count: 2
  slug: WorkflowTaskCreatedEvent
- name: WorkflowTaskExecutionOrigin
  property_count: 3
  slug: WorkflowTaskExecutionOrigin
- name: WorkflowTaskGroup
  property_count: 6
  slug: WorkflowTaskGroup
- name: WorkflowTaskGroupArchiveReason
  property_count: 0
  slug: WorkflowTaskGroupArchiveReason
- name: WorkflowTaskGroupBase
  property_count: 12
  slug: WorkflowTaskGroupBase
- name: WorkflowTaskGroupCreate
  property_count: 1
  slug: WorkflowTaskGroupCreate
- name: WorkflowTaskGroupCreatedEvent
  property_count: 2
  slug: WorkflowTaskGroupCreatedEvent
- name: WorkflowTaskGroupMappingCompletedEvent
  property_count: 2
  slug: WorkflowTaskGroupMappingCompletedEvent
- name: WorkflowTaskGroupSummary
  property_count: 3
  slug: WorkflowTaskGroupSummary
- name: WorkflowTaskGroupUpdate
  property_count: 0
  slug: WorkflowTaskGroupUpdate
- name: WorkflowTaskGroupUpdatedWatchersEvent
  property_count: 2
  slug: WorkflowTaskGroupUpdatedWatchersEvent
- name: WorkflowTaskGroupWriteBase
  property_count: 3
  slug: WorkflowTaskGroupWriteBase
- name: WorkflowTaskGroupsArchivalChange
  property_count: 1
  slug: WorkflowTaskGroupsArchivalChange
- name: WorkflowTaskGroupsArchive
  property_count: 2
  slug: WorkflowTaskGroupsArchive
- name: WorkflowTaskGroupsPaginatedList
  property_count: 2
  slug: WorkflowTaskGroupsPaginatedList
- name: WorkflowTaskGroupsUnarchive
  property_count: 1
  slug: WorkflowTaskGroupsUnarchive
- name: WorkflowTaskNodeDetails
  property_count: 3
  slug: WorkflowTaskNodeDetails
- name: WorkflowTaskSchema
  property_count: 4
  slug: WorkflowTaskSchema
- name: WorkflowTaskSchemaBase
  property_count: 10
  slug: WorkflowTaskSchemaBase
- name: WorkflowTaskSchemaSummary
  property_count: 2
  slug: WorkflowTaskSchemaSummary
- name: WorkflowTaskSchemasPaginatedList
  property_count: 2
  slug: WorkflowTaskSchemasPaginatedList
- name: WorkflowTaskStatus
  property_count: 3
  slug: WorkflowTaskStatus
- name: WorkflowTaskStatusLifecycle
  property_count: 5
  slug: WorkflowTaskStatusLifecycle
- name: WorkflowTaskStatusLifecycleTransition
  property_count: 2
  slug: WorkflowTaskStatusLifecycleTransition
- name: WorkflowTaskSummary
  property_count: 2
  slug: WorkflowTaskSummary
- name: WorkflowTaskUpdate
  property_count: 1
  slug: WorkflowTaskUpdate
- name: WorkflowTaskUpdatedAssigneeEvent
  property_count: 2
  slug: WorkflowTaskUpdatedAssigneeEvent
- name: WorkflowTaskUpdatedFieldsEvent
  property_count: 2
  slug: WorkflowTaskUpdatedFieldsEvent
- name: WorkflowTaskUpdatedScheduledOnEvent
  property_count: 2
  slug: WorkflowTaskUpdatedScheduledOnEvent
- name: WorkflowTaskUpdatedStatusEvent
  property_count: 2
  slug: WorkflowTaskUpdatedStatusEvent
- name: WorkflowTaskWriteBase
  property_count: 3
  slug: WorkflowTaskWriteBase
- name: WorkflowTasksArchivalChange
  property_count: 1
  slug: WorkflowTasksArchivalChange
- name: WorkflowTasksArchive
  property_count: 2
  slug: WorkflowTasksArchive
- name: WorkflowTasksBulkCopyRequest
  property_count: 1
  slug: WorkflowTasksBulkCopyRequest
- name: WorkflowTasksBulkCreateRequest
  property_count: 1
  slug: WorkflowTasksBulkCreateRequest
- name: WorkflowTasksBulkUpdateRequest
  property_count: 1
  slug: WorkflowTasksBulkUpdateRequest
- name: WorkflowTasksPaginatedList
  property_count: 2
  slug: WorkflowTasksPaginatedList
- name: WorkflowTasksUnarchive
  property_count: 1
  slug: WorkflowTasksUnarchive
- name: WorksheetReviewChanges
  property_count: 9
  slug: WorksheetReviewChanges
- name: WorksheetUpdatedReviewSnapshotBetaEvent
  property_count: 2
  slug: WorksheetUpdatedReviewSnapshotBetaEvent
- name: AaSequence
  property_count: 21
  slug: benchling-aa-sequence
- name: AaSequencesArchivalChange
  property_count: 2
  slug: benchling-aa-sequences-archival-change
- name: AaSequencesFindMatchingRegion
  property_count: 3
  slug: benchling-aa-sequences-find-matching-region
- name: AaSequencesMatchBases
  property_count: 6
  slug: benchling-aa-sequences-match-bases
- name: AaSequencesSearchBases
  property_count: 6
  slug: benchling-aa-sequences-search-bases
- name: AppConfigItemCreate
  property_count: 0
  slug: benchling-app-config-item-create
- name: AppConfigItem
  property_count: 0
  slug: benchling-app-config-item
- name: AppConfigItemUpdate
  property_count: 0
  slug: benchling-app-config-item-update
- name: AppSessionCreate
  property_count: 4
  slug: benchling-app-session-create
- name: AppSession
  property_count: 8
  slug: benchling-app-session
- name: AssayResultIdsRequest
  property_count: 1
  slug: benchling-assay-result-ids-request
- name: AssayResult
  property_count: 14
  slug: benchling-assay-result
- name: AssayResultsArchive
  property_count: 2
  slug: benchling-assay-results-archive
- name: AssayResultsBulkCreateInTableRequest
  property_count: 2
  slug: benchling-assay-results-bulk-create-in-table-request
- name: AssayResultsBulkCreateRequest
  property_count: 1
  slug: benchling-assay-results-bulk-create-request
- name: AssayResultsCreateResponse
  property_count: 2
  slug: benchling-assay-results-create-response
- name: AssayRun
  property_count: 14
  slug: benchling-assay-run
- name: AssayRunUpdate
  property_count: 2
  slug: benchling-assay-run-update
- name: AssayRunsArchive
  property_count: 2
  slug: benchling-assay-runs-archive
- name: AssayRunsUnarchive
  property_count: 1
  slug: benchling-assay-runs-unarchive
- name: AsyncTaskLink
  property_count: 1
  slug: benchling-async-task-link
- name: AuditLogExport
  property_count: 1
  slug: benchling-audit-log-export
- name: AutomationFileInputsPaginatedList
  property_count: 2
  slug: benchling-automation-file-inputs-paginated-list
- name: AutomationInputGenerator
  property_count: 9
  slug: benchling-automation-input-generator
- name: AutomationOutputProcessorCreate
  property_count: 7
  slug: benchling-automation-output-processor-create
- name: AutomationOutputProcessor
  property_count: 13
  slug: benchling-automation-output-processor
- name: AutomationOutputProcessorsArchive
  property_count: 2
  slug: benchling-automation-output-processors-archive
- name: BackTranslate
  property_count: 11
  slug: benchling-back-translate
- name: BarcodeValidationResults
  property_count: 1
  slug: benchling-barcode-validation-results
- name: BarcodesList
  property_count: 1
  slug: benchling-barcodes-list
- name: BenchlingApp
  property_count: 9
  slug: benchling-benchling-app
- name: BlobCreate
  property_count: 5
  slug: benchling-blob-create
- name: BlobMultipartCreate
  property_count: 3
  slug: benchling-blob-multipart-create
- name: BlobPartCreate
  property_count: 3
  slug: benchling-blob-part-create
- name: BlobPart
  property_count: 2
  slug: benchling-blob-part
- name: Blob
  property_count: 5
  slug: benchling-blob
- name: BlobUrl
  property_count: 2
  slug: benchling-blob-url
- name: BoxCreate
  property_count: 6
  slug: benchling-box-create
- name: Box
  property_count: 19
  slug: benchling-box
- name: BoxUpdate
  property_count: 4
  slug: benchling-box-update
- name: BoxesArchivalChange
  property_count: 2
  slug: benchling-boxes-archival-change
- name: BoxesArchive
  property_count: 3
  slug: benchling-boxes-archive
- name: BoxesUnarchive
  property_count: 1
  slug: benchling-boxes-unarchive
- name: CodonUsageTablesPaginatedList
  property_count: 2
  slug: benchling-codon-usage-tables-paginated-list
- name: Container
  property_count: 21
  slug: benchling-container
- name: ContainerTransfer
  property_count: 11
  slug: benchling-container-transfer
- name: ContainerUpdate
  property_count: 10
  slug: benchling-container-update
- name: ContainersArchive
  property_count: 3
  slug: benchling-containers-archive
- name: ContainersCheckout
  property_count: 3
  slug: benchling-containers-checkout
- name: ConvertToASM
  property_count: 3
  slug: benchling-convert-to-asm
- name: ConvertToCSV
  property_count: 6
  slug: benchling-convert-to-csv
- name: CustomEntitiesArchivalChange
  property_count: 2
  slug: benchling-custom-entities-archival-change
- name: CustomEntitiesArchive
  property_count: 2
  slug: benchling-custom-entities-archive
- name: CustomEntitiesBulkCreateRequest
  property_count: 1
  slug: benchling-custom-entities-bulk-create-request
- name: CustomEntitiesBulkUpsertRequest
  property_count: 1
  slug: benchling-custom-entities-bulk-upsert-request
- name: CustomEntitiesUnarchive
  property_count: 1
  slug: benchling-custom-entities-unarchive
- name: CustomEntity
  property_count: 18
  slug: benchling-custom-entity
- name: CustomNotationsPaginatedList
  property_count: 2
  slug: benchling-custom-notations-paginated-list
- name: DataFrameCreate
  property_count: 2
  slug: benchling-data-frame-create
- name: DataFrame
  property_count: 6
  slug: benchling-data-frame
- name: DataFrameUpdate
  property_count: 1
  slug: benchling-data-frame-update
- name: Dataset
  property_count: 10
  slug: benchling-dataset
- name: DeprecatedAutomationOutputProcessorsPaginatedList
  property_count: 2
  slug: benchling-deprecated-automation-output-processors-paginated-list
- name: DnaAlignment
  property_count: 8
  slug: benchling-dna-alignment
- name: DnaAlignmentsPaginatedList
  property_count: 2
  slug: benchling-dna-alignments-paginated-list
- name: DnaConsensusAlignmentCreate
  property_count: 7
  slug: benchling-dna-consensus-alignment-create
- name: DnaOligoCreate
  property_count: 15
  slug: benchling-dna-oligo-create
- name: DnaOligo
  property_count: 24
  slug: benchling-dna-oligo
- name: DnaOligoUpdate
  property_count: 12
  slug: benchling-dna-oligo-update
- name: DnaOligosArchivalChange
  property_count: 2
  slug: benchling-dna-oligos-archival-change
- name: DnaOligosArchive
  property_count: 2
  slug: benchling-dna-oligos-archive
- name: DnaOligosUnarchive
  property_count: 1
  slug: benchling-dna-oligos-unarchive
- name: DnaSequence
  property_count: 27
  slug: benchling-dna-sequence
- name: DnaSequencesArchivalChange
  property_count: 2
  slug: benchling-dna-sequences-archival-change
- name: DnaSequencesFindMatchingRegion
  property_count: 3
  slug: benchling-dna-sequences-find-matching-region
- name: DnaTemplateAlignmentCreate
  property_count: 7
  slug: benchling-dna-template-alignment-create
- name: DropdownCreate
  property_count: 3
  slug: benchling-dropdown-create
- name: DropdownOptionsArchivalChange
  property_count: 1
  slug: benchling-dropdown-options-archival-change
- name: DropdownOptionsArchive
  property_count: 2
  slug: benchling-dropdown-options-archive
- name: DropdownOptionsUnarchive
  property_count: 1
  slug: benchling-dropdown-options-unarchive
- name: Dropdown
  property_count: 4
  slug: benchling-dropdown
- name: DropdownUpdate
  property_count: 1
  slug: benchling-dropdown-update
- name: EmptyObject
  property_count: 0
  slug: benchling-empty-object
- name: EntitiesBulkUpsertRequest
  property_count: 6
  slug: benchling-entities-bulk-upsert-request
- name: EntriesArchive
  property_count: 2
  slug: benchling-entries-archive
- name: EntryCreate
  property_count: 8
  slug: benchling-entry-create
- name: Entry
  property_count: 18
  slug: benchling-entry
- name: EntryTemplate
  property_count: 12
  slug: benchling-entry-template
- name: EntryTemplateUpdate
  property_count: 5
  slug: benchling-entry-template-update
- name: EntryUpdate
  property_count: 5
  slug: benchling-entry-update
- name: EnzymesPaginatedList
  property_count: 2
  slug: benchling-enzymes-paginated-list
- name: EventsPaginatedList
  property_count: 2
  slug: benchling-events-paginated-list
- name: ExportItemRequest
  property_count: 2
  slug: benchling-export-item-request
- name: FeatureCreate
  property_count: 6
  slug: benchling-feature-create
- name: FeatureLibrariesPaginatedList
  property_count: 2
  slug: benchling-feature-libraries-paginated-list
- name: FeatureLibraryCreate
  property_count: 3
  slug: benchling-feature-library-create
- name: FeatureLibrary
  property_count: 7
  slug: benchling-feature-library
- name: Feature
  property_count: 7
  slug: benchling-feature
- name: FeaturesPaginatedList
  property_count: 2
  slug: benchling-features-paginated-list
- name: FileCreate
  property_count: 4
  slug: benchling-file-create
- name: File
  property_count: 12
  slug: benchling-file
- name: FileUpdate
  property_count: 4
  slug: benchling-file-update
- name: FilesArchivalChange
  property_count: 1
  slug: benchling-files-archival-change
- name: FilesArchive
  property_count: 2
  slug: benchling-files-archive
- name: FilesUnarchive
  property_count: 1
  slug: benchling-files-unarchive
- name: FolderCreate
  property_count: 2
  slug: benchling-folder-create
- name: Folder
  property_count: 5
  slug: benchling-folder
- name: FoldersArchivalChange
  property_count: 8
  slug: benchling-folders-archival-change
- name: FoldersArchive
  property_count: 2
  slug: benchling-folders-archive
- name: FoldersPaginatedList
  property_count: 2
  slug: benchling-folders-paginated-list
- name: FoldersUnarchive
  property_count: 1
  slug: benchling-folders-unarchive
- name: InstrumentQuery
  property_count: 8
  slug: benchling-instrument-query
- name: LabAutomationTransform
  property_count: 9
  slug: benchling-lab-automation-transform
- name: LabelTemplatesList
  property_count: 1
  slug: benchling-label-templates-list
- name: LegacyWorkflowList
  property_count: 1
  slug: benchling-legacy-workflow-list
- name: LegacyWorkflowPatch
  property_count: 3
  slug: benchling-legacy-workflow-patch
- name: LegacyWorkflowSampleList
  property_count: 1
  slug: benchling-legacy-workflow-sample-list
- name: LegacyWorkflow
  property_count: 6
  slug: benchling-legacy-workflow
- name: LegacyWorkflowStageList
  property_count: 1
  slug: benchling-legacy-workflow-stage-list
- name: LegacyWorkflowStageRunList
  property_count: 1
  slug: benchling-legacy-workflow-stage-run-list
- name: LocationCreate
  property_count: 5
  slug: benchling-location-create
- name: Location
  property_count: 14
  slug: benchling-location
- name: LocationUpdate
  property_count: 3
  slug: benchling-location-update
- name: LocationsArchivalChange
  property_count: 4
  slug: benchling-locations-archival-change
- name: LocationsArchive
  property_count: 3
  slug: benchling-locations-archive
- name: LocationsUnarchive
  property_count: 1
  slug: benchling-locations-unarchive
- name: MatchBasesRequest
  property_count: 6
  slug: benchling-match-bases-request
- name: MembershipCreate
  property_count: 2
  slug: benchling-membership-create
- name: Membership
  property_count: 2
  slug: benchling-membership
- name: MembershipUpdate
  property_count: 1
  slug: benchling-membership-update
- name: MembershipsPaginatedList
  property_count: 2
  slug: benchling-memberships-paginated-list
- name: MixtureCreate
  property_count: 13
  slug: benchling-mixture-create
- name: Mixture
  property_count: 21
  slug: benchling-mixture
- name: MixtureUpdate
  property_count: 11
  slug: benchling-mixture-update
- name: MixturesArchivalChange
  property_count: 1
  slug: benchling-mixtures-archival-change
- name: MixturesArchive
  property_count: 2
  slug: benchling-mixtures-archive
- name: MixturesUnarchive
  property_count: 1
  slug: benchling-mixtures-unarchive
- name: Molecule
  property_count: 19
  slug: benchling-molecule
- name: MoleculesArchivalChange
  property_count: 2
  slug: benchling-molecules-archival-change
- name: MoleculesArchive
  property_count: 2
  slug: benchling-molecules-archive
- name: MoleculesBulkUpsertRequest
  property_count: 1
  slug: benchling-molecules-bulk-upsert-request
- name: MoleculesPaginatedList
  property_count: 2
  slug: benchling-molecules-paginated-list
- name: MoleculesUnarchive
  property_count: 1
  slug: benchling-molecules-unarchive
- name: MonomerCreate
  property_count: 7
  slug: benchling-monomer-create
- name: Monomer
  property_count: 17
  slug: benchling-monomer
- name: MonomersArchivalChange
  property_count: 2
  slug: benchling-monomers-archival-change
- name: MonomersArchive
  property_count: 2
  slug: benchling-monomers-archive
- name: MonomersPaginatedList
  property_count: 2
  slug: benchling-monomers-paginated-list
- name: MonomersUnarchive
  property_count: 1
  slug: benchling-monomers-unarchive
- name: NucleotideAlignment
  property_count: 8
  slug: benchling-nucleotide-alignment
- name: NucleotideAlignmentsPaginatedList
  property_count: 2
  slug: benchling-nucleotide-alignments-paginated-list
- name: NucleotideConsensusAlignmentCreate
  property_count: 7
  slug: benchling-nucleotide-consensus-alignment-create
- name: NucleotideTemplateAlignmentCreate
  property_count: 6
  slug: benchling-nucleotide-template-alignment-create
- name: OligosArchivalChange
  property_count: 2
  slug: benchling-oligos-archival-change
- name: OligosArchive
  property_count: 2
  slug: benchling-oligos-archive
- name: OligosBulkCreateRequest
  property_count: 1
  slug: benchling-oligos-bulk-create-request
- name: OligosBulkGet
  property_count: 1
  slug: benchling-oligos-bulk-get
- name: OligosUnarchive
  property_count: 1
  slug: benchling-oligos-unarchive
- name: OptimizeCodons
  property_count: 11
  slug: benchling-optimize-codons
- name: Organization
  property_count: 3
  slug: benchling-organization
- name: OrganizationsPaginatedList
  property_count: 2
  slug: benchling-organizations-paginated-list
- name: PrintLabels
  property_count: 3
  slug: benchling-print-labels
- name: RequestCreate
  property_count: 7
  slug: benchling-request-create
- name: RequestFulfillment
  property_count: 7
  slug: benchling-request-fulfillment
- name: RequestResponse
  property_count: 2
  slug: benchling-request-response
- name: Request
  property_count: 15
  slug: benchling-request
- name: RequestTasksBulkUpdateRequest
  property_count: 1
  slug: benchling-request-tasks-bulk-update-request
- name: SampleGroupsStatusUpdate
  property_count: 1
  slug: benchling-sample-groups-status-update
- name: SearchBasesRequest
  property_count: 7
  slug: benchling-search-bases-request
- name: TokenCreate
  property_count: 3
  slug: benchling-token-create
- name: TokenResponse
  property_count: 3
  slug: benchling-token-response
- name: WorkflowList
  property_count: 1
  slug: benchling-workflow-list
- name: WorkflowPatch
  property_count: 3
  slug: benchling-workflow-patch
- name: WorkflowSampleList
  property_count: 1
  slug: benchling-workflow-sample-list
- name: WorkflowStageList
  property_count: 1
  slug: benchling-workflow-stage-list
- name: WorkflowStageRunList
  property_count: 1
  slug: benchling-workflow-stage-run-list
jsonld:
- class_count: 120
  name: Benchling Context
  property_count: 120
  slug: benchling-context
layout: provider
mcp_servers:
- description: 'Benchling operates an official, first-party REMOTE MCP server. It is wildcard-tenanted: every Benchling tenant gets its own host under *.mcp.benchling.com, and an MCP client POSTs to https://{tenant}.'
  name: Benchling MCP Server
  slug: benchling
modified: '2026-10-06'
name: Benchling
nav: Providers
network: true
overview: 'Benchling publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 219 APIs, including AA Sequences API, Apps API, Assay Results API, and 216 more. Tagged areas include Life Sciences, Biotechnology, R&D, Molecular Biology, and Laboratory Information Management.


  The Benchling catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Benchling''s developer surface includes engineering blog, changelog, API reference, getting-started guide, support, pricing, signup flow, and 54 more developer resources.'
plans:
- name: Benchling Plans Pricing
  plan_count: 1
  slug: benchling-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 4
  name: Benchling Rate Limits
  slug: benchling-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Benchling — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: benchling-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Benchling API Rules
  rule_count: 11
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 2
  slug: benchling-rules
scopes:
- name: Benchling Scopes
  scope_count: 0
  slug: benchling-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: exemplar
  composite: 68.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 12.1
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 63.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.06
  coverage:
    artifact_dirs: 40
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 35.6
    contract_quality: 75.7
    developer_ergonomics: 64.5
    discoverability: 76.7
    operational_transparency: 76.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 68.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 65.3
      total: 219
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/benchling/benchling-2026-06-20T173135.png
security:
- kind: authentication
  name: Benchling Authentication
  slug: benchling-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Benchling Domain Security
  slug: benchling-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Benchling Trust Center
  slug: benchling-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001:2022, ISO/IEC 27017:2015, ISO/IEC 27018:2025
skill_count: 5
skills:
- name: benchling-create-notebook-entry
  slug: benchling-create-notebook-entry
  url: https://artifacts.apis.io/benchling/skills/benchling-create-notebook-entry.md
- name: benchling-inventory-transfer
  slug: benchling-inventory-transfer
  url: https://artifacts.apis.io/benchling/skills/benchling-inventory-transfer.md
- name: benchling-receive-verify-webhook
  slug: benchling-receive-verify-webhook
  url: https://artifacts.apis.io/benchling/skills/benchling-receive-verify-webhook.md
- name: benchling-register-dna-sequence
  slug: benchling-register-dna-sequence
  url: https://artifacts.apis.io/benchling/skills/benchling-register-dna-sequence.md
- name: benchling-upload-assay-results
  slug: benchling-upload-assay-results
  url: https://artifacts.apis.io/benchling/skills/benchling-upload-assay-results.md
slug: benchling
tags:
- Life Sciences
- Biotechnology
- R&D
- Molecular Biology
- Laboratory Information Management
- Electronic Lab Notebook
- Assay Management
- Inventory
- Sequence Management
- Experiment Workflows
- REST
- Webhook
website: https://www.benchling.com/
---
