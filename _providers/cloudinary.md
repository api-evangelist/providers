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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 183
  human_in_the_loop: 0
  name: Cloudinary Agentic Access
  operation_count: 295
  slug: cloudinary-agentic-access
  summary_line: 295 operations · 183 acting
api_count: 15
apis:
- description: The Transformation URL API delivers and transforms images and videos by composing parameters into the delivery URL path (/{cloud_name}/{resource_type}/{type}/{transformations}/{public_id}). Supports r
  name: Cloudinary Transformation URL API
  slug: transformations
- description: Cloudinary fires HTTP webhook notifications for upload completion, eager transformation completion, AI moderation outcomes, asset deletion, and backup events. Notifications include signatures for veri
  name: Cloudinary Notifications and Webhooks
  slug: notifications
- baseURL: https://api.cloudinary.com/v1_1
  baseurl_source: declared
  description: Manage the access keys, including a key and secret pair, for your product environment (sub-account). (In the Cloudinary Console and documentation, these are referred to as product environment API keys
  name: Cloudinary Access Keys API
  phrasing_intents:
  - id: getAccessKeys
    intent: List access keys for a product environment
    question: Which access keys exist for one of my product environments?
  - id: generateAccessKey
    intent: Generate an access key for a product environment
    question: How do I create a new access key for a sub-account?
  - id: deleteAccessKeyByName
    intent: Delete an access key by name
    question: Can I remove an access key from a product environment by its name?
  - id: updateAccessKey
    intent: Rename or enable an existing access key
    question: How do I rename an access key I already have?
  - id: deleteAccessKey
    intent: Delete an access key by API key
    question: How do I delete an access key using its API key?
  phrasing_ops: 5
  slug: cloudinary-access-keys-api
- baseURL: https://api.cloudinary.com/v1_1
  baseurl_source: declared
  description: Generate a visual transcription of a video and poll the analysis job.
  name: Cloudinary AI Video Analysis API
  phrasing_intents:
  - id: createAIVideoAnalysisJob
    intent: Submit a video for AI visual analysis
    question: How do I get a visual transcript of a stored video?
  - id: getAIVideoAnalysisJobStatus
    intent: Check an AI video analysis job
    question: Has my AI video analysis finished?
  - id: postV2VideoByCloudNameAiVideoAnalysis
    intent: Submit a video for AI analysis in a cloud
    question: Can I submit a video for AI analysis using the v2 API?
  - id: getV2VideoByCloudNameAiVideoAnalysisByJobId
    intent: Check an AI video analysis job in a cloud
    question: Can I poll a video analysis job through the v2 API?
  phrasing_ops: 4
  slug: cloudinary-ai-video-analysis-api
- baseURL: https://api.cloudinary.com/v1_1
  baseurl_source: declared
  description: Use the Analyze API to analyze any external asset and return details based on the type of analysis requested.
  name: Cloudinary Analysis API
  phrasing_intents:
  - id: analyze_ai_vision_general
    intent: Ask open-ended questions about an image
    question: What objects, people and text are in this image?
  - id: analyze_ai_vision_moderation
    intent: Moderate an image with yes/no questions
    question: Is this image safe to publish according to our content policy?
  - id: analyze_ai_vision_tagging
    intent: Tag an image against my own tag definitions
    question: Can I tag an image using my own brand taxonomy?
  - id: analyze_captioning
    intent: Generate a caption for an image
    question: Can I get a short caption describing what is in this image?
  - id: analyze_cld_fashion
    intent: Detect clothing items and attributes
    question: What clothing items are in this image and what material are they made of?
  - id: analyze_cld_text
    intent: Detect text in an image
    question: Does this image contain any text?
  - id: analyze_coco
    intent: Detect the 80 common objects in an image
    question: Which of the 80 common objects does this image contain?
  - id: analyze_google_logo_detection
    intent: Detect product logos in an image
    question: Can I detect well-known product logos in this image?
  phrasing_ops: 15
  slug: cloudinary-analysis-api
- baseURL: https://api.cloudinary.com/v1_1
  baseurl_source: declared
  description: Enables you to manage the tags, contextual metadata, and structured metadata values stored on specific assets.
  name: Cloudinary Asset Metadata API
  phrasing_intents:
  - id: updateAssetsTags
    intent: Tag or untag assets in bulk
    question: How do I add tags to several images at once?
  - id: updateAssetsContext
    intent: Set or clear contextual metadata on assets
    question: Can I attach contextual metadata to a batch of assets?
  - id: updateAssetsMetadata
    intent: Set structured metadata on assets
    question: How do I set custom structured metadata on several assets?
  phrasing_ops: 3
  slug: cloudinary-asset-metadata-api
- baseURL: https://api.cloudinary.com/v1_1
  baseurl_source: declared
  description: Enables you to manage relationships between assets.
  name: Cloudinary Asset Relations API
  phrasing_intents:
  - id: createAssetRelationsByAssetId
    intent: Relate an asset to other assets by asset ID
    question: Can I relate one asset to several others using only their 32-character asset IDs?
  - id: deleteAssetRelationsByAssetId
    intent: Unrelate an asset from other assets by asset ID
    question: How do I remove an asset from the other assets it's related to by asset ID?
  - id: createAssetRelationsByPublicId
    intent: Relate an asset to others by resource type and public ID
    question: Can I link an image to a video or transcript using their resource_type/type/public_id paths?
  - id: deleteAssetRelationsByPublicId
    intent: Unrelate an asset from others by resource type and public ID
    question: How do I unlink a video from its transcript when I only know their public IDs?
  phrasing_ops: 4
  slug: cloudinary-asset-relations-api
- baseURL: https://api.cloudinary.com/v1_1
  baseurl_source: declared
  description: Enables you to manage all the resources (assets) stored in your product environment.
  name: Cloudinary Assets API
  phrasing_intents:
  - id: renameAsset
    intent: Rename an uploaded asset
    question: How do I change an uploaded asset's public ID?
  - id: downloadAsset
    intent: Download an asset by public ID
    question: How do I download an image or video by its public ID?
  - id: explicitAsset
    intent: Apply actions to an existing asset
    question: How do I add a tag or change metadata on an asset already in Cloudinary?
  - id: generateArchive
    intent: Create a downloadable archive of assets
    question: How do I zip a set of images and videos together for download?
  - id: downloadBackupAsset
    intent: Download a backup copy of an asset
    question: How do I restore an older version of an asset from its backup?
  - id: destroyByAssetId
    intent: Delete an asset by its asset ID
    question: How do I permanently delete an asset using its immutable asset ID?
  - id: downloadAssetByAssetId
    intent: Download an asset by asset ID
    question: How do I download an asset when I only have its asset ID?
  - id: listResourceTypes
    intent: List the resource types in the account
    question: What resource types (image, video, raw) are in my Cloudinary account?
  phrasing_ops: 29
  slug: cloudinary-assets-api
- baseURL: https://api.cloudinary.com/v1_1
  baseurl_source: declared
  description: Backup retrieval operations.
  name: Cloudinary Backup API
  phrasing_intents:
  - id: downloadBackup
    intent: Download a backed-up asset version
    question: How do I retrieve an older version of an asset that was backed up?
  phrasing_ops: 1
  slug: cloudinary-backup-api
- baseURL: https://api.cloudinary.com/v1_1
  baseurl_source: declared
  description: Enables you to manage backup versions.
  name: Cloudinary Backups API
  phrasing_intents:
  - id: deleteBackupVersions
    intent: Delete backed up versions of an asset
    question: How do I remove old backed up versions of an asset?
  phrasing_ops: 1
  slug: cloudinary-backups-api
- baseURL: https://api.cloudinary.com/v1_1
  baseurl_source: declared
  description: Access billing usage information for your account and product environments.
  name: Cloudinary Billing Usage API
  phrasing_intents:
  - id: getBillingUsage
    intent: Get billing usage metrics
    question: How much storage, bandwidth and transformations have I used this year?
  phrasing_ops: 1
  slug: cloudinary-billing-usage-api
- baseURL: https://api.cloudinary.com/v2
  baseurl_source: declared
  description: Create and manage collections of assets, and publish shareable public pages for them.
  name: Cloudinary Collections API
  phrasing_intents:
  - id: listCollections
    intent: List collections in the asset management API
    question: Which collections exist in my Cloudinary account?
  - id: createCollection
    intent: Create a collection
    question: How do I create a collection to group assets?
  - id: getCollection
    intent: Get a collection
    question: What are the details of one collection?
  - id: updateCollection
    intent: Update a collection
    question: Can I rename a collection or change its description?
  - id: deleteCollection
    intent: Delete a collection
    question: How do I delete a collection?
  - id: listCollectionAssets
    intent: List the assets in a collection
    question: Which assets are in a collection?
  - id: addCollectionAssets
    intent: Add assets to a collection
    question: How do I add assets to a collection?
  - id: removeCollectionAssets
    intent: Remove assets from a collection
    question: How do I take assets out of a collection?
  phrasing_ops: 26
  slug: cloudinary-collections-api
- baseURL: https://api.cloudinary.com/v1_1
  baseurl_source: declared
  description: View and manage the custom policies that control permissions in your account and product environments. Each policy includes a statement defined in Cedar. For more information on writing Cedar statemen
  name: Cloudinary Custom Policies API
  phrasing_intents:
  - id: getCustomPolicies
    intent: List custom permission policies
    question: Which custom policies are defined for my account?
  - id: createCustomPolicy
    intent: Create a custom policy
    question: How do I create a custom policy with a Cedar statement?
  - id: getCustomPolicy
    intent: Get a custom policy
    question: What does one custom policy allow?
  - id: updateCustomPolicy
    intent: Replace a custom policy
    question: How do I change the statement of an existing custom policy?
  - id: deleteCustomPolicy
    intent: Delete a custom policy
    question: How do I delete a custom policy?
  phrasing_ops: 5
  slug: cloudinary-custom-policies-api
- baseURL: https://api.cloudinary.com/v1_1
  baseurl_source: declared
  description: View all the system and custom policies that are granted to a principal.
  name: Cloudinary Effective Policies API
  phrasing_intents:
  - id: getEffectivePolicies
    intent: List effective permission policies for a principal
    question: Which roles and custom policies apply to a user in my account?
  phrasing_ops: 1
  slug: cloudinary-effective-policies-api
- baseURL: https://api.cloudinary.com/v1_1
  baseurl_source: declared
  description: Generates derived images from a multi-frame/page file.
  name: Cloudinary Explode API
  phrasing_intents:
  - id: explodeResource
    intent: Split a PDF or animated image into pages
    question: How do I turn a multi-page PDF into one image per page?
  phrasing_ops: 1
  slug: cloudinary-explode-api
- baseURL: https://api.cloudinary.com/v1_1
  baseurl_source: declared
  description: Enables you to manage the asset folders in your product environment.
  name: Cloudinary Folders API
  phrasing_intents:
  - id: showFolder
    intent: List sub-folders under a folder
    question: What sub-folders sit under a given folder path?
  - id: updateFolder
    intent: Rename or move a folder
    question: Can I move a whole folder and its assets to a new path?
  - id: createFolder
    intent: Create an empty folder
    question: How do I create a new empty folder in my media library?
  - id: destroyFolder
    intent: Delete a folder and its assets
    question: Can I delete a folder along with every asset it contains?
  - id: listRootFolders
    intent: List root folders
    question: Which root folders exist in my account?
  - id: searchFolders
    intent: Search folders by expression
    question: Can I find folders whose attributes match a Lucene-like expression?
  - id: searchFoldersPost
    intent: Search folders with a POST body expression
    question: Can I pass a Lucene-like folder search expression in a POST body?
  - id: getFolderRoles
    intent: List a folder's roles and permissions
    question: Who has what roles on a given folder, including inherited ones?
  phrasing_ops: 13
  slug: cloudinary-folders-api
- baseURL: https://api.cloudinary.com/v2
  baseurl_source: declared
  description: Generate images from text prompts using AI models.
  name: Cloudinary Generation API
  phrasing_intents:
  - id: generate_image
    intent: Generate an image from a text prompt
    question: How do I create a photo or logo from a text description?
  - id: generate_image_from_images
    intent: Edit or combine images with a text prompt
    question: How do I change the background of an existing photo with AI?
  - id: postGenerateByCloudNameTextToImage
    intent: Generate an image from a text prompt (legacy path)
    question: Is there an older path that still generates an image from text?
  - id: postGenerateByCloudNameImageToImage
    intent: Edit or combine images with a text prompt (legacy path)
    question: Is there an older path that still edits images with a prompt?
  phrasing_ops: 4
  slug: cloudinary-generation-api
- baseURL: https://api.cloudinary.com/v1_1
  baseurl_source: declared
  description: Manage reusable image-to-video prompts.
  name: Cloudinary Image To Video Prompts API
  phrasing_intents:
  - id: getImageToVideoPrompts
    intent: List all saved image-to-video prompts
    question: Which reusable prompts do I have saved for generating videos from images?
  - id: createImageToVideoPrompt
    intent: Save a reusable image-to-video prompt
    question: Can I save a motion prompt so I can reuse it on future image-to-video generations?
  - id: getImageToVideoPrompt
    intent: Retrieve a saved image-to-video prompt
    question: How can I look up the text of one saved image-to-video prompt using its ID?
  - id: updateImageToVideoPrompt
    intent: Update a saved image-to-video prompt
    question: Can I edit the name or text of a prompt I already saved for image-to-video?
  - id: deleteImageToVideoPrompt
    intent: Delete a saved image-to-video prompt
    question: How can I get rid of a saved image-to-video prompt I no longer use?
  - id: getImageToVideoPrompts
    intent: List saved image-to-video prompts
    question: What reusable image-to-video prompts have I saved?
  - id: createImageToVideoPrompt
    intent: Save a reusable prompt in a named cloud
    question: How do I save a reusable image-to-video prompt under a specific cloud name using the v2 video endpoint?
  - id: getImageToVideoPrompt
    intent: Get one image-to-video prompt
    question: What motion prompt is saved under a given image-to-video prompt ID?
  phrasing_ops: 10
  slug: cloudinary-image-to-video-prompts-api
- baseURL: https://api.cloudinary.com/v1_1
  baseurl_source: declared
  description: Enables you to initiate and track an initial backup of existing assets in your product environment.
  name: Cloudinary Initial Backup API
  phrasing_intents:
  - id: createInitialBackup
    intent: Start an initial backup
    question: How do I kick off an initial backup of my existing assets?
  - id: listInitialBackups
    intent: List initial backups
    question: Which initial backups have been run on my account?
  - id: getInitialBackup
    intent: Check an initial backup's status
    question: Has my initial backup finished yet?
  phrasing_ops: 3
  slug: cloudinary-initial-backup-api
- baseURL: https://api.cloudinary.com/v1_1
  baseurl_source: declared
  description: Enables you to manage structured metadata fields.
  name: Cloudinary Metadata Fields API
  phrasing_intents:
  - id: createMetadataField
    intent: Create a structured metadata field
    question: How do I add a new metadata field to a Cloudinary account?
  - id: listMetadataFields
    intent: List structured metadata fields
    question: What metadata fields are defined in my Cloudinary account?
  - id: getMetadataField
    intent: Get a structured metadata field
    question: What type and validation does a particular metadata field have?
  - id: updateMetadataField
    intent: Update a structured metadata field
    question: How do I change the label or type of an existing metadata field?
  - id: deleteMetadataField
    intent: Delete a structured metadata field
    question: How do I delete a metadata field and all its associated data?
  - id: searchMetadataFieldDatasource
    intent: Search values across all metadata datasources
    question: Can I search through every metadata field's allowed values at once?
  - id: reorderMetadataFields
    intent: Reorder all metadata fields
    question: How do I sort every metadata field in my account?
  - id: reorderMetadataField
    intent: Move one metadata field to a position
    question: How do I move a single metadata field to a specific position?
  phrasing_ops: 14
  slug: cloudinary-metadata-fields-api
- baseURL: https://api.cloudinary.com/v1_1
  baseurl_source: declared
  description: Enables you to set up dependencies and relationships between structured metadata fields and options.
  name: Cloudinary Metadata Rules API
  phrasing_intents:
  - id: createMetadataRule
    intent: Create a metadata rule
    question: How do I create a new metadata rule that sets a field when a condition is met?
  - id: listMetadataRules
    intent: List metadata rules
    question: Which conditional metadata rules are defined in my account?
  - id: updateMetadataRule
    intent: Update a metadata rule
    question: Can I change the condition or result of an existing metadata rule?
  - id: deleteMetadataRule
    intent: Delete a metadata rule
    question: How do I permanently delete a metadata rule?
  phrasing_ops: 4
  slug: cloudinary-metadata-rules-api
- baseURL: https://api.cloudinary.com/v1_1
  baseurl_source: declared
  description: Enables you to manage moderation definitions.
  name: Cloudinary Moderations API
  phrasing_intents:
  - id: listResourcesByModerationKindAndStatus
    intent: List resources by moderation kind and status
    question: Which images or videos were flagged by a particular moderation kind?
  phrasing_ops: 1
  slug: cloudinary-moderations-api
- baseURL: https://api.cloudinary.com/v1_1
  baseurl_source: declared
  description: APIs for accessing and managing face recognition results.
  name: Cloudinary People API
  phrasing_intents:
  - id: listPeople
    intent: List people recognized in images
    question: Which people have been recognized in my images?
  - id: getPerson
    intent: Get a recognized person
    question: What details are stored for one recognized person?
  - id: updatePerson
    intent: Rename or change a person's thumbnail
    question: How do I rename a person Cloudinary already recognized?
  - id: inspectPeoplePermissions
    intent: Check my permissions on people
    question: Am I allowed to update or delete the people in my environment?
  phrasing_ops: 4
  slug: cloudinary-people-api
- baseURL: https://api.cloudinary.com/v1_1
  baseurl_source: declared
  description: View roles associated with a specified principal, and add or remove a role associated with a principal.
  name: Cloudinary Principals API
  phrasing_intents:
  - id: getPrincipalRoles
    intent: List roles assigned to a principal
    question: Which roles are assigned to a particular user or API key?
  - id: updatePrincipalRoles
    intent: Assign or remove roles from a principal
    question: How do I give a user a new role in my account?
  - id: inspect
    intent: List principals and their roles in a scope
    question: Who has roles applied to a specific folder or collection?
  - id: inspectMultiple
    intent: Check role assignments for a list of principals
    question: Can I check the roles of several principals in one request?
  phrasing_ops: 4
  slug: cloudinary-principals-api
- baseURL: https://api.cloudinary.com/v1_1
  baseurl_source: declared
  description: Manage the product environments (sub-accounts) of your main account.
  name: Cloudinary Product Environments API
  phrasing_intents:
  - id: getProductEnvironments
    intent: List product environments
    question: Which sub-accounts are my product environments?
  - id: createProductEnvironment
    intent: Create a product environment
    question: How do I create a new sub-account for a staging environment?
  - id: getProductEnvironment
    intent: Get a product environment
    question: What are the details of one product environment?
  - id: updateProductEnvironment
    intent: Update a product environment
    question: How do I rename a product environment?
  - id: deleteProductEnvironment
    intent: Delete a product environment
    question: How do I delete a sub-account?
  phrasing_ops: 5
  slug: cloudinary-product-environments-api
- baseURL: https://api.cloudinary.com/v1_1
  baseurl_source: declared
  description: View shared Permissions system utilities, including the system roles and policies catalog, Cedar policy validation, and the Cedar schema. These endpoints are publicly accessible and don't require auth
  name: Cloudinary Public API
  phrasing_intents:
  - id: getSystemRolesAndPoliciesCatalog
    intent: List system roles and policies
    question: What system roles and policies are predefined for my account?
  - id: validateCedarPolicy
    intent: Validate a Cedar policy
    question: Can I check a Cedar policy for syntax errors before saving it?
  - id: getCedarSchema
    intent: Get the Cedar policy schema
    question: Where can I see the Cedar policy schema?
  phrasing_ops: 3
  slug: cloudinary-public-api
- baseURL: https://api.cloudinary.com/v1_1
  baseurl_source: declared
  description: All roles include one or more predefined **system policies**, and can be applied to principals to enforce these policies. You can **manage custom roles**, where you select the system policies. You can
  name: Cloudinary Roles API
  phrasing_intents:
  - id: getRoles
    intent: List roles in an account
    question: What roles exist in my Cloudinary account?
  - id: createRole
    intent: Create a custom role
    question: How do I create a custom role with a set of system policies?
  - id: getRole
    intent: Get a role's policies
    question: What policies does a specific role grant?
  - id: updateRole
    intent: Update a custom role
    question: How do I rename an existing custom role?
  - id: deleteRole
    intent: Delete a custom role
    question: How do I delete a custom role I no longer use?
  - id: getRolePrincipals
    intent: List principals assigned to a role
    question: Who is assigned a particular role?
  - id: updateRolePrincipals
    intent: Assign principals to a role
    question: How do I give a role to a new user or group?
  phrasing_ops: 7
  slug: cloudinary-roles-api
- baseURL: https://api.cloudinary.com/v1_1
  baseurl_source: declared
  description: APIs for searching resources using text and visual search capabilities
  name: Cloudinary Search API
  phrasing_intents:
  - id: searchAssets
    intent: Search assets by field values
    question: How do I find all images tagged with a certain keyword?
  - id: visualSearchAssets
    intent: Find assets by visual similarity
    question: How do I find images visually similar to a given photo?
  phrasing_ops: 2
  slug: cloudinary-search-api
- baseURL: https://api.cloudinary.com/v1_1
  baseurl_source: declared
  description: Enables you to manage streaming profiles
  name: Cloudinary Streaming Profiles API
  phrasing_intents:
  - id: createStreamingProfile
    intent: Create an adaptive streaming profile
    question: How do I define a new adaptive streaming profile for video?
  - id: getStreamingProfiles
    intent: List adaptive streaming profiles
    question: Which adaptive streaming profiles are defined in my account?
  - id: getStreamingProfile
    intent: Get one adaptive streaming profile
    question: What representations does a specific streaming profile contain?
  - id: updateStreamingProfile
    intent: Change an adaptive streaming profile
    question: How do I change the representations of an existing streaming profile?
  - id: deleteStreamingProfile
    intent: Delete or reset a streaming profile
    question: How do I delete a custom streaming profile?
  phrasing_ops: 5
  slug: cloudinary-streaming-profiles-api
- baseURL: https://api.cloudinary.com/v1_1
  baseurl_source: declared
  description: View all system policies predefined by Cloudinary, which can be associated with roles.
  name: Cloudinary System Policies API
  phrasing_intents:
  - id: getSystemPolicies
    intent: List system permission policies
    question: What system-level permission policies are defined for my account?
  phrasing_ops: 1
  slug: cloudinary-system-policies-api
- baseURL: https://api.cloudinary.com/v1_1
  baseurl_source: declared
  description: Enables you to manage the tags used in your product environment.
  name: Cloudinary Tags API
  phrasing_intents:
  - id: listResourceTags
    intent: List tags on assets
    question: Which tags are applied to my images or videos?
  phrasing_ops: 1
  slug: cloudinary-tags-api
- baseURL: https://api.cloudinary.com/v1_1
  baseurl_source: declared
  description: Query the status of analysis tasks.
  name: Cloudinary Tasks API
  phrasing_intents:
  - id: get_analysis_task_status
    intent: Check an analysis task
    question: Has my image analysis task finished?
  - id: get_generation_task_status
    intent: Check a generation task (v2)
    question: Is my image generation task done?
  - id: getGenerateByCloudNameTasksByTaskId
    intent: Check a generation task (legacy)
    question: Is my image generation done using the legacy generation path?
  phrasing_ops: 3
  slug: cloudinary-tasks-api
- baseURL: https://api.cloudinary.com/v1_1
  baseurl_source: declared
  description: Apply transformations to existing assets.
  name: Cloudinary Transformation API
  phrasing_intents:
  - id: explicitAction
    intent: Apply actions to an existing asset
    question: How do I tag an existing image or video?
  phrasing_ops: 1
  slug: cloudinary-transformation-api
- baseURL: https://api.cloudinary.com/v1_1
  baseurl_source: declared
  description: Enables you to manage named and unnamed transformations.
  name: Cloudinary Transformations API
  phrasing_intents:
  - id: listTransformations
    intent: List named and unnamed transformations
    question: Which named transformations are defined in my account?
  - id: getTransformation
    intent: Get a transformation definition
    question: What does a specific transformation do?
  - id: createTransformation
    intent: Create a named transformation
    question: How do I give a name to a transformation string?
  - id: updateTransformation
    intent: Update a transformation definition
    question: How do I change an existing transformation?
  - id: deleteTransformation
    intent: Delete a transformation
    question: How do I remove a named transformation?
  phrasing_ops: 5
  slug: cloudinary-transformations-api
- baseURL: https://api.cloudinary.com/v1_1
  baseurl_source: declared
  description: Enables you to manage event triggers and notifications.
  name: Cloudinary Triggers API
  phrasing_intents:
  - id: listTrigger
    intent: List webhook triggers
    question: Which webhook triggers are configured for my product environment?
  - id: createTrigger
    intent: Create a webhook trigger
    question: How do I get notified by webhook when a specific event happens?
  - id: updateTrigger
    intent: Change a webhook trigger's URL
    question: Can I point an existing trigger at a different callback URL?
  - id: deleteTrigger
    intent: Delete a webhook trigger
    question: How do I stop webhook notifications by deleting a trigger?
  - id: testTrigger
    intent: Test a trigger's filter against sample data
    question: How do I check that a trigger's filter matches the events I expect?
  phrasing_ops: 5
  slug: cloudinary-triggers-api
- baseURL: https://api.cloudinary.com/v1_1
  baseurl_source: declared
  description: Uploads files to the active product environment.
  name: Cloudinary Upload API
  phrasing_intents:
  - id: uploadAsset
    intent: Upload an image, video or file
    question: How do I upload a new image or video to Cloudinary?
  - id: renameAsset
    intent: Rename an existing asset
    question: Can I change the public ID of an image I already uploaded?
  - id: destroyAsset
    intent: Delete an asset
    question: How do I permanently delete a single image from Cloudinary?
  - id: manageTags
    intent: Add, remove or replace asset tags
    question: Can I tag an existing image so I can find it later?
  - id: manageContext
    intent: Add or remove contextual metadata
    question: Can I add a key-value pair like 'location' to an image?
  - id: updateMetadata
    intent: Update structured metadata fields
    question: How do I change structured metadata fields on an asset?
  phrasing_ops: 6
  slug: cloudinary-upload-api
- baseURL: https://api.cloudinary.com/v1_1
  baseurl_source: declared
  description: Enables you to manage upload mappings
  name: Cloudinary Upload Mappings API
  phrasing_intents:
  - id: listUploadMappings
    intent: List upload mapping rules
    question: Which upload presets are mapped to folders and URL templates in my account?
  - id: createUploadMapping
    intent: Map a folder to an upload URL template
    question: How do I make uploads to a folder go into a specific folder and use a custom URL?
  - id: updateUploadMapping
    intent: Change a folder's upload URL template
    question: How do I change the URL template used for images uploaded to a folder?
  - id: deleteUploadMapping
    intent: Delete a folder's upload mapping
    question: How do I stop a folder from getting its own URL template?
  - id: replaceUploadMappings
    intent: Replace all upload mappings at once
    question: Can I overwrite every upload mapping in one call?
  phrasing_ops: 5
  slug: cloudinary-upload-mappings-api
- baseURL: https://api.cloudinary.com/v1_1
  baseurl_source: declared
  description: Enables you to manage upload presets.
  name: Cloudinary Upload Presets API
  phrasing_intents:
  - id: createUploadPreset
    intent: Create an upload preset
    question: How do I create a preset that limits which upload parameters users can pass?
  - id: listUploadPresets
    intent: List upload presets
    question: Which upload presets are configured in my account?
  - id: getUploadPreset
    intent: Get an upload preset
    question: What settings does a particular upload preset have?
  - id: updateUploadPreset
    intent: Update an upload preset
    question: How do I change the parameter whitelist on an existing upload preset?
  - id: deleteUploadPreset
    intent: Delete an upload preset
    question: How do I remove an upload preset I no longer use?
  phrasing_ops: 5
  slug: cloudinary-upload-presets-api
- baseURL: https://api.cloudinary.com/v1_1
  baseurl_source: declared
  description: Gets usage details
  name: Cloudinary Usage API
  phrasing_intents:
  - id: getUsage
    intent: Get storage, credits and bandwidth usage
    question: How much storage and bandwidth has my account used this month?
  phrasing_ops: 1
  slug: cloudinary-usage-api
- baseURL: https://api.cloudinary.com/v1_1
  baseurl_source: declared
  description: Manage the groups for the users in your account
  name: Cloudinary User Groups API
  phrasing_intents:
  - id: getUserGroups
    intent: List user groups
    question: Which user groups exist in my account?
  - id: createUserGroup
    intent: Create a user group
    question: How do I create a new user group for my account?
  - id: getUserGroup
    intent: Get a user group
    question: What are the details of one user group?
  - id: updateUserGroup
    intent: Rename a user group
    question: How do I rename an existing user group?
  - id: deleteUserGroup
    intent: Delete a user group
    question: How do I delete a user group I no longer need?
  - id: getUsersInUserGroup
    intent: List users in a user group
    question: Who belongs to a particular user group?
  - id: addUserToUserGroup
    intent: Add a user to a user group
    question: How do I add a user to an existing user group?
  - id: removeUserFromUserGroup
    intent: Remove a user from a user group
    question: How do I take a user out of a user group?
  phrasing_ops: 8
  slug: cloudinary-user-groups-api
- baseURL: https://api.cloudinary.com/v1_1
  baseurl_source: declared
  description: Manage the users for your account.
  name: Cloudinary Users API
  phrasing_intents:
  - id: getUsers
    intent: List users in the account
    question: Which users have access to my account?
  - id: createUser
    intent: Create a user
    question: How do I add a new user to my account?
  - id: getUser
    intent: Get a user
    question: What role and sub-accounts does a specific user have?
  - id: updateUser
    intent: Update a user
    question: How do I change a user's role or email?
  - id: deleteUser
    intent: Delete a user
    question: How do I remove a user from my account?
  - id: getGroupsForUser
    intent: List groups a user belongs to
    question: Which user groups does a user belong to?
  - id: getSubAccountsForUser
    intent: List sub-accounts a user can access
    question: Which product environments can a user access?
  phrasing_ops: 7
  slug: cloudinary-users-api
- baseURL: https://api.cloudinary.com/v1_1
  baseurl_source: declared
  description: Gets video analytics
  name: Cloudinary Video Analytics API
  phrasing_intents:
  - id: getVideoViews
    intent: Get video views analytics
    question: How many views has a particular video got?
  phrasing_ops: 1
  slug: cloudinary-video-analytics-api
- baseURL: https://api.cloudinary.com/v1_1
  baseurl_source: declared
  description: Create and manage Video Canvas applets.
  name: Cloudinary Video Canvas API
  phrasing_intents:
  - id: listVideoCanvasApplets
    intent: List saved Video Canvas applets
    question: Which Video Canvas applets have I saved?
  - id: createVideoCanvasApplet
    intent: Create a Video Canvas applet
    question: How do I build a reusable video workflow from blocks and connections?
  - id: getVideoCanvasApplet
    intent: Get a Video Canvas applet
    question: What inputs, blocks and outputs does a saved applet have?
  - id: updateVideoCanvasApplet
    intent: Replace a Video Canvas applet's content
    question: How do I overwrite an existing applet's blocks?
  - id: deleteVideoCanvasApplet
    intent: Delete a Video Canvas applet
    question: How do I delete a saved applet?
  - id: getV2VideoByCloudNameVideoCanvasApplets
    intent: List applets for a cloud name
    question: Which applets exist in a particular cloud name?
  - id: postV2VideoByCloudNameVideoCanvasApplets
    intent: Create an applet for a cloud name
    question: How do I create an applet scoped to one cloud name?
  - id: getV2VideoByCloudNameVideoCanvasAppletsByAppletId
    intent: Get an applet for a cloud name
    question: What does a specific applet look like in a cloud name?
  phrasing_ops: 10
  slug: cloudinary-video-canvas-api
- baseURL: https://api.cloudinary.com/v1_1
  baseurl_source: declared
  description: Generate a video from an image and poll the generation job.
  name: Cloudinary Video Generate API
  phrasing_intents:
  - id: createVideoGenerateJob
    intent: Generate a video from an image and prompt
    question: How do I turn a still image into a short video with AI?
  - id: getVideoGenerateJobStatus
    intent: Check an image-to-video generation job
    question: Has my image-to-video job finished generating?
  - id: createVideoGenerateJob
    intent: Generate a video from an image (v2 endpoint)
    question: Can I generate a video from an image through the v2 video API?
  - id: getVideoGenerateJobStatus
    intent: Check an image-to-video job (v2 endpoint)
    question: Can I check an image-to-video job through the v2 video API?
  phrasing_ops: 4
  slug: cloudinary-video-generate-api
- baseURL: https://res.cloudinary.com
  baseurl_source: declared
  description: Live Stream endpoint
  name: Cloudinary Live Stream API
  phrasing_intents:
  - id: getLiveStreams
    intent: List live streams in a cloud name
    question: Which RTMP live streams are running in my cloud name?
  - id: createLiveStream
    intent: Create a live stream in a cloud name
    question: How do I create a new RTMP live stream for a cloud name?
  - id: getLiveStream
    intent: Get a live stream in a cloud name
    question: What are the settings of one live stream in a cloud name?
  - id: updateLiveStream
    intent: Update a live stream in a cloud name
    question: How do I rename a live stream in a cloud name?
  - id: deleteLiveStream
    intent: Delete a live stream in a cloud name
    question: How do I delete a live stream from a cloud name?
  - id: activateLiveStream
    intent: Activate a live stream in a cloud name
    question: How do I start a live stream that is idle in a cloud name?
  - id: idleLiveStream
    intent: Idle a live stream in a cloud name
    question: How do I pause a live stream without deleting it in a cloud name?
  - id: getLiveStreamOutputs
    intent: List outputs of a live stream in a cloud name
    question: Which outputs are attached to a live stream in a cloud name?
  phrasing_ops: 24
  slug: cloudinary-live-stream-api
artifact_total: 150
asyncapis:
- description: 'AsyncAPI description of Cloudinary''s outbound notification (webhook) surface. Cloudinary delivers event notifications by issuing HTTP POST requests with a JSON body to a notification URL the customer '
  name: Cloudinary Notifications
  slug: cloudinary-notifications-asyncapi
collections:
- collection_type: open
  name: Cloudinary Upload Backup API
  slug: open-cloudinary-backup-api
- collection_type: open
  name: Cloudinary Upload Backup Transformation API
  slug: open-cloudinary-transformation-api
- collection_type: open
  name: Cloudinary Backup Upload API
  slug: open-cloudinary-upload-api
- collection_type: open
  name: Cloudinary Upload API
  slug: open-cloudinary
common:
- group: design
  href: https://artifacts.apis.io/cloudinary/rules/cloudinary-rules.yml
  title: ''
  type: Spectral
  url: rules/cloudinary-rules.yml
- group: design
  href: https://artifacts.apis.io/cloudinary/rules/cloudinary-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/cloudinary-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/cloudinary/rules/cloudinary-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/cloudinary-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/cloudinary/json-ld/cloudinary-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cloudinary-context.jsonld
- group: design
  href: https://artifacts.apis.io/cloudinary/vocabulary/cloudinary-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cloudinary-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cloudinary/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cloudinary/data-model/cloudinary-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cloudinary-data-model.yml
- group: design
  href: https://artifacts.apis.io/cloudinary/components/cloudinary-components.yml
  title: ''
  type: Components
  url: components/cloudinary-components.yml
- group: build
  href: https://artifacts.apis.io/cloudinary/cli/cloudinary-cli.yml
  title: ''
  type: CLI
  url: cli/cloudinary-cli.yml
- group: design
  href: https://artifacts.apis.io/cloudinary/conventions/cloudinary-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cloudinary-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://cloudinary.com/trust
- group: operate
  href: https://artifacts.apis.io/cloudinary/lifecycle/cloudinary-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cloudinary-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cloudinary/lifecycle/cloudinary-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cloudinary-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cloudinary/errors/cloudinary-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cloudinary-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cloudinary/conformance/cloudinary-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cloudinary-conformance.yml
- group: other
  href: https://artifacts.apis.io/cloudinary/overlays/cloudinary-access-keys-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cloudinary-access-keys-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cloudinary/llms/cloudinary-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloudinary-llms.txt
- group: agent
  href: https://artifacts.apis.io/cloudinary/llms/cloudinary-documentation-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloudinary-documentation-llms.txt
- group: build
  href: https://artifacts.apis.io/cloudinary/mcp/cloudinary-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cloudinary-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cloudinary/mcp/cloudinary-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cloudinary-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cloudinary/well-known/cloudinary-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cloudinary-well-known.yml
- group: other
  href: https://artifacts.apis.io/cloudinary/hosts/cloudinary-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cloudinary-hosts.yml
- group: build
  href: https://artifacts.apis.io/cloudinary/integrations/cloudinary-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cloudinary-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cloudinary/vendors/cloudinary-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cloudinary-vendors.yml
- group: build
  href: https://artifacts.apis.io/cloudinary/packages/cloudinary-packages.yml
  title: ''
  type: SDKs
  url: packages/cloudinary-packages.yml
- group: build
  title: ''
  type: Node.js SDK
  url: https://github.com/cloudinary/cloudinary_npm
- group: build
  title: ''
  type: Python SDK
  url: https://github.com/cloudinary/pycloudinary
- group: build
  title: ''
  type: Ruby SDK
  url: https://github.com/cloudinary/cloudinary_gem
- group: build
  title: ''
  type: PHP SDK
  url: https://github.com/cloudinary/cloudinary_php
- group: build
  title: ''
  type: Java SDK
  url: https://github.com/cloudinary/cloudinary_java
- group: build
  title: ''
  type: Go SDK
  url: https://github.com/cloudinary/cloudinary-go
- group: build
  href: https://artifacts.apis.io/cloudinary/packages/cloudinary-packages.yml
  title: ''
  type: Packages
  url: packages/cloudinary-packages.yml
- group: other
  title: ''
  type: Leadership
  url: https://cloudinary.com/team
- group: auth
  href: https://artifacts.apis.io/cloudinary/scopes/cloudinary-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cloudinary-scopes.yml
- group: auth
  href: https://artifacts.apis.io/cloudinary/security/cloudinary-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cloudinary-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/cloudinary/plans/cloudinary-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloudinary-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cloudinary/rate-limits/cloudinary-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cloudinary-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cloudinary/finops/cloudinary-finops.yml
  title: ''
  type: FinOps
  url: finops/cloudinary-finops.yml
- group: other
  href: https://artifacts.apis.io/cloudinary/capabilities/cloudinary-capability-edges.yml
  title: Cloudinary Business Capability Map
  type: CapabilityMap
  url: capabilities/cloudinary-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cloudinary/agentic-access/cloudinary-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cloudinary-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cloudinary/security/cloudinary-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudinary-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cloudinary/authentication/cloudinary-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudinary-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cloudinary
- group: company
  title: ''
  type: Website
  url: https://cloudinary.com/
- group: start
  title: ''
  type: Portal
  url: https://console.cloudinary.com/
- group: docs
  title: ''
  type: Documentation
  url: https://cloudinary.com/documentation
- group: start
  title: ''
  type: Signup
  url: https://cloudinary.com/users/register_free
- group: commercial
  title: ''
  type: Pricing
  url: https://cloudinary.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloudinary.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/cloudinary
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloudinary.com/tos
- group: commercial
  title: ''
  type: Privacy
  url: https://cloudinary.com/privacy
- group: build
  title: ''
  type: Integrations
  url: https://cloudinary.com/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://cloudinary.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/cloudinary/terms/cloudinary-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cloudinary-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cloudinary/privacy/cloudinary-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cloudinary-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cloudinary/eligibility/cloudinary-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cloudinary-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cloudinary/data-license/cloudinary-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cloudinary-data-license.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cloudinary.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://cloudinary.com/documentation/cloudinary_references
- group: start
  title: ''
  type: GettingStarted
  url: https://cloudinary.com/documentation/cloudinary_developer_get_started
- group: start
  title: ''
  type: Quickstart
  url: https://cloudinary.com/documentation/sdk_quickstarts
- group: company
  title: ''
  type: Blog
  url: https://cloudinary.com/blog/
- group: other
  title: ''
  type: RSSFeed
  url: https://cloudinary.com/blog/feed
- group: operate
  title: ''
  type: Support
  url: https://support.cloudinary.com/hc/en-us
- group: start
  title: ''
  type: Login
  url: https://cloudinary.com/users/login
- group: company
  title: ''
  type: Newsroom
  url: https://cloudinary.com/newsroom
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://cloudinary.com/documentation/programmable_media_release_notes
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/cloudinaryteam/workspace/programmable-media/overview
- group: other
  href: https://artifacts.apis.io/cloudinary/regulatory/cloudinary-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/cloudinary-regulatory-posture.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://cloudinary.com/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://cloudinary.com/trust/subprocessors
- group: other
  title: ''
  type: DataResidency
  url: https://cloudinary.com/trust
- group: operate
  title: ''
  type: IncidentNotification
  url: https://cloudinary-marketing-res.cloudinary.com/image/upload/v1780332751/Cloudinary_Data_Processing_Agreenent_DPA_June_2026.pdf
- group: other
  title: ''
  type: NoticeAndAction
  url: https://cloudinary.com/dmca
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://cloudinary.com/.well-known/agent-skills/index.json
created: '2024-11-13'
description: Cloudinary is a cloud-based service that provides comprehensive solutions for managing digital media assets, including images and videos, for websites and mobile applications. The platform exposes REST APIs for uploading and transforming media, administering assets and product environments, provisioning users and accounts, and configuring granular permissions. APIs use Basic Authentication with API key and secret over HTTPS.
features:
- 'Free: 25 monthly credits with all core features'
- 'Plus at $99/mo: 225 credits, S3 backup, auto-tagging'
- 'Advanced at $249/mo: 600 credits, custom domain, SSL'
- 'Enterprise: custom credits, multi-CDN, dedicated CSM'
- Credits = sum of transformations + storage + bandwidth
- Image and video transformation API
- URL-based on-the-fly transformations
- Video transcoding and adaptive bitrate streaming
- Upload API with auto-tagging
- 'Admin API: 500 req/hr Free, 2K req/hr Paid'
- Bulk delete up to 1,000 resources/request
- AI-powered transformations (background removal, generative fill)
- Auto-format and auto-quality for delivery
- Programmable Media SDKs (JS, mobile, server)
- Digital Asset Management (DAM) with workflows
- Multi-CDN delivery (Akamai + Fastly + others on Enterprise)
finops:
- has_sources: true
  method: derived
  name: Cloudinary Finops
  primary_unit: 3 users / 2 accounts
  service_category: ''
  slug: cloudinary-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cloudinary.png
json_schemas:
- name: AIVideoAnalysisPayload
  property_count: 2
  slug: cloudinary-aivideo-analysis-payload
- name: AIVideoAnalysisWrappedResponse
  property_count: 2
  slug: cloudinary-aivideo-analysis-wrapped-response
- name: AnalyzeAIVisionGeneralRequest
  property_count: 4
  slug: cloudinary-analyze-aivision-general-request
- name: AnalyzeAIVisionModerationRequest
  property_count: 4
  slug: cloudinary-analyze-aivision-moderation-request
- name: AnalyzeAIVisionModerationResponse
  property_count: 3
  slug: cloudinary-analyze-aivision-moderation-response
- name: AnalyzeAIVisionTaggingRequest
  property_count: 4
  slug: cloudinary-analyze-aivision-tagging-request
- name: AnalyzeGoogleLogoDetectionResponse
  property_count: 3
  slug: cloudinary-analyze-google-logo-detection-response
- name: Asset
  property_count: 6
  slug: cloudinary-asset
- name: BillingUsageResponse
  property_count: 0
  slug: cloudinary-billing-usage-response
- name: CedarSchemaResponse
  property_count: 1
  slug: cloudinary-cedar-schema-response
- name: Contract.CreateCollectionRequestPayload
  property_count: 4
  slug: cloudinary-contract-create-collection-request-payload
- name: Contract.CreatePublicPageRequestPayload
  property_count: 6
  slug: cloudinary-contract-create-public-page-request-payload
- name: Contract.ListCollectionAssetsResponse
  property_count: 3
  slug: cloudinary-contract-list-collection-assets-response
- name: Contract.ListCollectionsResponse
  property_count: 3
  slug: cloudinary-contract-list-collections-response
- name: Contract.UpdateCollectionRequestPayload
  property_count: 3
  slug: cloudinary-contract-update-collection-request-payload
- name: Contract.UpdatePublicPageRequestPayload
  property_count: 11
  slug: cloudinary-contract-update-public-page-request-payload
- name: CreateRole
  property_count: 6
  slug: cloudinary-create-role
- name: CustomPoliciesResponse
  property_count: 2
  slug: cloudinary-custom-policies-response
- name: datasource_search_result
  property_count: 3
  slug: cloudinary-datasource-search-result
- name: generate_archive_request
  property_count: 26
  slug: cloudinary-generate-archive-request
- name: GenerateImageRequest
  property_count: 8
  slug: cloudinary-generate-image-request
- name: GenerateImageResult
  property_count: 4
  slug: cloudinary-generate-image-result
- name: GenericRequest
  property_count: 0
  slug: cloudinary-genericrequest
- name: GenericResponse
  property_count: 0
  slug: cloudinary-genericresponse
- name: GetTaskStatusResponse
  property_count: 2
  slug: cloudinary-get-task-status-response
- name: ImageToImageRequest
  property_count: 9
  slug: cloudinary-image-to-image-request
- name: ImageToVideoGeneratePayload
  property_count: 11
  slug: cloudinary-image-to-video-generate-payload
- name: ImageToVideoGenerateWrappedResponse
  property_count: 2
  slug: cloudinary-image-to-video-generate-wrapped-response
- name: ImageToVideoPromptCreatePayload
  property_count: 2
  slug: cloudinary-image-to-video-prompt-create-payload
- name: ImageToVideoPromptUpdatePayload
  property_count: 2
  slug: cloudinary-image-to-video-prompt-update-payload
- name: ImageToVideoPromptsWrappedResponse
  property_count: 2
  slug: cloudinary-image-to-video-prompts-wrapped-response
- name: info
  property_count: 48
  slug: cloudinary-info
- name: LiveStreamCreatePayload
  property_count: 5
  slug: cloudinary-live-stream-create-payload
- name: LiveStreamOutputCreatePayload
  property_count: 7
  slug: cloudinary-live-stream-output-create-payload
- name: LiveStreamOutputUpdatePayload
  property_count: 5
  slug: cloudinary-live-stream-output-update-payload
- name: LiveStreamOutputsWrappedResponse
  property_count: 2
  slug: cloudinary-live-stream-outputs-wrapped-response
- name: LiveStreamUpdatePayload
  property_count: 3
  slug: cloudinary-live-stream-update-payload
- name: LiveStreamsWrappedResponse
  property_count: 2
  slug: cloudinary-live-streams-wrapped-response
- name: MessageWrappedResponse
  property_count: 2
  slug: cloudinary-message-wrapped-response
- name: metadata_field
  property_count: 11
  slug: cloudinary-metadata-field
- name: metadata_rule_create
  property_count: 6
  slug: cloudinary-metadata-rule-create
- name: metadata_rule_response
  property_count: 8
  slug: cloudinary-metadata-rule-response
- name: metadata_rule_update
  property_count: 6
  slug: cloudinary-metadata-rule-update
- name: reorder_metadata_fields_request
  property_count: 2
  slug: cloudinary-reorder-metadata-fields-request
- name: search_parameters
  property_count: 7
  slug: cloudinary-search-parameters
- name: search_response
  property_count: 5
  slug: cloudinary-search-response
- name: streaming_profile_create
  property_count: 3
  slug: cloudinary-streaming-profile-create
- name: streaming_profile_update
  property_count: 2
  slug: cloudinary-streaming-profile-update
- name: SystemPoliciesResponse
  property_count: 2
  slug: cloudinary-system-policies-response
- name: SystemRolesAndPoliciesCatalogResponse
  property_count: 1
  slug: cloudinary-system-roles-and-policies-catalog-response
- name: TaskResponse
  property_count: 3
  slug: cloudinary-task-response
- name: transformation_info
  property_count: 7
  slug: cloudinary-transformation-info
- name: update_request
  property_count: 2
  slug: cloudinary-update-request
- name: upload_preset_detail
  property_count: 4
  slug: cloudinary-upload-preset-detail
- name: upload_preset_input
  property_count: 62
  slug: cloudinary-upload-preset-input
- name: upload_response
  property_count: 31
  slug: cloudinary-upload-response
- name: UploadRequest
  property_count: 5
  slug: cloudinary-uploadrequest
- name: UserRequest
  property_count: 5
  slug: cloudinary-user-request
- name: User
  property_count: 21
  slug: cloudinary-user
- name: ValidateCedarPolicyRequest
  property_count: 1
  slug: cloudinary-validate-cedar-policy-request
- name: VideoCanvasAppletContentPayload
  property_count: 7
  slug: cloudinary-video-canvas-applet-content-payload
- name: VideoCanvasAppletDetailsWrappedResponse
  property_count: 2
  slug: cloudinary-video-canvas-applet-details-wrapped-response
- name: VideoCanvasAppletsWrappedResponse
  property_count: 2
  slug: cloudinary-video-canvas-applets-wrapped-response
json_structures:
- name: Cloudinary Structure
  property_count: 0
  slug: cloudinary-structure
jsonld:
- class_count: 120
  name: Cloudinary Context
  property_count: 234
  slug: cloudinary-context
layout: provider
mcp_servers:
- description: Remote MCP server at asset-management.mcp.cloudinary.com over HTTP requiring OAuth.
  name: Cloudinary MCP servers
  slug: cloudinary
modified: '2026-11-17'
name: Cloudinary
nav: Providers
network: true
overview: 'Cloudinary publishes 15 API contracts, indexed on the [APIs.io](https://apis.io/) network as 45 APIs, including Notifications and Webhooks, Access Keys API, AI Video Analysis API, and 42 more. Tagged areas include Asset Management, Digital Asset Management, Image Processing, Image Transformation, and Media.


  The Cloudinary catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Cloudinary''s developer surface includes CLI, authentication, developer portal, documentation, signup flow, pricing, GitHub presence, and 69 more developer resources.'
plans:
- name: Cloudinary Plans Pricing
  plan_count: 8
  slug: cloudinary-plans-pricing
- name: Cloudinary Price Estimates
  plan_count: 0
  slug: cloudinary-price-estimates
random_paper: 2
rate_limits:
- limit_count: 3
  name: Cloudinary Rate Limits
  slug: cloudinary-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Cloudinary — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 5
  slug: cloudinary-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Cloudinary — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: cloudinary-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Cloudinary API Rules
  rule_count: 73
  severity_counts:
    error: 47
    hint: 0
    info: 7
    warn: 19
  slug: cloudinary-rules
scopes:
- name: Cloudinary Scopes
  scope_count: 6
  slug: cloudinary-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: exemplar
  composite: 85.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.73
      facet: regulatory
      mean: 15.1
      score: 53.3
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 76.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 85.64
  coverage:
    artifact_dirs: 49
    catalog_earned: 91.0
    catalog_earned_first_party: 24.0
    catalog_gap: 24.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 45.5
    contract_quality: 75.9
    developer_ergonomics: 85.5
    discoverability: 75.0
    operational_transparency: 69.0
  previous_composite: 85.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 44
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 53.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/cloudinary/cloudinary-2026-06-20T174606.png
security:
- kind: authentication
  name: Cloudinary Authentication
  slug: cloudinary-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Cloudinary Domain Security
  slug: cloudinary-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Cloudinary Trust Center
  slug: cloudinary-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 6
skills:
- name: cloudinary-docs
  slug: cloudinary-docs
- name: cloudinary-next
  slug: cloudinary-next
- name: cloudinary-react
  slug: cloudinary-react
- name: cloudinary-transformations
  slug: cloudinary-transformations
- name: cloudinary-upload
  slug: cloudinary-upload
- name: cloudinary-video
  slug: cloudinary-video
slug: cloudinary
tags:
- Asset Management
- Digital Asset Management
- Image Processing
- Image Transformation
- Media
- Software-as-a-Service
- Video Processing
website: https://cloudinary.com/
---
