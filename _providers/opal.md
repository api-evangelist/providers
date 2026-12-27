---
access_model:
  confidence: medium
  label: Contact sales
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://workwithopal.com/pricing/
  - https://help.workwithopal.com/article/17imdltzi1-opal-api
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 29.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Accounts API from Opal — 4 operation(s) for accounts.
  name: Opal Accounts API
  phrasing_intents:
  - id: ReadPlacementsV0
    intent: List placements on an account
    question: Which placements are associated with a given account?
  - id: CreatePlacementV0
    intent: Create a placement on an account
    question: How do I associate a placement with an account?
  - id: ReadPlacementV0
    intent: Get a placement on an account
    question: What are the details of one placement on an account?
  - id: UpdatePlacementV0
    intent: Update a placement on an account
    question: Can I edit an existing placement on an account?
  - id: DeletePlacementV0
    intent: Delete a placement on an account
    question: How do I remove a placement from an account?
  - id: ReadAccountsV2
    intent: List accounts in a brand
    question: Which accounts belong to a brand?
  - id: ReadAccountV2
    intent: Get an account
    question: What are the details of a specific account?
  phrasing_ops: 7
  slug: opal-accounts-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: '## Activities Overview In Opal, "activities" encompass both things like someone adding an asset to content and also someone sending a chat message. In the user interface, these are called "Chat & Acti'
  name: Opal Activities API
  phrasing_intents:
  - id: ReadActivityTypesV1
    intent: List activity types for an object
    question: What kinds of activities can be recorded on a given object?
  - id: ReadActivitiesV1
    intent: List activities on an object
    question: What has happened on a given object over time?
  - id: CreateActivityV1
    intent: Record an activity on an object
    question: How do I log a moment or piece of content against an object?
  - id: ReadCheckpointV1
    intent: Get the latest checkpoint for a user
    question: What is the latest checkpoint I've reached on an object?
  - id: CreateCheckpointV1
    intent: Create a checkpoint on an object
    question: How do I mark a checkpoint on an object?
  phrasing_ops: 5
  slug: opal-activities-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Annotations API from Opal — 4 operation(s) for annotations.
  name: Opal Annotations API
  phrasing_intents:
  - id: DeleteAnnotationV1
    intent: Delete an annotation
    question: How do I remove an annotation from a snapshot?
  - id: ReadAnnotationsV1
    intent: List annotations on a snapshot
    question: What annotations are on a snapshot?
  - id: CreateAnnotationV1
    intent: Annotate a snapshot
    question: How do I annotate a snapshot?
  - id: DeleteMessageV2
    intent: Delete a message
    question: How do I delete a message?
  - id: CreateMessageV2
    intent: Add a message to an annotation
    question: How do I add a message to an annotation?
  phrasing_ops: 5
  slug: opal-annotations-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Asset Reference Options API from Opal — 1 operation(s) for asset reference options.
  name: Opal Asset Reference Options API
  phrasing_intents:
  - id: CreateAssetReferenceOptionV1
    intent: Create an asset reference option
    question: How do I add a new option to an asset reference?
  - id: DeleteAssetReferenceOptionV1
    intent: Delete an asset reference option
    question: How do I remove an option from an asset reference?
  phrasing_ops: 2
  slug: opal-asset-reference-options-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Asset Reference Usage Rights Options API from Opal — 1 operation(s) for asset reference usage rights options.
  name: Opal Asset Reference Usage Rights Options API
  phrasing_intents:
  - id: ReadAssetReferenceUsageRightOptionsV2
    intent: List usage rights options for asset references
    question: Which usage rights options can I choose when referencing an asset?
  phrasing_ops: 1
  slug: opal-asset-reference-usage-rights-options-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: '## Asset References Overview In Opal, you create `assets` to represent files uploaded to the platform and `asset_references` to surface those assets for use in the Asset Library, Moments, Content, and'
  name: Opal Asset References API
  phrasing_intents:
  - id: CreateAssetReferenceV1
    intent: Create an asset reference
    question: How do I create a reference to an asset?
  - id: ReadAssetReferencesV1
    intent: Get an asset reference
    question: How do I look up an asset reference I created?
  - id: UpdateAssetReferenceV1
    intent: Update an asset reference
    question: How do I change an asset reference's associations?
  - id: DeleteAssetReferenceV1
    intent: Delete an asset reference
    question: How do I delete an asset reference?
  phrasing_ops: 4
  slug: opal-asset-references-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: '## Assets Overview Assets represent images, videos, PDFs, and any other file uploads. Any upload to the Opal platform must start with an `asset`. Some resources like `boards` can be directly related t'
  name: Opal Assets API
  phrasing_intents:
  - id: CreateAssetV2
    intent: Upload a file
    question: How do I upload a file so I can share it?
  - id: GetAssetsV2
    intent: List assets available to me
    question: Which files have I uploaded to Opal?
  - id: GetAssetV2
    intent: Get an asset's metadata
    question: What are the details of one of my uploaded files?
  phrasing_ops: 3
  slug: opal-assets-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: '## Block Connectors Block connectors link blocks to views. A view can contain many blocks via block connectors. A block can also belong to many views via block connectors. In the current platform, blo'
  name: Opal Block Connectors API
  phrasing_intents:
  - id: CreateBlockConnectorV3
    intent: Place a block in a view
    question: How do I put a block into a Loupe view?
  - id: UpdateBlockConnectorV3
    intent: Reposition a block in a category
    question: How do I move a block to a different category?
  - id: DeleteBlockConnectorV3
    intent: Remove a block from a view
    question: How do I take a block out of a view?
  phrasing_ops: 3
  slug: opal-block-connectors-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Block Custom Field Values API from Opal — 2 operation(s) for block custom field values.
  name: Opal Block Custom Field Values API
  phrasing_intents:
  - id: CreateBlockCustomFieldValueV3
    intent: Create a block custom field value
    question: How do I add a custom field value to a block?
  - id: ReadBlockCustomFieldValueV3
    intent: Get a block custom field value
    question: What value is stored in a block custom field?
  - id: UpdateBlockCustomFieldValueV3
    intent: Update a block custom field value
    question: How do I change the value of a block custom field?
  - id: DeleteBlockCustomFieldValueV3
    intent: Delete a block custom field value
    question: How do I remove a custom field value from a block?
  phrasing_ops: 4
  slug: opal-block-custom-field-values-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Block Duplication API from Opal — 2 operation(s) for block duplication.
  name: Opal Block Duplication API
  phrasing_intents:
  - id: CreateBlockDuplicationV3
    intent: Duplicate a block and its associations
    question: How do I duplicate a block and keep its associations?
  - id: GetBlockDuplicationV3
    intent: Get a block duplication
    question: What associations were created when a block was duplicated?
  phrasing_ops: 2
  slug: opal-block-duplication-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Blocks API from Opal — 5 operation(s) for blocks.
  name: Opal Blocks API
  phrasing_intents:
  - id: ReadBlockBFFV1
    intent: Get a block in the workspace BFF
    question: How do I read a single block by ID in the workspace BFF?
  - id: ReadBlocksBFFV1
    intent: List blocks in the workspace BFF
    question: Which blocks exist in my workspace according to the BFF?
  - id: ReadBlockConnectorCandidatesBFFV1
    intent: List a block's connector candidates (BFF)
    question: Which connectors can I pair with a block in the BFF?
  - id: ReadBlocksV3
    intent: List blocks available to me
    question: What blocks can I use in Loupe?
  - id: CreateBlockV3
    intent: Create a block in Loupe
    question: How do I create a new block in Loupe?
  - id: ReadBlockV3
    intent: Get a block by ID in Loupe
    question: How do I read a block by its ID in Loupe?
  - id: UpdateBlockV3
    intent: Update a block in Loupe
    question: How do I update an existing block in Loupe?
  - id: DeleteBlockV3
    intent: Delete a block in Loupe
    question: How do I delete a block in Loupe?
  phrasing_ops: 8
  slug: opal-blocks-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: '## Board Collaborators Overview Board Collaborators allow opal users to add other users as a collaborator on their **private** Boards. This allows the Collaborators to view and edit the Board as if th'
  name: Opal Board Collaborators API
  phrasing_intents:
  - id: ReadBoardCollaboratorsV3
    intent: List collaborators on private boards
    question: Who has access to my private boards?
  - id: CreateBoardCollaboratorV3
    intent: Add a collaborator to a private board
    question: How do I invite someone to edit a private board?
  - id: ReadBoardCollaboratorV3
    intent: Get a board collaborator
    question: What are the details of one board collaborator?
  - id: DeleteBoardCollaboratorV3
    intent: Remove a collaborator from a private board
    question: How do I remove someone from a private board?
  phrasing_ops: 4
  slug: opal-board-collaborators-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Board Columns API from Opal — 2 operation(s) for board columns.
  name: Opal Board Columns API
  phrasing_intents:
  - id: ReadBoardColumnsV3
    intent: List the columns on a board
    question: What columns exist on a board?
  - id: UpdateBoardColumnV3
    intent: Rename or move a board column
    question: How do I rename a column on a board?
  phrasing_ops: 2
  slug: opal-board-columns-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Board Duplication API from Opal — 2 operation(s) for board duplication.
  name: Opal Board Duplication API
  phrasing_intents:
  - id: CreateBoardDuplicationV3
    intent: Duplicate a board
    question: How do I make a copy of an existing board?
  - id: ReadBoardDuplicationV3
    intent: Check a board duplication's status
    question: Has my board duplication finished?
  phrasing_ops: 2
  slug: opal-board-duplication-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: '## Overview - **[Board](#tag/Boards/operation/CreateBoardV3)**: A board is the parent container and encapsulates its Board Objects and Board Object Collections - **[Board Object Collection](#tag/Board'
  name: Opal Board Objects API
  phrasing_intents:
  - id: ReadBoardObjectsV3
    intent: List board objects
    question: What board objects can I see?
  - id: CreateBoardObjectV3
    intent: Create a board object
    question: How do I add a new board object?
  - id: ReadBoardObjectV3
    intent: Get a board object
    question: How do I look up one board object?
  - id: UpdateBoardObjectV3
    intent: Update a board object
    question: How do I edit an existing board object?
  - id: DeleteBoardObjectV3
    intent: Delete a board object
    question: How do I delete a board object?
  phrasing_ops: 5
  slug: opal-board-objects-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Board Standard Columns API from Opal — 1 operation(s) for board standard columns.
  name: Opal Board Standard Columns API
  phrasing_intents:
  - id: ReadBoardStandardColumnsV3
    intent: List standard columns for board tables
    question: Which standard columns can I add to my board tables?
  phrasing_ops: 1
  slug: opal-board-standard-columns-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Board User Settings API from Opal — 1 operation(s) for board user settings.
  name: Opal Board User Settings API
  phrasing_intents:
  - id: ReadBoardUserSettingV3
    intent: Get a board's user settings
    question: What are my personal settings for a board?
  - id: UpdateBoardUserSettingV3
    intent: Update a board's user settings
    question: How do I change my personal settings on a board?
  phrasing_ops: 2
  slug: opal-board-user-settings-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Boards API from Opal — 5 operation(s) for boards.
  name: Opal Boards API
  phrasing_intents:
  - id: ReadBoardsV3
    intent: List boards available to me
    question: Which boards can I see?
  - id: CreateBoardV3
    intent: Create a board
    question: How do I create a new board?
  - id: ReadBoardV3
    intent: Get a board
    question: What are the details of one board?
  - id: UpdateBoardV3
    intent: Update a board
    question: How do I rename or reconfigure a board?
  - id: DeleteBoardV3
    intent: Delete a board
    question: How do I delete a board?
  - id: UpdateBoardUserSettingV3
    intent: Update my settings for a board
    question: How do I change how a board looks to me?
  - id: GetBoardObjectCollectionsV3
    intent: List object collections
    question: What object collections exist?
  - id: CreateBoardObjectCollectionV3
    intent: Create an object collection
    question: How do I create a collection of objects?
  phrasing_ops: 11
  slug: opal-boards-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Brand Settings API from Opal — 2 operation(s) for brand settings.
  name: Opal Brand Settings API
  phrasing_intents:
  - id: ReadBrandSettingsV2
    intent: Get a user's brand settings
    question: What filter settings are applied to my content timelines and stories?
  - id: UpdateBrandSettingV2
    intent: Update a brand setting
    question: How do I change the filter settings on a content timeline?
  phrasing_ops: 2
  slug: opal-brand-settings-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Brands API from Opal — 1 operation(s) for brands.
  name: Opal Brands API
  phrasing_intents:
  - id: ReadBrandsV2
    intent: List brands the user can see
    question: Which brands can I see in my Opal account?
  phrasing_ops: 1
  slug: opal-brands-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Budgets API from Opal — 2 operation(s) for budgets.
  name: Opal Budgets API
  phrasing_intents:
  - id: ReadBudgetV0
    intent: Get a budget for a story
    question: What budget is set on a story?
  - id: CreateBudgetV0
    intent: Create a budget for a story
    question: How do I set a budget on a story?
  - id: DeleteBudgetV0
    intent: Delete a story budget
    question: How do I remove a budget from a story?
  phrasing_ops: 3
  slug: opal-budgets-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: '## Bulk Operations A Bulk Operation represents a number of individual actions to be performed. ### Terms - **``Operation ID``**: A unique string identifier that corresponds to a specific individual op'
  name: Opal Bulk Operations API
  phrasing_intents:
  - id: CreateBulkOperationV3
    intent: Create a bulk operation
    question: How do I start a bulk operation that runs in the background?
  - id: ReadBulkOperationV3
    intent: Get a bulk operation
    question: How do I check the status of a bulk operation?
  phrasing_ops: 2
  slug: opal-bulk-operations-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: '## Overview Categories are in a tree: a given category has zero or more ancestors and zero or more descendants. The tree is built by recursively following `parent_category` relationships. Currently ou'
  name: Opal Categories API
  phrasing_intents:
  - id: CreateCategoryV3
    intent: Create a category
    question: How do I create a new category for organizing content?
  - id: ReadCategoryV3
    intent: Get a category
    question: What are the details of a specific category?
  - id: UpdateCategoryV3
    intent: Update a category
    question: How do I rename or edit an existing category?
  - id: DeleteCategoryV3
    intent: Delete a category
    question: How do I delete a category?
  phrasing_ops: 4
  slug: opal-categories-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Category Types API from Opal — 2 operation(s) for category types.
  name: Opal Category Types API
  phrasing_intents:
  - id: ReadCategoryTypesV3
    intent: List category types
    question: Which category types can I use for tagging?
  - id: CreateCategoryTypeV3
    intent: Create a category type
    question: How do I add a new category type?
  - id: ReadCategoryTypeV3
    intent: Get a category type
    question: What are the details of one category type?
  - id: UpdateCategoryTypeV3
    intent: Update a category type
    question: Can I rename or change a category type?
  - id: DeleteCategoryTypeV3
    intent: Delete a category type
    question: How do I remove a category type?
  phrasing_ops: 5
  slug: opal-category-types-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Channels API from Opal — 1 operation(s) for channels.
  name: Opal Channels API
  phrasing_intents:
  - id: ReadChannelsV3
    intent: List channels available to me
    question: Which channels can I access in Opal?
  phrasing_ops: 1
  slug: opal-channels-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Charts API from Opal — 3 operation(s) for charts.
  name: Opal Charts API
  phrasing_intents:
  - id: CreateChartWithCategoryV3
    intent: Create a chart under a category
    question: How do I create a chart inside a Loupe category?
  - id: CreateChartV3
    intent: Create a chart
    question: How do I create a chart without placing it in a category?
  - id: DeleteChartV3
    intent: Delete a chart
    question: How do I delete a chart by its ID?
  - id: UpdateChartV3
    intent: Update a chart
    question: How do I rename or edit an existing chart?
  phrasing_ops: 4
  slug: opal-charts-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Checkpoints API from Opal — 1 operation(s) for checkpoints.
  name: Opal Checkpoints API
  phrasing_intents:
  - id: ReadCheckpointV1
    intent: Get the latest checkpoint for an entity
    question: What is the latest checkpoint for a user on a given entity?
  - id: CreateCheckpointV1
    intent: Create a checkpoint for an entity
    question: How do I create a checkpoint for a user on an entity?
  phrasing_ops: 2
  slug: opal-checkpoints-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Content API from Opal — 6 operation(s) for content.
  name: Opal Content API
  phrasing_intents:
  - id: ReadContentsV2
    intent: List content (v2)
    question: How do I list all content in my workspace with the v2 API?
  - id: CreateContentV2
    intent: Create content (v2)
    question: How do I create a new piece of content with the v2 API?
  - id: ReadContentV2
    intent: Get one piece of content
    question: Can I fetch a single content item and some of its fields?
  - id: UpdateContentV2
    intent: Update content (v2)
    question: How do I edit an existing content piece with v2?
  - id: DeleteContentV2
    intent: Delete content (v2)
    question: How do I delete a piece of content with the v2 API?
  - id: CreatePostPlacementV2
    intent: Attach content to a placement (v2)
    question: How do I attach content to a placement with v2?
  - id: PutPostPlacementV2
    intent: Move content to a placement (v2)
    question: How do I move content to a different placement with v2?
  - id: DeletePostPlacementV2
    intent: Remove content from a placement (v2)
    question: How do I detach content from a placement with v2?
  phrasing_ops: 11
  slug: opal-content-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Content Schedules API from Opal — 2 operation(s) for content schedules.
  name: Opal Content Schedules API
  phrasing_intents:
  - id: CreateContentScheduleV3
    intent: Schedule content to publish
    question: How do I schedule a piece of content to publish on a date?
  - id: UpdateContentScheduleV3
    intent: Change a scheduled content publish
    question: Can I reschedule content that's already scheduled?
  - id: DeleteContentScheduleV3
    intent: Unschedule content
    question: How do I stop content from publishing by removing its schedule?
  phrasing_ops: 3
  slug: opal-content-schedules-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Custom Field Colors API from Opal — 1 operation(s) for custom field colors.
  name: Opal Custom Field Colors API
  phrasing_intents:
  - id: ReadCustomFieldColorsV3
    intent: List custom field colors
    question: Which custom field colors can I use in Loupe?
  phrasing_ops: 1
  slug: opal-custom-field-colors-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Custom Field Options API from Opal — 1 operation(s) for custom field options.
  name: Opal Custom Field Options API
  phrasing_intents:
  - id: ReadCustomFieldOptionsV3
    intent: List custom field options
    question: What options are available for a custom field?
  phrasing_ops: 1
  slug: opal-custom-field-options-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Custom Field Types API from Opal — 1 operation(s) for custom field types.
  name: Opal Custom Field Types API
  phrasing_intents:
  - id: ReadCustomFieldTypesV3
    intent: List custom field types
    question: What custom field types are available for my data?
  phrasing_ops: 1
  slug: opal-custom-field-types-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: '## Custom Fields Overview Custom Fields let you create custom inputs, the value of which can then be associated with a Moment, and allow your users to track dimensions based on your specific needs. - '
  name: Opal Custom Fields API
  phrasing_intents:
  - id: ReadCustomFieldsV3
    intent: List custom fields
    question: Which custom fields are available to me?
  - id: CreateCustomFieldV3
    intent: Create a custom field
    question: How do I add a custom field to a record type?
  - id: ReadCustomFieldV3
    intent: Get a custom field
    question: What type and settings does a specific custom field have?
  - id: UpdateCustomFieldV3
    intent: Update a custom field
    question: Can I change the type or options of an existing custom field?
  - id: DeleteCustomFieldV3
    intent: Delete a custom field
    question: How do I remove a custom field I no longer need?
  phrasing_ops: 5
  slug: opal-custom-fields-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Delivery Records API from Opal — 1 operation(s) for delivery records.
  name: Opal Delivery Records API
  phrasing_intents:
  - id: UpdateDeliveryRecordV2
    intent: Update a delivery record
    question: How do I mark a delivery record as published by setting its live URL?
  phrasing_ops: 1
  slug: opal-delivery-records-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Experimental API from Opal — 2 operation(s) for experimental.
  name: Opal Experimental API
  phrasing_intents:
  - id: ExperimentalReadPlanBFFV1
    intent: Get an experimental plan
    question: What does an experimental plan contain?
  - id: ExperimentalReadBlockBFFV1
    intent: Get an experimental block
    question: What does an experimental block contain?
  phrasing_ops: 2
  slug: opal-experimental-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Filter Sets API from Opal — 2 operation(s) for filter sets.
  name: Opal Filter Sets API
  phrasing_intents:
  - id: CreateFilterSetV3
    intent: Create a filter set
    question: How do I save a reusable filter for my logs?
  - id: UpdateFilterSetV3
    intent: Update a filter set
    question: How do I change the filter expression in an existing filter set?
  - id: DeleteFilterSetV3
    intent: Delete a filter set
    question: How do I remove a filter set I no longer use?
  phrasing_ops: 3
  slug: opal-filter-sets-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Gem Chats API from Opal — 2 operation(s) for gem chats.
  name: Opal Gem Chats API
  phrasing_intents:
  - id: CreateGemChatV3
    intent: Create a gem chat
    question: How do I start a new gem chat?
  - id: ReadGemChatsV3
    intent: List my gem chats
    question: Which gem chats have I created?
  - id: DeleteGemChatV3
    intent: Delete a gem chat
    question: Can I delete a gem chat I no longer need?
  phrasing_ops: 3
  slug: opal-gem-chats-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Gem Files API from Opal — 2 operation(s) for gem files.
  name: Opal Gem Files API
  phrasing_intents:
  - id: CreateGemFileV3
    intent: Create a generated file
    question: How do I upload a generated file to a workspace?
  - id: DownloadGemFileV3
    intent: Download a generated file
    question: How do I download a generated file from a conversation?
  phrasing_ops: 2
  slug: opal-gem-files-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The In Market API from Opal — 1 operation(s) for in market.
  name: Opal In Market API
  phrasing_intents:
  - id: ReadInMarketBFFV1
    intent: Get the in-market calendar view
    question: Which content is live or scheduled in my workspace right now?
  phrasing_ops: 1
  slug: opal-in-market-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Key Dates API from Opal — 2 operation(s) for key dates.
  name: Opal Key Dates API
  phrasing_intents:
  - id: CreateKeyDateV3
    intent: Add a key date to a Loupe project
    question: How do I add a key date to a Loupe project?
  - id: UpdateKeyDateV3
    intent: Update an existing key date
    question: How do I change the date or description of an existing key date?
  - id: DeleteKeyDateV3
    intent: Delete a key date
    question: How do I remove a key date from a project?
  phrasing_ops: 3
  slug: opal-key-dates-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Label Sets API from Opal — 1 operation(s) for label sets.
  name: Opal Label Sets API
  phrasing_intents:
  - id: ReadLabelSetsV2
    intent: List label sets
    question: Which label sets can I use to tag my resources?
  phrasing_ops: 1
  slug: opal-label-sets-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: '## Labels Overview In Opal, Labels are a useful way of categorizing resources to be filtered or grouped. ### Label Inheritance Labels follow StoryFirst inheritance rules. This means that **Content** i'
  name: Opal Labels API
  phrasing_intents:
  - id: ReadLabelsV2
    intent: List labels in a workspace
    question: What labels are set up in a brand's workspace?
  - id: CreateLabelV2
    intent: Create a label
    question: How do I add a new label to a brand?
  - id: UpdateLabelV2
    intent: Update a label
    question: How do I rename or edit an existing label?
  - id: DeleteLabelV2
    intent: Delete a label (admin only)
    question: Can an admin delete a label?
  phrasing_ops: 4
  slug: opal-labels-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Messages API from Opal — 2 operation(s) for messages.
  name: Opal Messages API
  phrasing_intents:
  - id: DeleteMessageV2
    intent: Delete a message
    question: How do I delete a message from a conversation?
  - id: CreateMessageV2
    intent: Message an annotation
    question: How do I send a message to an annotation?
  phrasing_ops: 2
  slug: opal-messages-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Moment Assignees API from Opal — 2 operation(s) for moment assignees.
  name: Opal Moment Assignees API
  phrasing_intents:
  - id: ReadMomentAssigneesV3
    intent: List moment assignees
    question: Who is assigned to moments in my team?
  - id: CreateMomentAssigneeV3
    intent: Create a moment assignee
    question: How do I add a new assignee to moments?
  - id: DeleteMomentAssigneeV3
    intent: Delete a moment assignee
    question: How do I remove an assignee from moments?
  phrasing_ops: 3
  slug: opal-moment-assignees-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Moment Custom Fields API from Opal — 2 operation(s) for moment custom fields.
  name: Opal Moment Custom Fields API
  phrasing_intents:
  - id: ReadMomentCustomFieldsV3
    intent: List custom fields on a moment
    question: What custom fields are available on a moment?
  - id: CreateMomentCustomFieldV3
    intent: Add a custom field to a moment
    question: How do I add a custom field to a moment?
  - id: UpdateMomentCustomFieldV3
    intent: Update a custom field on a moment
    question: Can I edit an existing custom field on a moment?
  phrasing_ops: 3
  slug: opal-moment-custom-fields-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Moment Duplication API from Opal — 2 operation(s) for moment duplication.
  name: Opal Moment Duplication API
  phrasing_intents:
  - id: CreateMomentDuplicationV3
    intent: Duplicate a moment
    question: How do I duplicate a moment so it can be edited separately?
  - id: ReadMomentDuplicationV3
    intent: Check a moment duplication
    question: Has my moment duplication finished?
  phrasing_ops: 2
  slug: opal-moment-duplication-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Moment Schedules API from Opal — 2 operation(s) for moment schedules.
  name: Opal Moment Schedules API
  phrasing_intents:
  - id: CreateMomentScheduleV3
    intent: Create a moment schedule
    question: How do I schedule a recurring moment for a user?
  - id: DeleteMomentScheduleV3
    intent: Delete a moment schedule
    question: How do I stop a scheduled moment by its ID?
  - id: UpdateMomentScheduleV3
    intent: Update a moment schedule
    question: How do I change the start time of an existing moment schedule?
  phrasing_ops: 3
  slug: opal-moment-schedules-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Moments API from Opal — 6 operation(s) for moments.
  name: Opal Moments API
  phrasing_intents:
  - id: MomentsAddToBoardsBFFV1
    intent: Add moments to boards (BFF v1)
    question: How do I add several moments to multiple boards at once?
  - id: MomentsAddToPlanBFFV1
    intent: Add moments to a plan (BFF v1)
    question: How do I add multiple moments to a plan in one call?
  - id: ReadMomentsV2
    intent: List moments (v2)
    question: What moments are available to me on the v2 API?
  - id: CreateMomentV2
    intent: Create a moment (v2)
    question: How do I create a new public or private moment with the v2 API?
  - id: ReadMomentV2
    intent: Get a moment (v2)
    question: What are the details of one moment on the v2 API?
  - id: UpdateMomentV2
    intent: Update a moment (v2)
    question: How do I edit an existing moment with the v2 API?
  - id: DeleteMomentV2
    intent: Delete a moment (v2)
    question: How do I delete a moment with the v2 API?
  - id: ReadMomentsV3
    intent: List moments (v3)
    question: What moments are available to me on the v3 API?
  phrasing_ops: 12
  slug: opal-moments-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: '## Onboarding Overview Unlike many other Opal endpoints, the Onboarding endpoints are only accessible via a special OAuth scope that is not currently offered to Opal customers (i.e. it is internal-use'
  name: Opal Onboarding API
  phrasing_intents:
  - id: CreateTrialInviteV3
    intent: Request a trial invite
    question: How do I get a one-time link to start a trial?
  - id: GetTrialInviteV3
    intent: Check whether a trial invite was created
    question: Has the trial invite I requested been created yet?
  - id: AcceptTrialInviteV3
    intent: Accept a trial invite and start a trial
    question: How do I accept a trial invite and start a trial?
  phrasing_ops: 3
  slug: opal-onboarding-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Phase Items API from Opal — 2 operation(s) for phase items.
  name: Opal Phase Items API
  phrasing_intents:
  - id: ReadPhaseItemsV2
    intent: List phase items
    question: Which phase items are available to me?
  - id: UpdatePhaseItemV2
    intent: Update a phase item
    question: How do I update a phase item?
  phrasing_ops: 2
  slug: opal-phase-items-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Planning Status API from Opal — 1 operation(s) for planning status.
  name: Opal Planning Status API
  phrasing_intents:
  - id: ReadPlanningStatusesV3
    intent: List planning statuses
    question: What planning statuses are configured in my workspace?
  phrasing_ops: 1
  slug: opal-planning-status-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Plans API from Opal — 1 operation(s) for plans.
  name: Opal Plans API
  phrasing_intents:
  - id: ReadPlansBFFV1
    intent: List plans in a workspace
    question: Which plans exist in my workspace?
  phrasing_ops: 1
  slug: opal-plans-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Post Types API from Opal — 1 operation(s) for post types.
  name: Opal Post Types API
  phrasing_intents:
  - id: ReadPostTYpesV2
    intent: List post types
    question: What post types are available for blog posts?
  phrasing_ops: 1
  slug: opal-post-types-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: Workspace brand presentation themes
  name: Opal Presentation Themes API
  phrasing_intents:
  - id: ReadPresentationThemesV3
    intent: Get presentation themes for workspaces
    question: What presentation themes are available for my workspaces?
  phrasing_ops: 1
  slug: opal-presentation-themes-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Privacy API from Opal — 1 operation(s) for privacy.
  name: Opal Privacy API
  phrasing_intents:
  - id: CreateMemberV2
    intent: Request membership in a privacy group
    question: How do I ask to join a privacy group?
  phrasing_ops: 1
  slug: opal-privacy-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Reactions API from Opal — 3 operation(s) for reactions.
  name: Opal Reactions API
  phrasing_intents:
  - id: CreateReactionV2
    intent: React to an activity with an emoji
    question: How do I react to a chat message with an emoji?
  - id: DeleteReactionV2
    intent: Remove an emoji reaction
    question: How do I take back an emoji reaction I added?
  - id: ReadReactionTypesV2
    intent: List the emoji reactions available
    question: Which emoji reactions can I use on activities?
  phrasing_ops: 3
  slug: opal-reactions-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: '## Overview ### Client libraries and document formats Rich Text Document endpoints can accept documents in arbitrary formats. The `client_library` attribute identifies the framework or library that ge'
  name: Opal Rich Text Documents API
  phrasing_intents:
  - id: ReadRichTextDocumentsV3
    intent: List rich text documents
    question: Which rich text documents can I edit?
  - id: CreateRichTextDocumentV3
    intent: Create a rich text document
    question: How do I create a new rich text document?
  - id: ReadRichTextDocumentV3
    intent: Get a rich text document
    question: How do I read a rich text document?
  - id: UpdateRichTextDocumentV3
    intent: Update a rich text document
    question: How do I edit a rich text document?
  - id: DeleteRichTextDocumentV3
    intent: Delete a rich text document
    question: How do I delete a rich text document?
  - id: DuplicateRichTextDocumentV3
    intent: Duplicate a rich text document
    question: How do I copy a rich text document?
  - id: GetCollaborationTokenV3
    intent: Get a collaboration token for a rich text document
    question: How do I get a collaboration token to share a rich text document?
  phrasing_ops: 7
  slug: opal-rich-text-documents-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Rich Texts API from Opal — 2 operation(s) for rich texts.
  name: Opal Rich Texts API
  phrasing_intents:
  - id: ReadRichTextV1
    intent: Get the latest rich text for an entity
    question: What is the current rich text stored for a given entity?
  - id: CreateRichTextV1
    intent: Create rich text for an entity
    question: How do I save rich text for an entity?
  phrasing_ops: 2
  slug: opal-rich-texts-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Search API from Opal — 1 operation(s) for search.
  name: Opal Search API
  phrasing_intents:
  - id: ReadSearchesV1
    intent: Search entities by brand
    question: How do I search a brand's entities by keyword?
  phrasing_ops: 1
  slug: opal-search-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Services API from Opal — 1 operation(s) for services.
  name: Opal Services API
  phrasing_intents:
  - id: ReadServicesV2
    intent: List services
    question: Which services are available in Opal?
  phrasing_ops: 1
  slug: opal-services-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Smart Blocks API from Opal — 2 operation(s) for smart blocks.
  name: Opal Smart Blocks API
  phrasing_intents:
  - id: ReadSmartBlocksBFFV1
    intent: List smart blocks in a workspace
    question: How do I list the smart blocks in my workspace?
  - id: ReadSmartCategorySmartBlocksBFFV1
    intent: List blocks in a saved swimlane
    question: How do I list the blocks in a saved Smart Swimlane?
  phrasing_ops: 2
  slug: opal-smart-blocks-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: '## Stamps Overview In Opal, a Stamp acts as a pre-configured template for creating `moment`s or `content`. The `stamp_type` attribute specifies if the stamp is intended for moments or content. ### Typ'
  name: Opal Stamps API
  phrasing_intents:
  - id: ReadStampsV2
    intent: List stamps in a workspace
    question: Which stamps are in my workspace?
  phrasing_ops: 1
  slug: opal-stamps-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Stories API from Opal — 6 operation(s) for stories.
  name: Opal Stories API
  phrasing_intents:
  - id: ReadBudgetV0
    intent: Get a story's budget
    question: How do I see the budget attached to a story?
  - id: CreateBudgetV0
    intent: Create a budget for a story
    question: How do I budget a story before it starts?
  - id: DeleteBudgetV0
    intent: Delete a story budget
    question: How do I remove a budget from a story?
  - id: ReadStoryV2
    intent: Get a story (v2)
    question: How do I fetch a story by its ID using the v2 API?
  - id: UpdateStoryV2
    intent: Update a story (v2)
    question: How do I edit a story's details with the v2 API?
  - id: ReadStoriesV2
    intent: List stories (v2)
    question: How do I list all stories with the v2 API?
  - id: CreateStoryV2
    intent: Create a story (v2)
    question: How do I create a story with the v2 API?
  - id: GetStoryV3
    intent: Get a story (v3)
    question: How do I fetch a story by UUID with the v3 API?
  phrasing_ops: 10
  slug: opal-stories-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Stories V1 API from Opal — 1 operation(s) for stories v1.
  name: Opal Stories V1 API
  phrasing_intents:
  - id: CreateStoryV1
    intent: Create a Moments story
    question: How do I create a new Moments story?
  - id: UpdateStoryV1
    intent: Update a Moments story
    question: How do I edit an existing Moments story?
  phrasing_ops: 2
  slug: opal-stories-v1-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The URL Previews API from Opal — 1 operation(s) for url previews.
  name: Opal URL Previews API
  phrasing_intents:
  - id: CreateUrlPreviewV1
    intent: Create a URL preview for a post
    question: How do I generate a preview card for a link on a post?
  phrasing_ops: 1
  slug: opal-url-previews-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Url Uploads API from Opal — 2 operation(s) for url uploads.
  name: Opal Url Uploads API
  phrasing_intents:
  - id: GetUrlUploadV2
    intent: Get a URL upload
    question: How do I check the status of a URL upload?
  - id: CreateUrlUploadV2
    intent: Upload a file from a URL
    question: How do I create an asset from a file at a URL?
  - id: ReadUrlUploadsV2
    intent: List URL uploads
    question: Which files have I uploaded URLs for?
  phrasing_ops: 3
  slug: opal-url-uploads-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The User Domain Views API from Opal — 1 operation(s) for user domain views.
  name: Opal User Domain Views API
  phrasing_intents:
  - id: CreateUserDomainViewV2
    intent: Record when a user last viewed a domain
    question: How do I mark a domain as viewed for the current user?
  phrasing_ops: 1
  slug: opal-user-domain-views-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The User Groups API from Opal — 5 operation(s) for user groups.
  name: Opal User Groups API
  phrasing_intents:
  - id: ReadUserGroupsV3
    intent: List user groups I can access
    question: Which user groups can I see?
  - id: CreateUserGroupV3
    intent: Create a user group
    question: How do I create a user group?
  - id: ReadUserGroupV3
    intent: Get a user group
    question: What are the details of one user group?
  - id: UpdateUserGroupV3
    intent: Update a user group
    question: Can I rename or change a user group?
  - id: DeleteUserGroupV3
    intent: Delete a user group
    question: How do I delete a user group?
  - id: DeleteUserGroupMembersV3
    intent: Remove a user from all groups
    question: Can I remove a user from every group at once?
  - id: UserGroupIntersectionsByMemberV3
    intent: Find groups intersecting users and groups
    question: Which groups contain a given user or group?
  - id: UserGroupIntersectionsByGroupV3
    intent: Find groups intersecting a user group
    question: Which user groups share members with a particular group?
  phrasing_ops: 8
  slug: opal-user-groups-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Users API from Opal — 6 operation(s) for users.
  name: Opal Users API
  phrasing_intents:
  - id: ReadUserV2
    intent: Get a user by ID (v2)
    question: How do I look up a user's profile by ID with the v2 API?
  - id: UpdateUserV2
    intent: Update a user (v2)
    question: How do I change a user's details with the v2 API?
  - id: ReadMeV2
    intent: Get the authenticated user (v2)
    question: How do I see my own user profile with the v2 API?
  - id: UpdateMomentsSettingV2
    intent: Update my Moments setting (v2)
    question: How do I change my Moments setting with the v2 API?
  - id: ReadUsersV2
    intent: List users in my Opal (v2)
    question: How do I list all users in my Opal with the v2 API?
  - id: ReadUsersV3
    intent: List users available to me (v3)
    question: How do I list users available to my account with the v3 API?
  - id: ReadUserV3
    intent: Get a user's info (v3)
    question: How do I get a specific user's information with the v3 API?
  phrasing_ops: 7
  slug: opal-users-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The View Colors API from Opal — 1 operation(s) for view colors.
  name: Opal View Colors API
  phrasing_intents:
  - id: CreateViewColorV3
    intent: Create a view color
    question: How do I define a new color for a view?
  phrasing_ops: 1
  slug: opal-view-colors-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The View Columns API from Opal — 2 operation(s) for view columns.
  name: Opal View Columns API
  phrasing_intents:
  - id: ReadViewColumnsV3
    intent: List the columns of a plan table view
    question: Which columns are shown in a plan table view?
  - id: CreateViewColumnV3
    intent: Add a column to a plan table view
    question: How do I add a standard or custom field column to a plan table view?
  - id: UpdateViewColumnV3
    intent: Reorder a column in a plan table view
    question: How do I change the order of columns in a plan table view?
  - id: DeleteViewColumnV3
    intent: Remove a column from a plan table view
    question: How do I hide a column from a plan table view?
  phrasing_ops: 4
  slug: opal-view-columns-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The View Standard Columns API from Opal — 1 operation(s) for view standard columns.
  name: Opal View Standard Columns API
  phrasing_intents:
  - id: ReadViewStandardColumnsV3
    intent: List standard columns for plan table views
    question: Which standard columns can I use in a plan table view?
  phrasing_ops: 1
  slug: opal-view-standard-columns-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Views API from Opal — 3 operation(s) for views.
  name: Opal Views API
  phrasing_intents:
  - id: ReadViewsV3
    intent: List views in a workspace
    question: Which views are available to me in a workspace?
  - id: CreateViewV3
    intent: Create a view
    question: How do I create a new view?
  - id: ReadViewV3
    intent: Get a view
    question: How do I look up one view by ID?
  - id: UpdateViewV3
    intent: Update a view
    question: How do I rename or change a view?
  - id: DeleteViewV3
    intent: Delete a view
    question: How do I delete a view?
  - id: DeleteViewBlocksRelationshipV3
    intent: Remove blocks from a view
    question: How do I take blocks out of a view without deleting the blocks?
  phrasing_ops: 6
  slug: opal-views-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Workflow Assignments API from Opal — 2 operation(s) for workflow assignments.
  name: Opal Workflow Assignments API
  phrasing_intents:
  - id: ReadWorkflowAssignmentV3
    intent: Get a workflow assignment
    question: What is assigned to a particular user in a workflow?
  - id: UpdateWorkflowAssignmentV3
    intent: Update a workflow assignment
    question: Can I change who a workflow assignment is assigned to?
  - id: DeleteWorkflowAssignmentV3
    intent: Delete a workflow assignment
    question: How do I remove a workflow assignment?
  - id: ReadAssignmentsV3
    intent: List workflow assignments
    question: Which workflow assignments are assigned to a given user?
  - id: CreateWorkflowAssignmentV3
    intent: Assign a workflow to a user
    question: How do I assign a workflow to a user?
  phrasing_ops: 5
  slug: opal-workflow-assignments-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Workflow Contexts API from Opal — 1 operation(s) for workflow contexts.
  name: Opal Workflow Contexts API
  phrasing_intents:
  - id: CreateContextV3
    intent: Create a workflow context
    question: How do I attach a workflow to a specific moment or block?
  phrasing_ops: 1
  slug: opal-workflow-contexts-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Workflow Responses API from Opal — 2 operation(s) for workflow responses.
  name: Opal Workflow Responses API
  phrasing_intents:
  - id: CreateWorkflowResponseV3
    intent: Respond to a workflow assignment
    question: How do I submit a response to a workflow assignment?
  - id: ReadWorkflowResponseV3
    intent: Get a workflow response
    question: What did I submit in a workflow response?
  phrasing_ops: 2
  slug: opal-workflow-responses-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Workflow Stages API from Opal — 2 operation(s) for workflow stages.
  name: Opal Workflow Stages API
  phrasing_intents:
  - id: CreateWorkflowStageV3
    intent: Create a workflow stage
    question: How do I add a new stage to a workflow?
  - id: ReadWorkflowStageV3
    intent: Get a workflow stage
    question: What are the details of one workflow stage?
  - id: UpdateWorkflowStageV3
    intent: Update a workflow stage
    question: How do I rename or reorder a workflow stage?
  - id: DeleteWorkflowStageV3
    intent: Delete a workflow stage
    question: How do I remove a stage from a workflow?
  phrasing_ops: 4
  slug: opal-workflow-stages-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: '## Workflows Overview In Opal, a workflow is an arrangement of tasks and approvals required to progress through the lifecycle of a StoryFirst resource. **Historical Note:** *The v2 Workflows API will '
  name: Opal Workflows API
  phrasing_intents:
  - id: CreateContextV2
    intent: Create a workflow context
    question: How do I attach a workflow to a StoryFirst resource like a moment?
  - id: ReadWorkflowsV2
    intent: List workflows
    question: Which workflows have been created in Opal?
  - id: CreateWorkflowsV2
    intent: Create a workflow
    question: How do I create a workflow without a context?
  - id: ReadWorkflowV2
    intent: Get a workflow
    question: What stages and assignments does a workflow have?
  - id: RewindWorkflowV2
    intent: Rewind a workflow to a stage
    question: Can I send a workflow back to an earlier stage?
  - id: DuplicateWorkflowV2
    intent: Duplicate a workflow
    question: Can I copy a workflow with its stages and assignments?
  - id: CreateStageV2
    intent: Create a workflow stage
    question: How do I add a new stage to a workflow?
  - id: ReadStageV2
    intent: Get a workflow stage
    question: What are the details of one stage in a workflow?
  phrasing_ops: 21
  slug: opal-workflows-api
- baseURL: https://login.ouropal.com
  baseurl_source: declared
  description: The Workspaces API from Opal — 3 operation(s) for workspaces.
  name: Opal Workspaces API
  phrasing_intents:
  - id: ReadWorkspacesV3
    intent: List workspaces available to me
    question: Which workspaces can I access?
  - id: ReadWorkspaceV3
    intent: Get one of my workspaces
    question: How do I look up a single workspace by ID?
  - id: GetWorkspaceDefaultsV3
    intent: Get a workspace defaults resource
    question: What are the default settings for a workspace?
  - id: UpdateWorkspaceDefaultsV3
    intent: Update a workspace defaults resource
    question: How do I change the default settings of a workspace?
  phrasing_ops: 4
  slug: opal-workspaces-api
artifact_total: 94
collections:
- collection_type: open
  name: Asgard BFF API
  slug: open-opal-asgard-bff
- collection_type: open
  name: Opal API
  slug: open-opal-v2
- collection_type: open
  name: Opal API (⚠️  WIP)
  slug: open-opal-v3
common:
- group: other
  href: https://artifacts.apis.io/opal/capabilities/opal-capability-edges.yml
  title: Opal Business Capability Map
  type: CapabilityMap
  url: capabilities/opal-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/opal/overlays/opal-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/opal-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/opal/overlays/opal-v3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/opal-v3-overlay.yaml
- group: other
  href: https://artifacts.apis.io/opal/overlays/opal-asgard-bff-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/opal-asgard-bff-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/opal/scopes/opal-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/opal-scopes.yml
- group: auth
  href: https://artifacts.apis.io/opal/authentication/opal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opal-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.workwithopal.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://login.ouropal.com/api/documentation
- group: docs
  title: ''
  type: Documentation
  url: https://login.ouropal.com/api/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://login.ouropal.com/api/documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://help.workwithopal.com/article/17imdltzi1-opal-api
- group: operate
  title: ''
  type: Support
  url: https://help.workwithopal.com/
- group: company
  title: ''
  type: Blog
  url: https://workwithopal.com/about/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://workwithopal.com/feed/
- group: start
  title: ''
  type: Login
  url: https://login.ouropal.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.workwithopal.com/article/42ysdzfa2y-change-log
- group: operate
  href: https://artifacts.apis.io/opal/changelog/opal-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/opal-changelog.yml
- group: design
  href: https://artifacts.apis.io/opal/lifecycle/opal-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/opal-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/opal/lifecycle/opal-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/opal-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/opal/conventions/opal-conventions.yml
  title: ''
  type: Conventions
  url: conventions/opal-conventions.yml
- group: design
  href: https://artifacts.apis.io/opal/errors/opal-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/opal-problem-types.yml
- group: design
  href: https://artifacts.apis.io/opal/data-model/opal-data-model.yml
  title: ''
  type: DataModel
  url: data-model/opal-data-model.yml
- group: design
  href: https://artifacts.apis.io/opal/conformance/opal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opal-conformance.yml
- group: agent
  href: https://artifacts.apis.io/opal/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/opal/llms/opal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opal-llms.txt
- group: operate
  href: https://artifacts.apis.io/opal/rate-limits/opal-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/opal-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/opal/plans/opal-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opal-plans-pricing.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://workwithopal.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://workwithopal.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://workwithopal.com/privacy-policy/
- group: commercial
  title: ''
  type: License
  url: https://workwithopal.com/api-license/
- group: auth
  href: https://artifacts.apis.io/opal/security/opal-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/opal-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://workwithopal.com/security/
- group: auth
  href: https://artifacts.apis.io/opal/security/opal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opal-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/opal/terms/opal-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/opal-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/opal/privacy/opal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/opal-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/opal/compliance/opal-compliance.yml
  title: ''
  type: Attestations
  url: compliance/opal-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/opal/data-license/opal-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/opal-data-license.yml
created: '2026-07-17'
description: 'Opal is a marketing planning and content calendar platform that gives marketing teams a single visual workspace to plan campaigns, build editorial and content calendars, manage creative workflows and approvals, and connect strategy to execution across channels and markets. It is used by enterprise brands such as Target, Starbucks, GM, and SAP, and pairs a unified planning calendar with a "Gem" AI co-pilot plus prebuilt integrations to Slack, Jira, Asana, Wrike, Workfront, Sprinklr, Khoros, Frame.io, Sprout Social, Formstack and Zapier. Opal does ship a real REST API: three OpenAPI 3.0 definitions — v2, v3 and an internal-facing Asgard BFF service — are served publicly from login.ouropal.com and cover stories, moments, content, boards, board objects, assets, asset references, labels, stamps, workflows, custom fields, presentations, rich-text documents and Gem chats. The v2 and v3 surfaces are JSON:API-compliant and authenticate with OAuth 2.0 authorization code (plus a client-credentials
  onboarding flow and a deprecated Session-Token header). The documentation is public, but API credentials are gated: Opal states access requires an active account or an NDA plus approval from Opal leadership, and OAuth client registration is a manual process handled by its integrations team.'
finops:
- has_sources: true
  method: derived
  name: Opal Finops
  primary_unit: ''
  service_category: ''
  slug: opal-finops
  template: true
image: https://workwithopal.com/wp-content/uploads/2022/09/opal_logo.png
layout: provider
modified: '2026-08-13'
name: Opal
nav: Providers
network: true
overview: 'Opal publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 79 APIs, including Accounts API, Activities API, Annotations API, and 76 more. Tagged areas include Company, Consumer, Marketing, Content Planning, and Marketing Calendar.


  The Opal catalog on APIs.io includes 1 Spectral governance ruleset.


  Opal''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, changelog, and 31 more developer resources.'
plans:
- name: Opal Plans Pricing
  plan_count: 0
  slug: opal-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Opal Rate Limits
  slug: opal-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Opal API Rules
  rule_count: 57
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 14
  slug: opal-rules
scopes:
- name: Opal Scopes
  scope_count: 2
  slug: opal-scopes
  summary_line: 2 scopes · authorizationCode/clientCredentials
score:
  band: developing
  composite: 53.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 15.1
      score: 33.7
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 50.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.88
  coverage:
    artifact_dirs: 36
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 54.3
    developer_ergonomics: 57.6
    discoverability: 78.6
    operational_transparency: 21.4
  previous_composite: 53.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 79
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/opal/opal-2026-08-07T190443.png
security:
- kind: authentication
  name: Opal Authentication
  slug: opal-authentication
  summary_line: apiKey/oauth2 · 4 schemes
- kind: domain-security
  name: Opal Domain Security
  slug: opal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Opal Trust Center
  slug: opal-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 4
skills:
- name: opal-manage-content-and-placements
  slug: opal-manage-content-and-placements
  url: https://artifacts.apis.io/opal/skills/opal-manage-content-and-placements.md
- name: opal-plan-a-campaign
  slug: opal-plan-a-campaign
  url: https://artifacts.apis.io/opal/skills/opal-plan-a-campaign.md
- name: opal-run-an-approval-workflow
  slug: opal-run-an-approval-workflow
  url: https://artifacts.apis.io/opal/skills/opal-run-an-approval-workflow.md
- name: opal-upload-and-reference-assets
  slug: opal-upload-and-reference-assets
  url: https://artifacts.apis.io/opal/skills/opal-upload-and-reference-assets.md
slug: opal
tags:
- Company
- Consumer
- Marketing
- Content Planning
- Marketing Calendar
- Campaign Management
- Collaboration
- Software-as-a-Service
- Content Marketing
- Editorial Calendar
- Workflows
- Approvals
- Digital Asset Management
- JSON:API
- OAuth
- OpenAPI
- Authentication
website: https://www.workwithopal.com
---
