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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 138
  human_in_the_loop: 1
  name: Onshape Agentic Access
  operation_count: 302
  slug: onshape-agentic-access
  summary_line: 302 operations · 138 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Manage user purchases, subscriptions, and consumables.
  name: Onshape Account API
  phrasing_intents:
  - id: getPlanPurchases
    intent: List app purchases for a plan
    question: Which app purchases were made for a particular plan?
  - id: getPurchases
    intent: List my app purchases
    question: What app purchases has my user account made?
  - id: consumePurchase
    intent: Mark an app purchase as consumed
    question: How do I record that I've used up an app purchase?
  - id: cancelPurchaseNew
    intent: Cancel a recurring subscription purchase
    question: How do I cancel a recurring subscription purchase?
  phrasing_ops: 4
  slug: onshape-account-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Create and manage enterprise aliases. (Enterprise admins only.)
  name: Onshape Alias API
  phrasing_intents:
  - id: getAliasesInCompany
    intent: List enterprise aliases
    question: Which user and team aliases exist in my enterprise?
  - id: createAlias
    intent: Create an enterprise alias
    question: How do I create a new alias for a group of users or teams?
  - id: getAlias
    intent: Get an enterprise alias
    question: What users and teams are in a given alias?
  - id: updateAlias
    intent: Add, remove or rename an enterprise alias
    question: How do I add a user to an existing alias?
  - id: deleteAlias
    intent: Delete an enterprise alias
    question: How do I delete an alias I no longer need?
  - id: getAliasMembers
    intent: List members of an alias
    question: Who is assigned to a particular alias?
  phrasing_ops: 6
  slug: onshape-alias-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Manage the application-specific metadata that associates application data with Onshape data.
  name: Onshape AppAssociativeData API
  phrasing_intents:
  - id: copyAssociativeData
    intent: Copy associative data from one view to another
    question: How do I copy associative data from one view of an app element to another?
  - id: getAssociativeData
    intent: Get associative data on an app element
    question: What associative data is stored on an app element?
  - id: postAssociativeData
    intent: Set associative data on an app element
    question: How do I set associative data on an app element for a custom app?
  - id: deleteAssociativeData
    intent: Delete associative data from an app element
    question: How do I remove associative data from an app element?
  phrasing_ops: 4
  slug: onshape-appassociativedata-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Access and modify application elements.
  name: Onshape AppElement API
  phrasing_intents:
  - id: createElement
    intent: Create an application element
    question: How do I add a new app element to a document?
  - id: bulkCreateElement
    intent: Create many app elements at once
    question: Can I create several app elements in one call?
  - id: downloadBlobSubelementWorkspace
    intent: Download a blob subelement
    question: How do I download a file stored as a blob subelement?
  - id: uploadBlobSubelement
    intent: Upload a file as a blob subelement
    question: How do I attach a file to an app element?
  - id: deleteBlobSubelement
    intent: Delete a blob subelement
    question: How do I remove a file stored as a blob subelement?
  - id: getElementTransactions
    intent: List transactions on an app element
    question: Which transactions have been performed on an app element?
  - id: startTransaction
    intent: Start a transaction on an app element
    question: How do I begin editing an app element in a transaction?
  - id: abortTransaction
    intent: Abort a transaction on an app element
    question: How do I cancel edits made in a transaction?
  phrasing_ops: 27
  slug: onshape-appelement-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Create and manage assemblies.
  name: Onshape Assembly API
  phrasing_intents:
  - id: getNamedViews
    intent: Get the view data for named views
    question: What named views are defined on an assembly element?
  - id: createAssembly
    intent: Create a new assembly tab
    question: How do I add a new assembly tab to a document?
  - id: getOrCreateBillOfMaterialsElement
    intent: Get or create a Bill of Materials
    question: How do I get the Bill of Materials for an assembly?
  - id: updateFeature
    intent: Update an assembly feature
    question: How do I change the parameters of an existing assembly feature?
  - id: deleteFeature
    intent: Delete an assembly feature
    question: How do I remove a feature from an assembly?
  - id: deleteInstance
    intent: Delete an assembly instance
    question: How do I remove an instance from an assembly?
  - id: createInstance
    intent: Insert a part, sketch or assembly into an assembly
    question: How do I insert a part studio into an assembly?
  - id: updateMateValues
    intent: Set mate values in an assembly
    question: How do I move mates to new positions in an assembly?
  phrasing_ops: 27
  slug: onshape-assembly-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Get billing plan data for applications.
  name: Onshape Billing API
  phrasing_intents:
  - id: getClientPlans
    intent: List billing plans for an application
    question: Which billing plans are available to my OAuth application?
  phrasing_ops: 1
  slug: onshape-billing-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Create, modify, and translate blob elements.
  name: Onshape BlobElement API
  phrasing_intents:
  - id: uploadFileCreateElement
    intent: Upload a file into a document as a blob element
    question: How do I bring a CAD model file into an Onshape document as a blob element?
  - id: downloadFileWorkspace
    intent: Download a blob element file
    question: Can I download a blob element as a file?
  - id: uploadFileUpdateElement
    intent: Replace a blob element's file
    question: How do I replace the file in an existing blob element?
  - id: updateUnits
    intent: Change a blob element's measurement units
    question: How do I change the units on a blob element?
  - id: createBlobTranslation
    intent: Export a blob element to another format
    question: How do I export a blob element to STEP or STL?
  phrasing_ops: 5
  slug: onshape-blobelement-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Create, read, update, and delete comments.
  name: Onshape Comment API
  phrasing_intents:
  - id: getComments
    intent: List comments on a document
    question: What comments have been left on a document?
  - id: createComment
    intent: Comment on a feature or view in a document
    question: How do I leave a comment on a feature in a document?
  - id: getComment
    intent: Get a comment
    question: What does a specific comment say?
  - id: updateComment
    intent: Edit a comment's message
    question: How do I edit the text of an existing comment?
  - id: deleteComment
    intent: Delete a comment
    question: How do I delete a comment from a document?
  - id: addAttachment
    intent: Attach a file to a comment
    question: How do I attach a screenshot to a comment?
  - id: deleteAttachments
    intent: Remove all attachments from a comment
    question: How do I clear every attachment off a comment?
  - id: getAttachment
    intent: Download a comment attachment
    question: How do I download the image attached to a comment?
  phrasing_ops: 10
  slug: onshape-comment-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Access company information.
  name: Onshape Company API
  phrasing_intents:
  - id: findCompany
    intent: List companies a user belongs to
    question: Which companies does a given user belong to?
  - id: getCompany
    intent: Get a company's details
    question: What are the details of a company?
  - id: getDocumentsByName
    intent: Find a document by its exact name
    question: How do I find a document when I know its exact name?
  - id: addGlobalPermissionsForIdentity
    intent: Grant global permissions to a user or team
    question: How do I give a user or team global permissions in a company?
  - id: clearGlobalPermissions
    intent: Revoke global permissions from a user or team
    question: How do I remove global permissions from a user or team?
  - id: getCompanyUsers
    intent: List members of a company
    question: Who are the members of a company?
  - id: addUserToCompany
    intent: Add a user to a company
    question: How do I add a new user to a company?
  - id: updateCompanyUser
    intent: Update a user's company membership
    question: How do I change a user's role or permissions within a company?
  phrasing_ops: 9
  slug: onshape-company-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Create and manage documents.
  name: Onshape Document API
  phrasing_intents:
  - id: getDocuments
    intent: Search my documents
    question: How do I find documents I own or share?
  - id: createDocument
    intent: Create a new document
    question: How do I create a blank document?
  - id: downloadExternalData
    intent: Download an external data file
    question: How do I download an external data file from a document?
  - id: getDocumentVersions
    intent: List a document's versions
    question: What versions exist for a document?
  - id: createVersion
    intent: Create a version of a document
    question: How do I create a new version of a document?
  - id: getVersion
    intent: Get a document version
    question: How do I read one version of a document?
  - id: updateExternalReferencesToLatestDocuments
    intent: Update external references to latest
    question: How do I refresh external references to the latest documents?
  - id: moveElementsToDocument
    intent: Move tabs between documents
    question: How do I move tabs from one document workspace into another document?
  phrasing_ops: 37
  slug: onshape-document-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Access, create, and translate drawings.
  name: Onshape Drawing API
  phrasing_intents:
  - id: createDrawingAppElement
    intent: Create a drawing from a part or assembly
    question: How do I create a drawing of a part or assembly in a document?
  - id: modifyDrawing
    intent: Modify an existing drawing
    question: How do I change the views or annotations on a drawing I already have?
  - id: getDrawingTranslatorFormats
    intent: List formats a drawing can be exported to
    question: Which file formats can I export a drawing to?
  - id: getDrawingViews_1
    intent: List the views on a drawing element
    question: What views exist on a sheet or drawing element in a document?
  - id: getDrawingViewJsonGeometry_1
    intent: Get the geometry of one drawing view
    question: How do I get the shapes rendered for a labeled view on a drawing sheet?
  - id: createDrawingTranslation
    intent: Export a drawing to another format
    question: How do I export a drawing sheet to PDF, DXF or STEP for manufacturing?
  - id: getModificationStatus
    intent: Check a drawing modification's status
    question: Has my drawing modification finished?
  phrasing_ops: 7
  slug: onshape-drawing-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Access and manage Elements. Every Element in an Onshape document is represented by a tab.
  name: Onshape Element API
  phrasing_intents:
  - id: copyElementFromSourceDocument
    intent: Copy an element from another document
    question: How do I copy a sketch from one document into a workspace of another?
  - id: encodeConfigurationMap
    intent: Encode a configuration option for an element
    question: How do I turn a configuration of a Part Studio into a string I can pass to other API calls?
  - id: deleteElement
    intent: Delete an element from a document
    question: How do I delete a sketch or feature from a document?
  - id: updateReferences
    intent: Update or replace references in an element
    question: How do I fix broken references in an assembly element?
  - id: getConfiguration
    intent: Get the configuration of an element
    question: What configuration parameters does a Part Studio have?
  - id: updateConfiguration
    intent: Update an element's configuration
    question: How do I change the configuration of a Part Studio?
  - id: decodeConfiguration
    intent: Decode a configuration string
    question: How do I turn a configuration string back into its original parameter values?
  - id: getElementTranslatorFormatsByVersionOrWorkspace
    intent: List formats an element can be translated to or from
    question: Which file formats can I translate an element to or from?
  phrasing_ops: 8
  slug: onshape-element-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Access valid export rules.
  name: Onshape ExportRule API
  phrasing_intents:
  - id: getValidRuleOptions
    intent: List export rule options for a user or company
    question: What export rule options are available to a user?
  phrasing_ops: 1
  slug: onshape-exportrule-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Access and manage Feature Studio Elements.
  name: Onshape FeatureStudio API
  phrasing_intents:
  - id: createFeatureStudio
    intent: Create a Feature Studio tab in a document
    question: How do I add a new feature studio tab to a part studio?
  - id: getFeatureStudioContents
    intent: Get the text of a Feature Studio element
    question: What does the text of a Feature Studio element contain?
  - id: updateFeatureStudioContents
    intent: Update a Feature Studio element's text
    question: How do I change the text of a Feature Studio element?
  - id: getFeatureStudioSpecs
    intent: Get feature specs of a Feature Studio element
    question: What feature specs does a Feature Studio element expose?
  phrasing_ops: 4
  slug: onshape-featurestudio-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Access and modify folder sharing permissions.
  name: Onshape Folder API
  phrasing_intents:
  - id: getFolderAcl
    intent: Get a folder's share permissions
    question: Who has access to a folder and what can they do?
  - id: share
    intent: Share a folder with a user or team
    question: How do I share a folder with a colleague?
  - id: unShare
    intent: Remove someone's access to a folder
    question: How do I revoke a colleague's access to a folder?
  phrasing_ops: 3
  slug: onshape-folder-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Access the list of things that can be inserted into a document.
  name: Onshape Insertable API
  phrasing_intents:
  - id: getLatestInDocument
    intent: List insertable items from a document
    question: What can I insert into another document from a feature library?
  phrasing_ops: 1
  slug: onshape-insertable-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Manage non-geometric [items](https://cad.onshape.com/help/Content/Plans/items.htm). (Professional, Educator, and Enterprise accounts only.)
  name: Onshape Item API
  phrasing_intents:
  - id: getItems
    intent: List items in a company or classroom
    question: Which documents and items belong to my company or classroom?
  - id: createItem
    intent: Create an item
    question: How do I create a new item in a company?
  - id: getItem
    intent: Get an item
    question: What are the details of a specific item?
  - id: updateItem
    intent: Update an item
    question: How do I rename an existing item?
  - id: deleteItem
    intent: Delete an item
    question: How do I permanently remove an item from my account?
  phrasing_ops: 5
  slug: onshape-item-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Work with the Onshape Material Library.
  name: Onshape Material API
  phrasing_intents:
  - id: updateLibrary
    intent: Replace a material library with a CSV upload
    question: How do I replace an existing material library with a new CSV file?
  - id: getLibrary
    intent: Get the materials in a library
    question: What materials are in a library at a given workspace or version?
  phrasing_ops: 2
  slug: onshape-material-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Access and modify metadata.
  name: Onshape Metadata API
  phrasing_intents:
  - id: getWMVEsMetadata
    intent: Get metadata for every element in a document
    question: Can I pull metadata for all elements in a document at once?
  - id: getWMVEMetadata
    intent: Get metadata for one element in a document
    question: What metadata is stored on a single part or feature in a document?
  - id: updateWVEMetadata
    intent: Update metadata for an element
    question: How do I change the metadata on a part or feature?
  - id: getFullAssemblyMetadata
    intent: Get an assembly's metadata with supporting data
    question: Can I get an assembly's metadata along with its supporting metadata?
  - id: getWMVEPsMetadata
    intent: Get metadata for all parts in a part studio or assembly
    question: How do I get metadata for every part in a part studio?
  - id: getWMVEPMetadata
    intent: Get metadata for one part in a document
    question: What metadata is stored on a single part in a document?
  - id: updateWVEPMetadata
    intent: Update metadata for a part
    question: How do I change the metadata on a single part?
  - id: getWVMetadata
    intent: Get metadata for a workspace or version
    question: What metadata is stored on a workspace or version?
  phrasing_ops: 11
  slug: onshape-metadata-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Access properties associated with metadata categories.
  name: Onshape MetadataCategory API
  phrasing_intents:
  - id: getCategoryProperties
    intent: Get properties for metadata categories
    question: What properties are available on a Part or Assembly metadata category?
  phrasing_ops: 1
  slug: onshape-metadatacategory-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Manage the set of valid part numbers.
  name: Onshape NumberingScheme API
  phrasing_intents:
  - id: nextNumbers
    intent: Get the next available part number for a release item
    question: What is the next available part number for a release item?
  phrasing_ops: 1
  slug: onshape-numberingscheme-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Export Parts and access Part details.
  name: Onshape Part API
  phrasing_intents:
  - id: getPartsWMV
    intent: List parts in a workspace, version or microversion
    question: Which parts are in a particular version of my document?
  - id: getPartsWMVE
    intent: List every part in an Onshape element
    question: What parts does a given Part Studio element contain?
  - id: getBodyDetails
    intent: Get the body details of a part
    question: What are the body coordinates of a part in a document?
  - id: getBoundingBoxes
    intent: Get bounding boxes of a part
    question: What is the bounding box of a part in a document?
  - id: exportPartGltf
    intent: Export a part to glTF
    question: Can I export a part as a glTF file for 3D viewing?
  - id: getMassProperties
    intent: Get mass properties of a part
    question: What is the mass and center of mass of a part?
  - id: exportPS
    intent: Export a part to Parasolid
    question: Can I export a part as a Parasolid file?
  - id: getPartShadedViews
    intent: Get shaded views of a part
    question: Can I get a shaded view of a part at a given view matrix?
  phrasing_ops: 12
  slug: onshape-part-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Create valid part numbers.
  name: Onshape PartNumber API
  phrasing_intents:
  - id: updateNextNumbers
    intent: Update next part numbers for a document
    question: How do I set the next part numbers for a document?
  phrasing_ops: 1
  slug: onshape-partnumber-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Access and modify Part Studios.
  name: Onshape PartStudio API
  phrasing_intents:
  - id: getPartStudioNamedViews
    intent: List named views in a Part Studio
    question: What named views exist in my Part Studio?
  - id: createPartStudio
    intent: Create a Part Studio in a document
    question: How do I create a new Part Studio in a document?
  - id: updatePartStudioFeature
    intent: Replace a Part Studio feature
    question: How do I replace an existing feature in a Part Studio?
  - id: deletePartStudioFeature
    intent: Delete a Part Studio feature
    question: How do I delete a feature from a Part Studio?
  - id: updateRollback
    intent: Move the rollback bar in a Part Studio
    question: Can I jump the Part Studio rollback bar to the very end of the feature list?
  - id: updateFeatures
    intent: Update several Part Studio features at once
    question: Can I update multiple features in a Part Studio in one call?
  - id: getPartStudioBodyDetails
    intent: Get body details for a Part Studio
    question: What bodies exist in a Part Studio and what are their details?
  - id: getPartStudioBoundingBoxes
    intent: Get approximate bounding boxes for a Part Studio
    question: What approximate bounding boxes does a Part Studio have for graphics?
  phrasing_ops: 27
  slug: onshape-partstudio-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Create, access, and delete templates for properties tables.
  name: Onshape PropertiesTableTemplate API
  phrasing_intents:
  - id: createTableTemplate
    intent: Create a properties table template
    question: How do I create a reusable BOM or revision table template?
  - id: getByCompanyId
    intent: List a company's table templates
    question: What BOM templates are available to my company?
  - id: getByDocumentId
    intent: List table templates available on a document
    question: Which table templates can I use on a specific document?
  - id: getTableTemplate
    intent: Get a table template
    question: How do I view the columns of one table template?
  - id: deleteTableTemplate
    intent: Delete a table template
    question: How do I delete a table template I no longer use?
  phrasing_ops: 5
  slug: onshape-propertiestabletemplate-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Access publication information.
  name: Onshape Publication API
  phrasing_intents:
  - id: createPublication
    intent: Create a product publication
    question: How do I publish a product drawing to a publication?
  - id: updatePublicationAttributes
    intent: Rename or edit a publication
    question: Can I change the name or description of an existing publication?
  - id: deletePublication
    intent: Delete a publication
    question: How do I delete a publication I no longer need?
  - id: addItemToPublication
    intent: Add a document to a publication
    question: How do I add a part or assembly to an existing publication?
  - id: deletePublicationItem
    intent: Remove an item from a publication
    question: How do I take a document out of a publication?
  - id: getPublicationItems
    intent: List the items in a publication
    question: What documents are in a given publication?
  - id: addItemsToPublication
    intent: Add several documents to a publication
    question: Can I bulk-add documents to a publication?
  phrasing_ops: 7
  slug: onshape-publication-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: 'Endpoints for creating , updating, and managing releases. See [API Guide: Release Management](https://onshape-public.github.io/docs/api-adv/relmgmt/).'
  name: Onshape ReleasePackage API
  phrasing_intents:
  - id: createObsoletionPackage
    intent: Make a revision obsolete
    question: How do I make an older revision obsolete in a release workflow?
  - id: createReleasePackage
    intent: Create a release candidate
    question: How do I create a release candidate for a workflow?
  - id: getReleasePackage
    intent: Get a release candidate's details
    question: What items are in a release candidate?
  - id: updateReleasePackage
    intent: Submit or change a release candidate
    question: How do I submit a release candidate for review?
  phrasing_ops: 4
  slug: onshape-releasepackage-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: 'Get revision information. See [API Guide: Release Management](https://onshape-public.github.io/docs/api-adv/relmgmt/)'
  name: Onshape Revision API
  phrasing_intents:
  - id: getRevisionByPartNumber
    intent: Get one revision of a part number
    question: How do I look up a specific revision of a part by its part number?
  - id: enumerateRevisions
    intent: List all revisions in a company
    question: How do I list every revision across all documents in a company?
  - id: getRevisionHistoryInCompanyByElementId
    intent: List revisions of an element
    question: How do I see every revision made to one tab of a document?
  - id: getRevisionHistoryInCompanyByPartId
    intent: Get a part's revision history in a company
    question: Which revisions exist for a part ID in my company?
  - id: getRevisionHistoryInCompanyByPartNumber
    intent: List revisions of a part number
    question: How do I list every revision of a part number across all documents?
  - id: deleteRevisionHistory
    intent: Delete all revisions of a part number
    question: How do I remove every revision of a part number?
  - id: getAllInDocument
    intent: List all revisions in a document
    question: How do I list every revision in a document?
  - id: getAllInDocumentVersion
    intent: List a document version's revisions
    question: What revisions were made in a specific version of a document?
  phrasing_ops: 9
  slug: onshape-revision-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Access sketch information.
  name: Onshape Sketch API
  phrasing_intents:
  - id: getSketchInfo
    intent: List sketches in a part studio
    question: Which sketches exist in a part studio?
  - id: getSketchBoundingBoxes
    intent: Get bounding boxes of a sketch
    question: What is the bounding box of a sketch in a part studio?
  - id: getTessellatedEntities
    intent: Get tessellated points of a sketch
    question: How do I get the tessellated points of a sketch?
  phrasing_ops: 3
  slug: onshape-sketch-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Work with Onshape standard content.
  name: Onshape StandardContent API
  phrasing_intents:
  - id: setCustomParameters
    intent: Set part number and description for standard content
    question: How do I set the part number and description on a standard content component?
  - id: getParameterValuesForId
    intent: List possible values of standard content parameters
    question: What values can I choose for the standard content parameters?
  - id: getStandardContentList
    intent: List standard content components
    question: Which standard content components are available?
  phrasing_ops: 3
  slug: onshape-standardcontent-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Create, access, and modify Tasks and Action Items.
  name: Onshape Task API
  phrasing_intents:
  - id: getActionItems
    intent: List tasks assigned to a user
    question: Which tasks are assigned to a particular user?
  - id: createTask
    intent: Create a new task
    question: How do I create a new task in a draft state?
  - id: getTask
    intent: Get a task by id
    question: What are the details of one task?
  - id: updateTask
    intent: Update a task's name, description or workflow
    question: How do I rename a task or change its description?
  - id: transitionTask
    intent: Move a task through its workflow
    question: How do I advance a task to the next workflow state?
  phrasing_ops: 5
  slug: onshape-task-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Access team information.
  name: Onshape Team API
  phrasing_intents:
  - id: find
    intent: List teams I belong to
    question: Which teams does my user account belong to?
  - id: getTeam
    intent: Get a team's information
    question: What are the details of a particular team?
  - id: getMembers
    intent: List a team's members
    question: Who are the members of a team?
  phrasing_ops: 3
  slug: onshape-team-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Access, modify, and delete thumbnails.
  name: Onshape Thumbnail API
  phrasing_intents:
  - id: getThumbnailForDocument
    intent: Get a document's thumbnail info
    question: How do I get the thumbnail info for a document in the default workspace?
  - id: getThumbnailForDocumentAndVersion
    intent: Get a document version's thumbnail info
    question: Can I get the thumbnail info for a specific version of a document?
  - id: getDocumentThumbnail
    intent: Get a workspace's thumbnail info
    question: How do I get the thumbnail info for a specific workspace?
  - id: getElementThumbnailWithApiConfiguration
    intent: Get an element's thumbnail image
    question: How do I get the rendered thumbnail image of an element at a given size?
  - id: getDocumentThumbnailWithSize
    intent: Get a document's thumbnail image at a size
    question: How do I get a document's thumbnail image at a specific size?
  - id: getElementThumbnail
    intent: Get an element's thumbnail info
    question: How do I get the thumbnail info structure for an element?
  - id: setApplicationElementThumbnail
    intent: Set an application element's thumbnail
    question: How do I set a thumbnail for an application element?
  - id: deleteApplicationThumbnails
    intent: Delete an application element's thumbnail
    question: How do I delete the thumbnail of an application element?
  phrasing_ops: 11
  slug: onshape-thumbnail-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Import and export Onshape surfaces, parts, Part Studios, Assemblies, and subassemblies to/from other file formats (STL, PARASOLID, etc).
  name: Onshape Translation API
  phrasing_intents:
  - id: getDocumentTranslations
    intent: List translations of a document
    question: Which CAD file translations have been run on a given document?
  - id: createTranslation
    intent: Import and translate a CAD file into a document
    question: How do I import a STEP file and translate it into parts in Onshape?
  - id: getAllTranslatorFormats
    intent: List supported CAD import and export formats
    question: Which CAD formats can I import into Onshape?
  - id: getTranslation
    intent: Check a translation's status
    question: Has my CAD translation finished yet?
  - id: deleteTranslation
    intent: Cancel a translation request
    question: How do I cancel a CAD translation that's still running?
  phrasing_ops: 5
  slug: onshape-translation-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  conformant_ops: 0
  description: Access user information.
  name: Onshape User API
  phrasing_intents:
  - id: session
    intent: Sign in to Onshape and create a session
    question: How do I log in to Onshape with my email and password?
  - id: sessionInfo
    intent: Get my current session information
    question: Is my user session still active?
  - id: getUserSettingsCurrentLoggedInUser
    intent: Get my own user settings
    question: What mouse and zoom settings are applied to my account?
  - id: getUserSettings
    intent: Get another user's settings (admin only)
    question: As an admin, how do I view a colleague's user settings?
  phrasing_ops: 4
  slug: onshape-user-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Create, modify, and access variables.
  name: Onshape Variables API
  phrasing_intents:
  - id: setVariables
    intent: Assign values to a Variable Studio
    question: How do I set values for the variables in a Variable Studio?
  - id: setVariableStudioReferences
    intent: Set Variable Studio references on an element
    question: How do I attach Variable Studio references to a part studio or assembly?
  - id: setVariableStudioScope
    intent: Set the Variable Studio scope
    question: How do I make Variable Studio automatically insert into part studios?
  - id: createVariableStudio
    intent: Create a Variable Studio in a document
    question: How do I create a new Variable Studio in a document?
  - id: getVariables
    intent: Get variable values in an element
    question: What values are currently set on the variables in an element?
  - id: getVariableStudioReferences
    intent: Get Variable Studio references on an element
    question: Which Variable Studios does an element reference?
  - id: getVariableStudioScope
    intent: Get Variable Studio insertion scope
    question: Is Variable Studio auto-insertion turned on in this workspace?
  phrasing_ops: 7
  slug: onshape-variables-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Get all versions of the Onshape REST APIs.
  name: Onshape Version API
  phrasing_intents:
  - id: getAllVersions
    intent: List all API versions
    question: Which versions of the Onshape REST API are available?
  phrasing_ops: 1
  slug: onshape-version-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Create and manage [webhooks](https://onshape-public.github.io/docs/app-dev/webhook/).
  name: Onshape Webhook API
  phrasing_intents:
  - id: getWebhooks
    intent: List webhooks registered by a user or company
    question: Which webhooks has a particular user registered?
  - id: createWebhook
    intent: Register a webhook
    question: How do I get notified when a document is updated?
  - id: getWebhook
    intent: Get a webhook's details
    question: What URL and events does a particular webhook use?
  - id: updateWebhook
    intent: Update a webhook
    question: How do I change the URL a webhook posts to?
  - id: unregisterWebhook
    intent: Unregister a webhook
    question: How do I stop a webhook from sending notifications?
  - id: pingWebhook
    intent: Send a test ping to a webhook
    question: How do I test that my webhook URL is reachable?
  phrasing_ops: 6
  slug: onshape-webhook-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Access and modify workflows.
  name: Onshape Workflow API
  phrasing_intents:
  - id: getActiveWorkflow
    intent: List my active workflows
    question: Which workflows are active for my company right now?
  - id: getAllowedApprovers
    intent: List identities allowed to approve workflows
    question: Who is allowed to approve a workflow in my company?
  - id: enumerateObjectWorkflows
    intent: List a company's workflowable objects
    question: What tasks and releases exist in my company?
  - id: getWorkflowById
    intent: Get a workflowable object's state
    question: What state is a particular release or task in?
  - id: getAuditLog
    intent: Get an object's workflow audit log
    question: Who changed a release or task and when?
  phrasing_ops: 5
  slug: onshape-workflow-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Manage application preferences.
  name: Onshape API Application API
  phrasing_intents:
  - id: getCompanyAppSettings
    intent: Get an application's company settings
    question: What settings has my company saved for an application?
  - id: updateAppCompanySettings
    intent: Update an application's company settings
    question: How do I change the settings an application saves for my company?
  - id: deleteCompanyAppSettings
    intent: Delete an application's company settings
    question: How do I clear all the settings an application saved for my company?
  - id: getUserAppSettings
    intent: Get an app's user-level settings
    question: What settings has a user saved for my app?
  - id: updateAppSettings
    intent: Update an application's user settings
    question: How do I change the settings an application saves for a user?
  - id: deleteAppSettings
    intent: Delete an application's user settings
    question: How do I clear all the settings an application saved for a user?
  - id: getApplicableExtensionsForClient
    intent: List extensions a user granted for a client
    question: Which extensions has a user accepted for a client?
  phrasing_ops: 7
  slug: onshape-api-application-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  conformant_ops: 0
  description: Get the OpenAPI specification for the Onshape API.
  name: Onshape Open API
  phrasing_intents:
  - id: getOpenApi
    intent: Get the Onshape OpenAPI specification
    question: Where is the OpenAPI spec for the Onshape REST API?
  - id: getTags
    intent: List tags in the OpenAPI spec
    question: Which tags group the Onshape API operations?
  phrasing_ops: 2
  slug: onshape-open-api-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Access information on how entities are structured within designs and documents.
  name: Onshape Product structure API
  phrasing_intents:
  - id: getWhereUsed
    intent: Find where a part or assembly is used
    question: Where is a given part referenced across my documents?
  phrasing_ops: 1
  slug: onshape-product-structure-api
artifact_total: 99
asyncapis:
- description: ''
  name: Onshape Events Webhooks
  slug: onshape-events-webhooks
collections:
- collection_type: open
  name: Onshape REST Account API
  slug: open-onshape-account-api
- collection_type: open
  name: Onshape REST Account Alias API
  slug: open-onshape-alias-api
- collection_type: open
  name: Onshape REST Account APIApplication API
  slug: open-onshape-apiapplication-api
- collection_type: open
  name: Onshape REST Account AppAssociativeData API
  slug: open-onshape-appassociativedata-api
- collection_type: open
  name: Onshape REST Account AppElement API
  slug: open-onshape-appelement-api
- collection_type: open
  name: Onshape REST Account Assembly API
  slug: open-onshape-assembly-api
- collection_type: open
  name: Onshape REST Account Billing API
  slug: open-onshape-billing-api
- collection_type: open
  name: Onshape REST Account BlobElement API
  slug: open-onshape-blobelement-api
- collection_type: open
  name: Onshape REST Account Comment API
  slug: open-onshape-comment-api
- collection_type: open
  name: Onshape REST Account Company API
  slug: open-onshape-company-api
- collection_type: open
  name: Onshape REST Account Document API
  slug: open-onshape-document-api
- collection_type: open
  name: Onshape REST Account Drawing API
  slug: open-onshape-drawing-api
- collection_type: open
  name: Onshape REST Account Element API
  slug: open-onshape-element-api
- collection_type: open
  name: Onshape REST Account ExportRule API
  slug: open-onshape-exportrule-api
- collection_type: open
  name: Onshape REST Account FeatureStudio API
  slug: open-onshape-featurestudio-api
- collection_type: open
  name: Onshape REST Account Folder API
  slug: open-onshape-folder-api
- collection_type: open
  name: Onshape REST Account Insertable API
  slug: open-onshape-insertable-api
- collection_type: open
  name: Onshape REST Account Item API
  slug: open-onshape-item-api
- collection_type: open
  name: Onshape REST Account Material API
  slug: open-onshape-material-api
- collection_type: open
  name: Onshape REST Account Metadata API
  slug: open-onshape-metadata-api
- collection_type: open
  name: Onshape REST Account MetadataCategory API
  slug: open-onshape-metadatacategory-api
- collection_type: open
  name: Onshape REST Account NumberingScheme API
  slug: open-onshape-numberingscheme-api
- collection_type: open
  name: Onshape REST Account OpenApi API
  slug: open-onshape-openapi-api
- collection_type: open
  name: Onshape REST Account Part API
  slug: open-onshape-part-api
- collection_type: open
  name: Onshape REST Account PartNumber API
  slug: open-onshape-partnumber-api
- collection_type: open
  name: Onshape REST Account PartStudio API
  slug: open-onshape-partstudio-api
- collection_type: open
  name: Onshape REST Account ProductStructure API
  slug: open-onshape-productstructure-api
- collection_type: open
  name: Onshape REST Account PropertiesTableTemplate API
  slug: open-onshape-propertiestabletemplate-api
- collection_type: open
  name: Onshape REST Account Publication API
  slug: open-onshape-publication-api
- collection_type: open
  name: Onshape REST Account ReleasePackage API
  slug: open-onshape-releasepackage-api
- collection_type: open
  name: Onshape REST Account Revision API
  slug: open-onshape-revision-api
- collection_type: open
  name: Onshape REST Account Sketch API
  slug: open-onshape-sketch-api
- collection_type: open
  name: Onshape REST Account StandardContent API
  slug: open-onshape-standardcontent-api
- collection_type: open
  name: Onshape REST Account Task API
  slug: open-onshape-task-api
- collection_type: open
  name: Onshape REST Account Team API
  slug: open-onshape-team-api
- collection_type: open
  name: Onshape REST Account Thumbnail API
  slug: open-onshape-thumbnail-api
- collection_type: open
  name: Onshape REST Account Translation API
  slug: open-onshape-translation-api
- collection_type: open
  name: Onshape REST Account User API
  slug: open-onshape-user-api
- collection_type: open
  name: Onshape REST Account Variables API
  slug: open-onshape-variables-api
- collection_type: open
  name: Onshape REST Account Version API
  slug: open-onshape-version-api
- collection_type: open
  name: Onshape REST Account Webhook API
  slug: open-onshape-webhook-api
- collection_type: open
  name: Onshape REST Account Workflow API
  slug: open-onshape-workflow-api
common:
- group: commercial
  href: https://artifacts.apis.io/onshape/plans/onshape-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/onshape-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.onshape.com/
- group: other
  href: https://artifacts.apis.io/onshape/capabilities/onshape-capability-edges.yml
  title: Onshape Business Capability Map
  type: CapabilityMap
  url: capabilities/onshape-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/onshape/security/onshape-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onshape-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/onshape/agentic-access/onshape-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/onshape-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/onshape/scopes/onshape-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/onshape-scopes.yml
- group: auth
  href: https://artifacts.apis.io/onshape/authentication/onshape-authentication.yml
  title: ''
  type: Authentication
  url: authentication/onshape-authentication.yml
- group: build
  href: https://artifacts.apis.io/onshape/packages/onshape-packages.yml
  title: ''
  type: Packages
  url: packages/onshape-packages.yml
- group: build
  href: https://artifacts.apis.io/onshape/packages/onshape-packages.yml
  title: ''
  type: SDKs
  url: packages/onshape-packages.yml
- group: agent
  href: https://artifacts.apis.io/onshape/mcp/onshape-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/onshape-mcp.yml
- group: agent
  href: https://artifacts.apis.io/onshape/llms/onshape-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onshape-llms.txt
- group: other
  href: https://artifacts.apis.io/onshape/overlays/onshape-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/onshape-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/onshape/conformance/onshape-conformance.yml
  title: ''
  type: Conformance
  url: conformance/onshape-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.onshape.com/en/security
- group: design
  href: https://artifacts.apis.io/onshape/errors/onshape-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/onshape-problem-types.yml
- group: design
  href: https://artifacts.apis.io/onshape/lifecycle/onshape-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/onshape-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.onshape.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://onshape-public.github.io/docs/api-versions/
- group: design
  href: https://artifacts.apis.io/onshape/conventions/onshape-conventions.yml
  title: ''
  type: Conventions
  url: conventions/onshape-conventions.yml
- group: design
  href: https://artifacts.apis.io/onshape/data-model/onshape-data-model.yml
  title: ''
  type: DataModel
  url: data-model/onshape-data-model.yml
- group: design
  href: https://artifacts.apis.io/onshape/asyncapi/onshape-events-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/onshape-events-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/onshape/rate-limits/onshape-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/onshape-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/onshape/changelog/onshape-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/onshape-changelog.yml
- group: agent
  href: https://artifacts.apis.io/onshape/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/onshape/security/onshape-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/onshape-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.onshape.com/en/security
- group: auth
  href: https://artifacts.apis.io/onshape/security/onshape-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/onshape-trust-center.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cad.onshape.com/appstore/dev-portal
- group: docs
  title: ''
  type: Documentation
  url: https://onshape-public.github.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://cad.onshape.com/glassworks/explorer/
- group: start
  title: ''
  type: GettingStarted
  url: https://onshape-public.github.io/docs/api-intro/quickstart/
- group: operate
  title: ''
  type: Support
  url: https://onshape-public.github.io/docs/help/
- group: company
  title: ''
  type: Blog
  url: https://www.onshape.com/en/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/onshape-public
- group: commercial
  title: ''
  type: Pricing
  url: https://www.onshape.com/en/pricing
- group: start
  title: ''
  type: SignUp
  url: https://cad.onshape.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.onshape.com/en/legal/terms-of-use
- group: commercial
  href: https://artifacts.apis.io/onshape/terms/onshape-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/onshape-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/onshape/compliance/onshape-compliance.yml
  title: ''
  type: Attestations
  url: compliance/onshape-compliance.yml
- group: other
  href: https://artifacts.apis.io/onshape/eligibility/onshape-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/onshape-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/onshape/ai-preferences/onshape-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/onshape-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/onshape/data-license/onshape-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/onshape-data-license.yml
created: '2026-07-17'
description: Onshape is a cloud-native computer-aided design (CAD) and product data management (PDM) platform, part of PTC, that runs entirely in a web browser with real-time collaboration, versioning, and configurations. Its public REST API (OpenAPI 3.0.1, base https://cad.onshape.com/api/v16) exposes documents, workspaces, versions and microversions, Part Studios, parts, assemblies, drawings, metadata, translations (CAD import/export), release management, and webhooks. Authentication is via OAuth 2.0 or HMAC-signed API keys, with offset/limit pagination and per-endpoint plus annual API call limits. Onshape was surfaced as an a16z portfolio company and enriched with its real developer surface by the API Evangelist pipeline.
finops:
- has_sources: true
  method: derived
  name: Onshape Finops
  primary_unit: user
  service_category: ''
  slug: onshape-finops
  template: false
image: https://github.com/onshape-public.png
layout: provider
modified: '2026-07-20'
name: Onshape
nav: Providers
network: true
overview: 'Onshape publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 42 APIs, including Account API, Alias API, AppAssociativeData API, and 39 more. Tagged areas include Company, CAD, PLM, Product Data Management, and Engineering.


  The Onshape catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Onshape''s developer surface includes authentication, changelog, documentation, API reference, getting-started guide, support, engineering blog, and 35 more developer resources.'
plans:
- name: Onshape Plans Pricing
  plan_count: 4
  slug: onshape-plans-pricing
- name: Onshape Price Estimates
  plan_count: 0
  slug: onshape-price-estimates
random_paper: 30
rate_limits:
- limit_count: 0
  name: Onshape Rate Limits
  slug: onshape-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Onshape API Rules
  rule_count: 69
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 18
  slug: onshape-rules
scopes:
- name: Onshape Scopes
  scope_count: 24
  slug: onshape-scopes
  summary_line: 24 scopes · authorizationCode
score:
  band: strong
  composite: 62.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.07
      facet: regulatory
      mean: 15.1
      score: 42.2
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 58.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.59
  coverage:
    artifact_dirs: 39
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 55.6
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 50.0
  previous_composite: 62.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 42
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/onshape/onshape-2026-08-07T190412.png
security:
- kind: authentication
  name: Onshape Authentication
  slug: onshape-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Onshape Domain Security
  slug: onshape-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Onshape Vulnerability Disclosure
  slug: onshape-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Onshape Trust Center
  slug: onshape-trust-center
  summary_line: SOC 2 Type 2
skill_count: 3
skills:
- name: Import and translate a CAD file into Onshape
  slug: onshape-import-and-translate-cad
  url: https://artifacts.apis.io/onshape/skills/onshape-import-and-translate-cad.md
- name: Create a release package and revision in Onshape
  slug: onshape-release-a-part
  url: https://artifacts.apis.io/onshape/skills/onshape-release-a-part.md
- name: Subscribe to Onshape model change webhooks
  slug: onshape-subscribe-to-model-webhooks
  url: https://artifacts.apis.io/onshape/skills/onshape-subscribe-to-model-webhooks.md
slug: onshape
tags:
- Company
- CAD
- PLM
- Product Data Management
- Engineering
- Manufacturing
- Design
- Cloud
- Developer Tools
website: https://www.onshape.com/
---
