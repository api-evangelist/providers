---
access_model:
  confidence: high
  label: Contact sales for a quote
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://www.bynder.com/en/pricing/
  - plans/bynder-plans-pricing.yml
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: templated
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 68
  human_in_the_loop: 0
  name: Bynder Agentic Access
  operation_count: 156
  slug: bynder-agentic-access
  summary_line: 156 operations · 68 acting
api_count: 45
apis:
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Access rights API from Bynder — 1 operation(s) for access rights.
  name: Bynder Access rights API
  phrasing_intents:
  - id: DeleteMetapropertyAccess
    intent: Revoke access to a metaproperty
    question: How do I stop users seeing a metaproperty?
  - id: RetrieveMetapropertyAccess
    intent: Get who can access a metaproperty
    question: Who currently has access to a metaproperty?
  - id: CreateMetapropertyAccess
    intent: Set who can access a metaproperty
    question: How do I grant principals access to a metaproperty?
  phrasing_ops: 3
  slug: bynder-access-rights-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Account API from Bynder — 2 operation(s) for account.
  name: Bynder Account API
  phrasing_intents:
  - id: getApiV4Account
    intent: Get my account details
    question: What are the details of my Bynder account?
  - id: getApiV4AccountDerivatives
    intent: List the image derivatives my account uses
    question: Which image derivatives does my account create automatically?
  phrasing_ops: 2
  slug: bynder-account-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: These calls allow you to keep track of assets being exported from Bynder and imported into a third party application. In order to get started or find an existing integration id you should check out th
  name: Bynder Asset Usage API
  phrasing_intents:
  - id: deleteApiMediaUsage
    intent: Delete an asset usage record
    question: Can I remove a usage record for an asset?
  - id: getApiMediaUsage
    intent: Look up where an asset was used
    question: Which integrations used a particular asset?
  - id: postApiMediaUsage
    intent: Record an asset being used
    question: How do I log that an asset was exported to a third-party app?
  phrasing_ops: 3
  slug: bynder-asset-usage-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: This alternative API call allows you to sync all your usage from a single integration. * A usage will be created when there is no existing usage on the specified asset * A usage will be updated when a
  name: Bynder Asset Usage Sync API
  phrasing_intents:
  - id: postApiMediaUsageSync
    intent: Sync asset usage from an integration
    question: How do I sync asset usage from a third-party integration?
  phrasing_ops: 1
  slug: bynder-asset-usage-sync-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: These endpoints return information related to the specific event. You can enrich these events with specific data about the asset or the user by making use of the [Analytics Reporting tool](#reference/
  name: Bynder Asset Usage V1 API
  phrasing_intents:
  - id: getV7AnalyticsApiV1AssetArchive
    intent: List archive events for assets
    question: Which assets were archived in a given date range?
  - id: getV7AnalyticsApiV1AssetCreate
    intent: List asset creation events
    question: Which assets were uploaded in a date range?
  - id: getV7AnalyticsApiV1AssetDownload
    intent: List asset download events
    question: Which assets were downloaded in a date range?
  - id: getV7AnalyticsApiV1AssetRemove
    intent: List removed asset events
    question: Which assets were removed in a date range?
  - id: getV7AnalyticsApiV1AssetV2Download
    intent: List download events since November 2023
    question: Can I get download events from November 2023 onwards?
  - id: getV7AnalyticsApiV1AssetView
    intent: List asset view events (deprecated)
    question: Can I still get asset view events with the older endpoint?
  - id: getV7AnalyticsApiV1AssetByAssetId
    intent: List all events for one asset
    question: What happened to a specific asset over time?
  phrasing_ops: 7
  slug: bynder-asset-usage-v1-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: These endpoints return information related to the specific event. You can enrich these events with specific data about the asset or the user by making use of the [Analytics Reporting tool](#reference/
  name: Bynder Asset Usage V2 API
  phrasing_intents:
  - id: getV7AnalyticsApiV2AssetArchives
    intent: List asset archive events
    question: Which assets were archived in a given date range?
  - id: getV7AnalyticsApiV2AssetCreations
    intent: List asset creation events
    question: Who uploaded new assets and when?
  - id: getV7AnalyticsApiV2AssetDeletions
    intent: List asset deletion events
    question: Which assets were deleted in a given period?
  - id: getV7AnalyticsApiV2AssetDownloads
    intent: List asset download events
    question: Which assets were downloaded and by whom?
  - id: getV7AnalyticsApiV2AssetRemoves
    intent: List asset remove-from-collection events
    question: Which assets were removed from collections?
  - id: getV7AnalyticsApiV2AssetViews
    intent: List asset view events
    question: Which assets were viewed and when?
  phrasing_ops: 6
  slug: bynder-asset-usage-v2-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: When using the Authorization Code grant, redirect the user to the [Authorize application](#reference/oauth-2.0/authorize-endpoint/authorize-application) endpoint. After the user is authenticated and a
  name: Bynder Authorize endpoint API
  phrasing_intents:
  - id: getV6AuthenticationOauth2Auth
    intent: Start an OAuth 2.0 authorization code flow
    question: How do I get an authorization code for a client app?
  phrasing_ops: 1
  slug: bynder-authorize-endpoint-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Automation Workflow Actions API from Bynder — 1 operation(s) for automation workflow actions.
  name: Bynder Automation Workflow Actions API
  phrasing_intents:
  - id: getActions
    intent: List automation workflow actions
    question: Which actions can I use in automation workflows?
  phrasing_ops: 1
  slug: bynder-automation-workflow-actions-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Automation Workflow Conditions API from Bynder — 1 operation(s) for automation workflow conditions.
  name: Bynder Automation Workflow Conditions API
  phrasing_intents:
  - id: getConditions
    intent: List automation workflow conditions
    question: Which conditions can I use in an automation workflow rule?
  phrasing_ops: 1
  slug: bynder-automation-workflow-conditions-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Automation Workflow Rules API from Bynder — 3 operation(s) for automation workflow rules.
  name: Bynder Automation Workflow Rules API
  phrasing_intents:
  - id: getRules
    intent: List automation workflow rules
    question: Which automation rules are set up in my account?
  - id: postRules
    intent: Create an automation workflow rule
    question: How do I create a new rule that runs when a new asset is uploaded?
  - id: deleteRulesRuleid
    intent: Delete an automation workflow rule
    question: How do I remove a workflow rule I no longer use?
  - id: getRulesRuleid
    intent: Get an automation workflow rule
    question: What triggers and steps does a specific workflow rule have?
  - id: putRulesRuleid
    intent: Update an automation workflow rule
    question: Can I change the triggers or steps of an existing workflow rule?
  - id: patchRulesRuleidStatus
    intent: Publish or pause a workflow rule
    question: How do I pause a workflow rule without deleting it?
  phrasing_ops: 6
  slug: bynder-automation-workflow-rules-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Automation Workflow Triggers API from Bynder — 1 operation(s) for automation workflow triggers.
  name: Bynder Automation Workflow Triggers API
  phrasing_intents:
  - id: getTriggers
    intent: List automation workflow triggers
    question: What triggers can I use in automation workflows?
  phrasing_ops: 1
  slug: bynder-automation-workflow-triggers-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Brands API from Bynder — 1 operation(s) for brands.
  name: Bynder Brands API
  phrasing_intents:
  - id: getApiV4Brands
    intent: List brands
    question: Which brands exist in Bynder?
  phrasing_ops: 1
  slug: bynder-brands-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Campaign jobs API from Bynder — 1 operation(s) for campaign jobs.
  name: Bynder Campaign jobs API
  phrasing_intents:
  - id: getApiWorkflowCampaignsByIdJobs
    intent: List jobs in a workflow campaign
    question: What jobs are in a workflow campaign?
  phrasing_ops: 1
  slug: bynder-campaign-jobs-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Campaigns API from Bynder — 2 operation(s) for campaigns.
  name: Bynder Campaigns API
  phrasing_intents:
  - id: getApiWorkflowCampaigns
    intent: List asset workflow campaigns
    question: Which creative campaigns are set up for briefing and proofing?
  - id: postApiWorkflowCampaigns
    intent: Create an asset workflow campaign
    question: How do I start a new creative campaign with a deadline?
  - id: deleteApiWorkflowCampaignsById
    intent: Delete an asset workflow campaign
    question: Can I delete a workflow campaign?
  - id: getApiWorkflowCampaignsById
    intent: Get an asset workflow campaign
    question: What are the details of one workflow campaign?
  - id: closeCampaign
    intent: Close an asset workflow campaign
    question: How do I close a campaign so no more work is added?
  - id: putApiWorkflowCampaignsById
    intent: Update an asset workflow campaign
    question: Can I change the deadline or responsible person on an existing campaign?
  phrasing_ops: 6
  slug: bynder-campaigns-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: These endpoints return information related to the specific event. You can enrich these events with specific data about the collection or the user by making use of the [Collections API endpoints](#refe
  name: Bynder Collection Usage API
  phrasing_intents:
  - id: getV7AnalyticsApiV1CollectionViews
    intent: List collection view events (v1)
    question: How many times have my collections been viewed?
  - id: getV7AnalyticsApiV1CollectionViewsCsv
    intent: Export collection view events as CSV (v1)
    question: Can I download collection view events as a CSV file?
  - id: getV7AnalyticsApiV2CollectionViews
    intent: List collection views (v2)
    question: What does the v2 endpoint return for collection views?
  phrasing_ops: 3
  slug: bynder-collection-usage-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Collections API from Bynder — 1 operation(s) for collections.
  name: Bynder Collections API
  phrasing_intents:
  - id: getApiV4Collections
    intent: List asset collections
    question: Which asset collections exist in my account?
  - id: postApiV4Collections
    intent: Create an asset collection
    question: How do I create a new collection to group assets?
  phrasing_ops: 2
  slug: bynder-collections-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Collections assets API from Bynder — 1 operation(s) for collections assets.
  name: Bynder Collections assets API
  phrasing_intents:
  - id: deleteApiV4CollectionsByIdMedia
    intent: Remove assets from a collection
    question: How do I take an asset out of a collection?
  - id: getApiV4CollectionsByIdMedia
    intent: List the assets in a collection
    question: Which assets are in a particular collection?
  - id: postApiV4CollectionsByIdMedia
    intent: Add assets to a collection
    question: How do I add an asset to a collection?
  phrasing_ops: 3
  slug: bynder-collections-assets-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Collections ID API from Bynder — 1 operation(s) for collections id.
  name: Bynder Collections ID API
  phrasing_intents:
  - id: deleteApiV4CollectionsById
    intent: Delete a collection
    question: How do I delete a collection?
  - id: getApiV4CollectionsById
    intent: Get a collection
    question: How do I look up a collection by its ID?
  - id: postApiV4CollectionsById
    intent: Rename or make a collection public
    question: How do I rename a collection?
  phrasing_ops: 3
  slug: bynder-collections-id-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Configurations API from Bynder — 1 operation(s) for configurations.
  name: Bynder Configurations API
  phrasing_intents:
  - id: getWebhookConfigurations
    intent: List webhook configurations
    question: Which webhook subscriptions are configured in Bynder?
  - id: createWebhookConfiguration
    intent: Create a webhook configuration
    question: How do I subscribe to asset events with a webhook?
  - id: DeleteaWebhookConfiguration
    intent: Delete a webhook configuration
    question: How do I remove a webhook subscription?
  - id: PatchaWebhookConfiguration
    intent: Update a webhook configuration
    question: Can I change just the status of a webhook without resending it?
  - id: UpdateaWebhookConfiguration
    intent: Update a webhook configuration
    question: How do I change which events a webhook posts to my endpoint?
  - id: RetrieveaWebhookConfiguration
    intent: Get a webhook configuration
    question: What endpoint and events does a specific webhook use?
  - id: CreateaWebhookConfiguration
    intent: Create a webhook configuration by ID
    question: Can I create a webhook configuration using a specific ID?
  phrasing_ops: 7
  slug: bynder-configurations-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Create metaproperty option dependency group API from Bynder — 1 operation(s) for create metaproperty option dependency group.
  name: Bynder Create metaproperty option dependency group API
  phrasing_intents:
  - id: postApiV4MetapropertiesByIdOptionsByOptionIdDependenciesGroup
    intent: Create a dependency group for a metaproperty option
    question: How do I group several option values as dependencies for a metaproperty?
  phrasing_ops: 1
  slug: bynder-create-metaproperty-option-dependency-group-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: Retrieve information about the currently authenticated user without needing to know their user ID.
  name: Bynder Current User API
  phrasing_intents:
  - id: getApiV4CurrentUser
    intent: Get the current user's profile
    question: How do I get my own user profile without knowing my user ID?
  phrasing_ops: 1
  slug: bynder-current-user-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Derivative Presets API from Bynder — 2 operation(s) for derivative presets.
  name: Bynder Derivative Presets API
  phrasing_intents:
  - id: retrieveAllDerivativePresets
    intent: List derivative presets
    question: Which derivative presets are configured for image and video processing?
  - id: retrieveSpecificDerivativePreset
    intent: Get one derivative preset
    question: How do I view the rules of a single derivative preset?
  phrasing_ops: 2
  slug: bynder-derivative-presets-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Document API from Bynder — 1 operation(s) for document.
  name: Bynder Document API
  phrasing_intents:
  - id: getDocument
    intent: Get a text content document
    question: How do I fetch a text content document by its UUID?
  phrasing_ops: 1
  slug: bynder-document-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The File upload API from Bynder — 1 operation(s) for file upload.
  name: Bynder File upload API
  phrasing_intents:
  - id: postApiWorkflowJobsByIdUpload
    intent: Attach a file to a workflow job
    question: How do I attach a file to a workflow job in Bynder?
  - id: postWorkflowJobsByIdUpload
    intent: Upload a file to a workflow job
    question: How do I upload a file to a workflow job?
  phrasing_ops: 2
  slug: bynder-file-upload-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Finish API from Bynder — 1 operation(s) for finish.
  name: Bynder Finish API
  phrasing_intents:
  - id: patchApiWorkflowJobsByIdFinish
    intent: Mark a workflow job as finished
    question: How do I approve a workflow job and mark it finished?
  phrasing_ops: 1
  slug: bynder-finish-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: 'This endpoint provides historical Analytics data beyond the 12 month retention period that applies to the Analytics API endpoints. **Note:** This data isn''t available by default. Please, contact your '
  name: Bynder Historical Data API
  phrasing_intents:
  - id: getV7AnalyticsApiV1Historical{year}Csv
    intent: Download historical analytics data as CSV
    question: Can I export analytics data older than a year as a CSV?
  phrasing_ops: 1
  slug: bynder-historical-data-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Job media API from Bynder — 1 operation(s) for job media.
  name: Bynder Job media API
  phrasing_intents:
  - id: getApiWorkflowJobsByIdMedia
    intent: Get the media of a workflow job
    question: What files are attached to a workflow job?
  phrasing_ops: 1
  slug: bynder-job-media-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Job stages API from Bynder — 1 operation(s) for job stages.
  name: Bynder Job stages API
  phrasing_intents:
  - id: getApiWorkflowJobsByIdStages
    intent: List the stages of an asset workflow job
    question: What stages has a specific asset workflow job gone through?
  phrasing_ops: 1
  slug: bynder-job-stages-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Jobs API from Bynder — 2 operation(s) for jobs.
  name: Bynder Jobs API
  phrasing_intents:
  - id: getApiWorkflowJobs
    intent: List workflow jobs
    question: Which asset review jobs are assigned to me?
  - id: postApiWorkflowJobs
    intent: Create a workflow job
    question: How do I create a new asset review job?
  - id: deleteApiWorkflowJobsById
    intent: Delete a workflow job
    question: How do I delete a workflow job?
  - id: getApiWorkflowJobsById
    intent: Get a workflow job
    question: What are the details of one workflow job?
  - id: putApiWorkflowJobsById
    intent: Update a workflow job
    question: Can I change the deadline or next stage of an existing job?
  phrasing_ops: 5
  slug: bynder-jobs-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Manage option dependency in dependency group API from Bynder — 1 operation(s) for manage option dependency in dependency group.
  name: Bynder Manage option dependency in dependency group API
  phrasing_intents:
  - id: postApiV4MetapropertiesByIdOptionsByOptionIdDependenciesGroupByGroupIdByDependencyId
    intent: Add a dependency option to a group
    question: How do I make one metaproperty option depend on another option in a group?
  - id: deleteApiV4MetapropertiesByIdOptionsByOptionIdDependenciesGroupByGroupIdByDependencyId
    intent: Remove a dependency option from a group
    question: How do I remove a dependency option from a group?
  phrasing_ops: 2
  slug: bynder-manage-option-dependency-in-dependency-group-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Manage ungrouped metaproperty option dependencies API from Bynder — 1 operation(s) for manage ungrouped metaproperty option dependencies.
  name: Bynder Manage ungrouped metaproperty option dependencies API
  phrasing_intents:
  - id: postApiV4MetapropertiesByIdOptionsByOptionIdDependenciesByDependencyId
    intent: Add a dependency to a metaproperty option
    question: How do I make one metaproperty option depend on another?
  - id: deleteApiV4MetapropertiesByIdOptionsByOptionIdDependenciesByDependencyId
    intent: Remove a dependency from a metaproperty option
    question: How do I remove a dependency between two option values?
  phrasing_ops: 2
  slug: bynder-manage-ungrouped-metaproperty-option-dependencies-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Media API from Bynder — 3 operation(s) for media.
  name: Bynder Media API
  phrasing_intents:
  - id: getApiV4Media
    intent: Search and list media assets
    question: How do I find all images uploaded to a brand?
  phrasing_ops: 1
  slug: bynder-media-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Media download API from Bynder — 3 operation(s) for media download.
  name: Bynder Media download API
  phrasing_intents:
  - id: getApiV4MediaByIdDownload
    intent: Get a download link for an asset
    question: How do I download a media asset by its ID?
  - id: getApiV4MediaByIdDownloadByItemId
    intent: Get a download link for one item of an asset
    question: How do I download a single item from a multi-item asset?
  - id: getApiV4MediaByIdByVersionDownload
    intent: Get a download link for an asset version
    question: How do I download an earlier version of an asset?
  phrasing_ops: 3
  slug: bynder-media-download-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Media ID API from Bynder — 1 operation(s) for media id.
  name: Bynder Media ID API
  phrasing_intents:
  - id: deleteApiV4MediaById
    intent: Delete an asset
    question: How do I delete an asset I no longer need?
  - id: getApiV4MediaById
    intent: Get an asset and its stats
    question: How many views and downloads has a particular asset had?
  - id: postApiV4MediaById
    intent: Modify an asset
    question: How do I change an asset's copyright or description?
  phrasing_ops: 3
  slug: bynder-media-id-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Media options API from Bynder — 1 operation(s) for media options.
  name: Bynder Media options API
  phrasing_intents:
  - id: deleteApiMediaOptions
    intent: Remove options from a metaproperty
    question: How do I remove options from a metaproperty on an asset?
  - id: postApiMediaOptions
    intent: Add options to a metaproperty
    question: How do I add new options to a metaproperty on an asset?
  phrasing_ops: 2
  slug: bynder-media-options-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Metaproperty options operations API from Bynder — 2 operation(s) for metaproperty options operations.
  name: Bynder Metaproperty options operations API
  phrasing_intents:
  - id: getApiV4MetapropertiesOptions
    intent: Get options for several metaproperties
    question: How do I fetch the options for a batch of metaproperties by id?
  - id: getApiV4MetapropertiesByIdOptions
    intent: Get the options of one metaproperty
    question: What values can I set on a single metaproperty?
  - id: postApiV4MetapropertiesByIdOptions
    intent: Add an option to a metaproperty
    question: How do I add a new value option to a metaproperty?
  phrasing_ops: 3
  slug: bynder-metaproperty-options-operations-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Orders API from Bynder — 4 operation(s) for orders.
  name: Bynder Orders API
  phrasing_intents:
  - id: getApiStoreOrder
    intent: List store orders
    question: Which orders have been placed in the brand store?
  - id: getApiStoreOrderById
    intent: Get a store order
    question: What are the details of a specific store order?
  - id: getApiStoreOrderByIdProducts
    intent: List products in a store order
    question: Which products are in a particular store order?
  - id: postApiStoreOrderByIdProducts
    intent: Update a store order's status or tracking
    question: Can I update the status of a store order?
  - id: getApiStoreOrderproductsById
    intent: Get a store order line item
    question: What is the status of one product line in a store order?
  - id: patchApiStoreOrderproductsById
    intent: Update a store order line item
    question: Can I change the customer reference on an order line?
  phrasing_ops: 6
  slug: bynder-orders-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Presets API from Bynder — 1 operation(s) for presets.
  name: Bynder Presets API
  phrasing_intents:
  - id: getApiWorkflowPresetsJobById
    intent: Get a workflow job preset
    question: How do I look up one workflow job preset by ID?
  phrasing_ops: 1
  slug: bynder-presets-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: To determine the security profile for your user you can compare the security profile id with the profileId retrieved from either the Retrieve specific user or Retrieve current user call. It's the API'
  name: Bynder Profiles API
  phrasing_intents:
  - id: getApiV4Profiles
    intent: List security profiles
    question: What security profiles exist in Bynder?
  - id: getApiV4ProfilesById
    intent: Get a security profile
    question: How do I see the permissions of my own security profile?
  phrasing_ops: 2
  slug: bynder-profiles-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Public links API from Bynder — 1 operation(s) for public links.
  name: Bynder Public links API
  phrasing_intents:
  - id: getAssetPublicLinks
    intent: Get public links for adaptive video streaming
    question: How do I get the HLS and DASH manifest links for a video asset?
  phrasing_ops: 1
  slug: bynder-public-links-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Quarantine API from Bynder — 3 operation(s) for quarantine.
  name: Bynder Quarantine API
  phrasing_intents:
  - id: postV7QuarantineV1AntivirusAudit
    intent: Update antivirus review status for several assets
    question: How do I mark a batch of quarantined assets as reviewed?
  - id: getV7QuarantineV1Assets
    intent: List quarantined assets
    question: Which assets are currently quarantined?
  - id: getV7QuarantineV1AssetsByAssetId
    intent: Get one quarantined asset
    question: What is the antivirus status of a specific quarantined asset?
  - id: putV7QuarantineV1AssetsByAssetId
    intent: Update antivirus review status for one asset
    question: How do I mark a single quarantined asset as reviewed?
  phrasing_ops: 4
  slug: bynder-quarantine-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: These endpoints provide reporting capabilities for assets of the DAM, making it easier to build your own customised reports.
  name: Bynder Reporting API
  phrasing_intents:
  - id: getV7AnalyticsApiV1ReportAsset
    intent: Get a report for every asset
    question: How do I get a human-readable report for every asset in the DAM?
  - id: getV7AnalyticsApiV1ReportAssetByAssetId
    intent: Get a report for one asset
    question: How do I get a human-readable report for a single asset?
  phrasing_ops: 2
  slug: bynder-reporting-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Retrieve all metaproperty option dependencies for a metaproperty API from Bynder — 1 operation(s) for retrieve all metaproperty option dependencies for a metaproperty.
  name: Bynder Retrieve all metaproperty option dependencies for a metaproperty API
  phrasing_intents:
  - id: getApiV4MetapropertiesByIdOptionsDependencies
    intent: List dependencies between metaproperty options
    question: Which option values depend on each other in a metaproperty?
  phrasing_ops: 1
  slug: bynder-retrieve-all-metaproperty-option-dependencies-for-a-metaproperty-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Retrieve all metaproperty option dependencies globally API from Bynder — 1 operation(s) for retrieve all metaproperty option dependencies globally.
  name: Bynder Retrieve all metaproperty option dependencies globally API
  phrasing_intents:
  - id: getApiV4MetapropertiesOptionsDependencies
    intent: List global metaproperty option dependencies
    question: Which metaproperty options depend on each other globally?
  phrasing_ops: 1
  slug: bynder-retrieve-all-metaproperty-option-dependencies-globally-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Retrieve options a metaproperty option depends on API from Bynder — 1 operation(s) for retrieve options a metaproperty option depends on.
  name: Bynder Retrieve options a metaproperty option depends on API
  phrasing_intents:
  - id: getApiV4MetapropertiesByIdOptionsByOptionIdDependencies
    intent: See what a metaproperty option depends on
    question: Which other metaproperty options must be set before I can choose this one?
  phrasing_ops: 1
  slug: bynder-retrieve-options-a-metaproperty-option-depends-on-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Scopes API from Bynder — 1 operation(s) for scopes.
  name: Bynder Scopes API
  phrasing_intents:
  - id: getV6AuthenticationOauth2Scopes
    intent: List OAuth 2.0 scopes and permissions
    question: Which OAuth 2.0 scopes exist and what permissions do they require?
  phrasing_ops: 1
  slug: bynder-scopes-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: These endpoints return information related to the specific event. You can enrich these events with specific data about the asset or the user by making use of the [Assets API endpoints](#reference/asse
  name: Bynder Search Usage API
  phrasing_intents:
  - id: getV7AnalyticsApiV1SearchExecutions
    intent: List search execution events
    question: Which users searched for a keyword and when?
  - id: getV7AnalyticsApiV1SearchKeyword
    intent: List deprecated search keyword events
    question: Can I still get the old search keyword events?
  - id: getV7AnalyticsApiV1SearchKeywordCsv
    intent: Download deprecated search keyword events as CSV
    question: Can I export the old search keyword events as CSV?
  phrasing_ops: 3
  slug: bynder-search-usage-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Share collection API from Bynder — 1 operation(s) for share collection.
  name: Bynder Share collection API
  phrasing_intents:
  - id: postApiV4CollectionsByIdShare
    intent: Share a collection
    question: How do I share a collection with specific recipients?
  phrasing_ops: 1
  slug: bynder-share-collection-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Smartfilters API from Bynder — 1 operation(s) for smartfilters.
  name: Bynder Smartfilters API
  phrasing_intents:
  - id: getApiV4Smartfilters
    intent: List smart filters for asset discovery
    question: Which smart filters exist for searching assets?
  phrasing_ops: 1
  slug: bynder-smartfilters-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Specific metaproperty option dependency group operations API from Bynder — 1 operation(s) for specific metaproperty option dependency group operations.
  name: Bynder Specific metaproperty option dependency group operations API
  phrasing_intents:
  - id: postApiV4MetapropertiesByIdOptionsByOptionIdDependenciesGroupByGroupId
    intent: Set dependencies for a metaproperty option
    question: How do I make one metaproperty option depend on others?
  phrasing_ops: 1
  slug: bynder-specific-metaproperty-option-dependency-group-operations-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Specific metaproperty option operations API from Bynder — 1 operation(s) for specific metaproperty option operations.
  name: Bynder Specific metaproperty option operations API
  phrasing_intents:
  - id: postApiV4MetapropertiesByIdOptionsByOptionId
    intent: Modify a metaproperty option
    question: How do I change the label or value of one option in a metaproperty?
  - id: deleteApiV4MetapropertiesByIdOptionsByOptionId
    intent: Delete a metaproperty option
    question: How do I remove an option from a metaproperty?
  phrasing_ops: 2
  slug: bynder-specific-metaproperty-option-operations-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: This endpoint prepares the upload of a file in chunks. It returns a file ID that will be used in subsequent steps to upload the file chunks and finalize the upload.
  name: Bynder Step 1 API
  phrasing_intents:
  - id: postV7FileCmdsUploadPrepare
    intent: Prepare a chunked file upload
    question: How do I start a resumable file upload in Bynder?
  phrasing_ops: 1
  slug: bynder-step-1-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: This endpoint uploads a chunk of the file. You need to provide the file ID obtained from the prepare upload step and the chunk number (starting from 0). The request body should contain the binary data
  name: Bynder Step 2 API
  phrasing_intents:
  - id: postV7FileCmdsUploadByFileIdChunkByChunkNumber
    intent: Upload a chunk of a file
    question: How do I upload a chunk of a file I'm uploading in parts?
  phrasing_ops: 1
  slug: bynder-step-2-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: This endpoint finalizes the upload after all chunks have been uploaded. You need to provide the file ID and details about the file, including its name, size, and the number of chunks it was split into
  name: Bynder Step 3 API
  phrasing_intents:
  - id: postV7FileCmdsUploadByFileIdFinaliseApi
    intent: Finalize a chunked file upload
    question: How do I finish a file upload after all chunks are sent?
  phrasing_ops: 1
  slug: bynder-step-3-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: 'Use the token endpoint to retrieve a access token which can be used to authorize API requests. Depending on the type of grant, different fields are required which are outlined per request. _The token '
  name: Bynder Token endpoint API
  phrasing_intents:
  - id: postV6AuthenticationOauth2Token{authorization}
    intent: Exchange an auth code for a token
    question: How do I trade an authorization code for an access token?
  - id: postV6AuthenticationOauth2Token{clientCredentials}
    intent: Get a token with client credentials
    question: Can I get an access token for my app with just its client ID and secret?
  - id: postV6AuthenticationOauth2Token{refresh}
    intent: Refresh an expired access token
    question: How do I renew an access token using a refresh token?
  phrasing_ops: 3
  slug: bynder-token-endpoint-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Transform API from Bynder — 1 operation(s) for transform.
  name: Bynder Transform API
  phrasing_intents:
  - id: getTransformByIdByName
    intent: Apply a dynamic transformation to an asset
    question: Can I resize or crop an asset on the fly without saving a copy?
  phrasing_ops: 1
  slug: bynder-transform-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Trash API from Bynder — 1 operation(s) for trash.
  name: Bynder Trash API
  phrasing_intents:
  - id: getApiTrashMedia
    intent: List recently removed assets
    question: Which assets were removed from my library in the last 30 days?
  phrasing_ops: 1
  slug: bynder-trash-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: These endpoints return information related to the specific event. You can enrich these events with specific data about the asset or the user by making use of the [Assets API endpoints](#reference/asse
  name: Bynder User Usage API
  phrasing_intents:
  - id: getV7AnalyticsApiV1UserLogin
    intent: List user login events
    question: Who logged in to our account recently?
  - id: getV7AnalyticsApiV1UserByUserId
    intent: List a user's activity events
    question: What has a particular user done in the account?
  - id: getV7AnalyticsApiV2UserCreations
    intent: List user creation events
    question: When were new users created?
  - id: getV7AnalyticsApiV2UserLogins
    intent: List user login events (v2)
    question: Can I get the v2 login events for a date range?
  phrasing_ops: 4
  slug: bynder-user-usage-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: Manage users within your Bynder account. You can create, retrieve, update, and delete users as needed.
  name: Bynder Users API
  phrasing_intents:
  - id: getApiV4Users
    intent: List users in the company
    question: How do I list all users in the company?
  - id: postApiV4Users
    intent: Create a company user
    question: How do I add a new user to the company?
  - id: getApiWorkflowUsers
    intent: List users in the workflow
    question: Which users are available for workflow tasks?
  - id: getApiWorkflowUsersById
    intent: Get a workflow user
    question: How do I look up one user's workflow details?
  phrasing_ops: 4
  slug: bynder-users-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: Manage specific users by their ID. This includes retrieving, updating, and deleting user information based on the user ID.
  name: Bynder Users ID API
  phrasing_intents:
  - id: deleteApiV4UsersById
    intent: Delete a user account
    question: How do I remove a user from Bynder?
  - id: getApiV4UsersById
    intent: Get a user account
    question: How do I look up a user by ID or username?
  - id: postApiV4UsersById
    intent: Update a user account
    question: How do I deactivate a user or change their department?
  phrasing_ops: 3
  slug: bynder-users-id-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: Create, list, update, and delete agent definitions.
  name: Bynder Agents API
  phrasing_intents:
  - id: listAgents
    intent: List AI agents
    question: Which AI agents are defined in Bynder?
  - id: createAgent
    intent: Create an AI agent
    question: How do I create an AI agent with a prompt?
  - id: getAgent
    intent: Get an AI agent
    question: What prompt and capabilities does a specific agent have?
  - id: editAgent
    intent: Edit an AI agent's prompt
    question: Can I change the prompt on an existing agent?
  - id: deleteAgent
    intent: Delete an AI agent
    question: How do I delete an AI agent?
  phrasing_ops: 5
  slug: bynder-agents-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: Add or update metadata, metaproperties, tags, autotags, embargoes, advanced rights, and relations on an asset before (or after) publishing.
  name: Bynder Asset enrichment API
  phrasing_intents:
  - id: patchApi1AssetAssetsAssetid
    intent: Edit an asset's core properties
    question: How do I change the name or description of an asset I just uploaded?
  - id: patchApi1AssetAssetsAssetidAdvanced-rights
    intent: Set whether an asset is downloadable or public
    question: Can I make an asset downloadable or public?
  - id: putApi1AssetAssetsAssetidAutotags
    intent: Set an asset's autotags
    question: How do I set the autotags on an asset?
  - id: postApi1AssetAssetsAssetidEmbargos
    intent: Create an embargo on an asset
    question: How do I embargo an asset so it can't be downloaded?
  - id: deleteApi1AssetAssetsAssetidEmbargosEmbargoid
    intent: Delete an embargo
    question: How do I lift an embargo from an asset?
  - id: putApi1AssetAssetsAssetidEmbargosEmbargoid
    intent: Change an existing embargo's date
    question: Can I move the end date of an embargo I already set?
  - id: getApi1AssetAssetsAssetidMetaproperties
    intent: Get an asset's metaproperty values
    question: What metaproperty values are set on an asset?
  - id: putApi1AssetAssetsAssetidMetaproperties
    intent: Set an asset's metaproperty values
    question: How do I overwrite all metaproperty values on an asset?
  phrasing_ops: 15
  slug: bynder-asset-enrichment-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: Create an asset, upload its file in resumable chunks, and publish it. After the file is uploaded you can **enrich the asset** - see the *Asset enrichment* section - before publishing. Retrieval of the
  name: Bynder Asset ingestion API
  phrasing_intents:
  - id: postApi1AssetAssets
    intent: Create an asset container
    question: How do I create an empty asset container before uploading a file?
  - id: postApi1AssetAssetsAssetidUpload-url
    intent: Create a signed upload URL for an asset
    question: How do I get a signed upload URL to upload a file for an asset?
  - id: patchUploadFileChunks
    intent: Upload chunks of a file for a draft asset
    question: How do I send the next chunk of a large file being uploaded to a draft asset?
  - id: postUploadUrlInitialization
    intent: Start a file upload for a new asset
    question: How do I kick off a file upload for a newly created asset draft?
  - id: postApi1AssetAssetsAssetidPublish
    intent: Publish an asset
    question: How do I publish an asset so it goes into the asset bank?
  phrasing_ops: 5
  slug: bynder-asset-ingestion-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Authentication API from Bynder — 3 operation(s) for authentication.
  name: Bynder Authentication API
  phrasing_intents:
  - id: Authorizeapplication
    intent: Start an OAuth authorization code flow
    question: How do I get an authorization code for my OAuth app?
  - id: Retrievetoken
    intent: Exchange an authorization code for an access token
    question: How do I turn an authorization code into an access token?
  - id: Retrievescopes
    intent: List the available OAuth scopes
    question: Which OAuth scopes can my app request?
  phrasing_ops: 3
  slug: bynder-authentication-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Automations - New taxonomy API API from Bynder — 2 operation(s) for automations - new taxonomy api.
  name: Bynder Automations - New taxonomy API
  phrasing_intents:
  - id: getApi1AutomationAutomations
    intent: List asset automation rules
    question: Which automations run when a file is uploaded to a folder?
  - id: postApi1AutomationAutomations
    intent: Create an asset automation rule
    question: How do I auto-approve assets uploaded to a folder?
  - id: deleteApi1AutomationAutomationsAutomationid
    intent: Delete an automation rule
    question: How do I remove an automation rule?
  - id: getApi1AutomationAutomationsAutomationid
    intent: Get one automation rule
    question: What conditions and actions does a specific automation have?
  - id: putApi1AutomationAutomationsAutomationid
    intent: Modify an automation rule
    question: Can I change the action of an existing automation?
  phrasing_ops: 5
  slug: bynder-automations-new-taxonomy-api-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: Review the metadata suggestions produced by the Enrichment agent for the assets of an agent execution.
  name: Bynder Enrichment API
  phrasing_intents:
  - id: acceptEnrichmentAgentResults
    intent: Apply enrichment agent suggestions to assets
    question: How do I accept the AI agent's suggested tags on my assets?
  - id: discardEnrichmentAgentResults
    intent: Discard enrichment agent suggestions
    question: How do I throw away the AI agent's suggestions without applying them?
  - id: revertEnrichmentAgentResults
    intent: Undo an accept or discard decision
    question: How do I undo an accept or discard decision on agent suggestions?
  - id: editEnrichmentSuggestions
    intent: Edit enrichment suggestion values
    question: How do I change the values of enrichment suggestions before accepting them?
  - id: undoEnrichmentSuggestionEdits
    intent: Undo inline edits to suggestions
    question: How do I undo edits I made to enrichment suggestions?
  phrasing_ops: 5
  slug: bynder-enrichment-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: Run agents and query the resulting agent and asset executions status.
  name: Bynder Executions API
  phrasing_intents:
  - id: listAgentExecutions
    intent: List agent executions
    question: Which AI agents ran on my assets and what were their statuses?
  - id: runAgentExecution
    intent: Run AI agents on assets
    question: How do I run several AI agents on a batch of assets in one request?
  - id: getAgentExecution
    intent: Get an agent execution
    question: How do I check the overall result of one agent execution?
  - id: cancelAgentExecution
    intent: Cancel an agent execution
    question: Can I stop an AI agent execution that is still running?
  - id: listAssetExecutions
    intent: List per-asset executions of an agent run
    question: Which individual assets did an agent execution process, and what happened to each?
  - id: getAssetExecution
    intent: Get one asset execution
    question: How do I see the result for one specific asset processed by an agent?
  phrasing_ops: 6
  slug: bynder-executions-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: Retrieve, validate, and manage existing assets and their versions.
  name: Bynder General endpoints API
  phrasing_intents:
  - id: deleteApi1AssetAssetsAssetid
    intent: Delete a draft asset
    question: Can I delete a draft asset I uploaded by mistake?
  - id: getApi1AssetAssetsAssetid
    intent: Get a draft asset and its details
    question: How do I see the full details of a draft asset I uploaded?
  - id: getApi1AssetAssetsAssetidThumbnails
    intent: Get thumbnails of a draft asset
    question: Where do I get the thumbnails for a draft asset?
  - id: getApi1AssetAssetsAssetidValidate
    intent: Validate a draft asset for publishing
    question: Is my draft asset ready to be published?
  - id: getApi1AssetAssetsAssetidVersionsVersionid
    intent: Get a version of a draft asset
    question: How do I inspect an older version of a draft asset?
  phrasing_ops: 5
  slug: bynder-general-endpoints-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Groups (Legacy) API from Bynder — 1 operation(s) for groups (legacy).
  name: Bynder Groups (Legacy) API
  phrasing_intents:
  - id: retrieveGroupsLegacy
    intent: List user groups
    question: Which user groups exist in Bynder?
  phrasing_ops: 1
  slug: bynder-groups-legacy-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Groups (Preferred) API from Bynder — 4 operation(s) for groups (preferred).
  name: Bynder Groups (Preferred) API
  phrasing_intents:
  - id: listGroups
    intent: List user groups
    question: Which user groups exist in my account?
  - id: createGroup
    intent: Create a user group
    question: How do I create a new group for a team?
  - id: deleteGroup
    intent: Delete a user group
    question: How do I delete a group and remove all its members?
  - id: getGroup
    intent: Get a user group
    question: How many members does a particular group have?
  - id: updateGroup
    intent: Rename or redescribe a group
    question: Can I rename an existing group?
  - id: addUsersToGroup
    intent: Add users to a group
    question: How do I add several users to a group at once?
  - id: removeUsersFromGroup
    intent: Remove users from a group
    question: How do I take users out of a group?
  phrasing_ops: 7
  slug: bynder-groups-preferred-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: Guide endpoints
  name: Bynder Guides API
  phrasing_intents:
  - id: getGuidesApi
    intent: List CXUC guides
    question: Which brand guidelines are available for governance?
  - id: getGuidePageByIdApi
    intent: Get a page of a CXUC guide
    question: How do I read one page of a brand guideline?
  - id: getGuideByIdApi
    intent: Get a CXUC guide
    question: How do I fetch a single brand guideline?
  phrasing_ops: 3
  slug: bynder-guides-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Metaproperties - New API (Preferred) API from Bynder — 2 operation(s) for metaproperties - new api (preferred).
  name: Bynder Metaproperties - New API (Preferred) API
  phrasing_intents:
  - id: getApi1TaxonomyMetaproperties
    intent: List metadata properties
    question: Which metadata properties are defined in my asset bank?
  - id: postApi1TaxonomyMetaproperties
    intent: Create a metadata property
    question: How do I add a new metadata property to assets?
  - id: deleteApi1TaxonomyMetapropertiesMetapropertyid
    intent: Delete a metadata property
    question: How do I remove a metadata property?
  - id: getApi1TaxonomyMetapropertiesMetapropertyid
    intent: Get a metadata property
    question: What type and settings does one metadata property have?
  - id: patchApi1TaxonomyMetapropertiesMetapropertyid
    intent: Change a metadata property
    question: How do I rename an existing metadata property?
  phrasing_ops: 5
  slug: bynder-metaproperties-new-api-preferred-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Metaproperties - Old API (Please use new API if possible) API from Bynder — 2 operation(s) for metaproperties - old api (please use new api if possible).
  name: Bynder Metaproperties - Old API (Please use new API if possible) API
  phrasing_intents:
  - id: getApiV4Metaproperties
    intent: List custom metadata properties
    question: What custom metadata properties are defined in my library?
  - id: postApiV4Metaproperties
    intent: Create a custom metadata property
    question: How do I add a new custom metadata property to assets?
  - id: deleteApiV4MetapropertiesById
    intent: Delete a custom metadata property
    question: How do I remove a custom metadata property I no longer use?
  - id: getApiV4MetapropertiesById
    intent: Get a custom metadata property
    question: How do I look up one custom metadata property by id?
  - id: postApiV4MetapropertiesById
    intent: Update a custom metadata property
    question: How do I rename or change an existing custom metadata property?
  phrasing_ops: 5
  slug: bynder-metaproperties-old-api-please-use-new-api-if-possible-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Options - New API (Preferred) API from Bynder — 2 operation(s) for options - new api (preferred).
  name: Bynder Options - New API (Preferred) API
  phrasing_intents:
  - id: getApi1TaxonomyMetapropertiesMetapropertyidOptions
    intent: List options of a metaproperty
    question: What values can I pick for a dropdown metaproperty?
  - id: postApi1TaxonomyMetapropertiesMetapropertyidOptions
    intent: Add an option to a metaproperty
    question: How do I add a new value to a dropdown metaproperty?
  - id: deleteApi1TaxonomyMetapropertiesMetapropertyidOptionsOptionid
    intent: Delete a metaproperty option
    question: How do I remove an option from a metaproperty?
  - id: patchApi1TaxonomyMetapropertiesMetapropertyidOptionsOptionid
    intent: Rename or relabel a metaproperty option
    question: Can I change the label of an existing metaproperty option?
  phrasing_ops: 4
  slug: bynder-options-new-api-preferred-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Options - Old API (Please use new API if possible) API from Bynder — 3 operation(s) for options - old api (please use new api if possible).
  name: Bynder Options - Old API (Please use new API if possible) API
  phrasing_intents:
  - id: getApiV4MetapropertiesOptions
    intent: Get several metaproperty options
    question: Can I fetch a batch of option values by their IDs?
  - id: getApiV4MetapropertiesByIdOptions
    intent: List options for a metaproperty
    question: What values can I pick for a dropdown metaproperty?
  - id: postApiV4MetapropertiesByIdOptions
    intent: Add an option to a metaproperty
    question: How do I add a new value to a dropdown metadata property?
  - id: deleteApiV4MetapropertiesByIdOptionsByOptionId
    intent: Delete a metaproperty option
    question: How do I remove a value from a dropdown property?
  - id: postApiV4MetapropertiesByIdOptionsByOptionId
    intent: Update a metaproperty option
    question: Can I rename an existing option on a metaproperty?
  phrasing_ops: 5
  slug: bynder-options-old-api-please-use-new-api-if-possible-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Ranges API from Bynder — 1 operation(s) for ranges.
  name: Bynder Ranges API
  phrasing_intents:
  - id: RetrieveWebhookIPRanges
    intent: Get the IP ranges used by webhooks
    question: Which IP ranges should I allowlist for webhook calls?
  phrasing_ops: 1
  slug: bynder-ranges-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: Endpoints for performing AI-powered similarity searches on assets
  name: Bynder Similarity Search API
  phrasing_intents:
  - id: postApi1AssetsSimilaritySearch
    intent: Find assets similar to an image or text
    question: How do I find assets similar to a given image?
  phrasing_ops: 1
  slug: bynder-similarity-search-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Stages API from Bynder — 1 operation(s) for stages.
  name: Bynder Stages API
  phrasing_intents:
  - id: putApiWorkflowStagesById
    intent: Update a workflow stage
    question: How do I change who is responsible for a workflow stage?
  phrasing_ops: 1
  slug: bynder-stages-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Tags API from Bynder — 2 operation(s) for tags.
  name: Bynder Tags API
  phrasing_intents:
  - id: getApiV4Tags
    intent: List tags
    question: What tags exist in my media library?
  - id: deleteApiV4TagsByIdMedia
    intent: Remove a tag from assets
    question: How do I untag assets that were tagged by mistake?
  - id: postApiV4TagsByIdMedia
    intent: Add a tag to assets
    question: How do I tag several assets with the same tag?
  phrasing_ops: 3
  slug: bynder-tags-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: Group endpoints
  name: Bynder Groups API
  phrasing_intents:
  - id: getGroupsApi
    intent: List CXUC groups
    question: Which CXUC groups exist for brand guidelines?
  - id: getGroupByIdApi
    intent: Get a CXUC group
    question: How do I look up one CXUC group by ID?
  - id: getApiWorkflowGroups
    intent: List workflow groups
    question: What groups exist in the workflow system?
  - id: postApiWorkflowGroups
    intent: Create a workflow group
    question: How do I create a new group in the workflow system?
  - id: deleteApiWorkflowGroupsById
    intent: Delete a workflow group
    question: How do I delete a workflow group?
  - id: getApiWorkflowGroupsById
    intent: Get a workflow group
    question: How do I look up one workflow group by ID?
  - id: putApiWorkflowGroupsById
    intent: Modify a workflow group
    question: How do I rename a workflow group?
  phrasing_ops: 7
  slug: bynder-groups-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Metaproperties API from Bynder — 4 operation(s) for metaproperties.
  name: Bynder Metaproperties API
  phrasing_intents:
  - id: getApiPimMetaproperties
    intent: List product-layer metaproperties
    question: Which metaproperties are available for PIM integrations?
  - id: getApiPimMetapropertiesById
    intent: Get a product-layer metaproperty
    question: How do I look up one PIM metaproperty by ID?
  - id: getApiWorkflowMetaproperties
    intent: List workflow metaproperties
    question: Which metaproperties are used in workflows?
  - id: getApiWorkflowMetapropertiesById
    intent: Get a workflow metaproperty
    question: How do I fetch one workflow metaproperty by ID?
  phrasing_ops: 4
  slug: bynder-metaproperties-api
- baseURL: https://DefaultParameterValue
  baseurl_source: declared
  description: The Options API from Bynder — 4 operation(s) for options.
  name: Bynder Options API
  phrasing_intents:
  - id: getApi1ContentAccessOptionsByOptionId
    intent: Get who can access a metaproperty option
    question: Which users or groups can access a given option in a metaproperty?
  - id: putApi1ContentAccessOptionsByOptionId
    intent: Set who can access a metaproperty option
    question: How do I restrict a metaproperty option so only certain users can see it?
  - id: getApi1ContentAccessOptionsByOptionIdVisibility
    intent: Get a metaproperty option's default visibility
    question: What is the default visibility of a metaproperty option?
  - id: putApi1ContentAccessOptionsByOptionIdVisibility
    intent: Set a metaproperty option's default visibility
    question: How do I make a metaproperty option visible or hidden by default?
  - id: getApiPimMetapropertiesByIdOptions
    intent: List options of a metaproperty
    question: What options are available in a metaproperty?
  - id: putApiPimMetapropertyoptionsById
    intent: Edit the children of a metaproperty option
    question: How do I change the child options under a metaproperty option?
  phrasing_ops: 6
  slug: bynder-options-api
- baseURL: https://your-bynder-domainDefaultValue
  baseurl_source: declared
  description: This endpoint gets the AmazonS3 endpoint that is closest to your current location.
  name: Bynder Step 1 Get closest AmazonS3 upload endpoint API
  phrasing_intents:
  - id: GetClosestAmazonS3UploadEndpoint
    intent: Find the nearest Amazon S3 upload endpoint
    question: Which Amazon S3 endpoint is closest to my current location for uploading assets?
  phrasing_ops: 1
  slug: bynder-step-1-get-closest-amazons3-upload-endpoint-api
- baseURL: https://your-bynder-domainDefaultValue
  baseurl_source: declared
  description: This endpoint prepares the upload of a file in chunks. It returns a file ID that will be used in subsequent steps to upload the file chunks and finalize the upload.
  name: Bynder Step 2 Initialise upload API
  phrasing_intents:
  - id: initialiseUpload
    intent: Start a chunked file upload
    question: How do I prepare a large file for upload in chunks?
  phrasing_ops: 1
  slug: bynder-step-2-initialise-upload-api
- baseURL: https://your-bynder-domainDefaultValue
  baseurl_source: declared
  description: This endpoint uploads a chunk of the file. You need to provide the file ID obtained from the prepare upload step and the chunk number (starting from 0). The request body should contain the binary data
  name: Bynder Step 3A Upload file in chunks API
  phrasing_intents:
  - id: UploadFileInChunks
    intent: Upload a chunk of a file to Bynder
    question: How do I upload a file in chunks to Bynder?
  - id: UploadFileInChunks
    intent: Upload a file chunk to Bynder
    question: Can I upload a large file to Bynder in parts?
  phrasing_ops: 2
  slug: bynder-step-3a-upload-file-in-chunks-api
- baseURL: https://your-bynder-domainDefaultValue
  baseurl_source: declared
  description: This endpoint finalizes the upload after all chunks have been uploaded. You need to provide the file ID and details about the file, including its name, size, and the number of chunks it was split into
  name: Bynder Step 3B Register uploaded chunk API
  phrasing_intents:
  - id: RegisterUploadedChunk
    intent: Register a chunked upload by chunk number
    question: How do I register a chunked upload when I only have the chunk number?
  - id: RegisterUploadedChunk
    intent: Register a chunked upload by upload id
    question: How do I register a chunked upload using the upload id?
  phrasing_ops: 2
  slug: bynder-step-3b-register-uploaded-chunk-api
- baseURL: https://your-bynder-domainDefaultValue
  baseurl_source: declared
  description: The Step 4 EITHER Finalise uploaded file API from Bynder — 2 operation(s) for step 4 either finalise uploaded file.
  name: Bynder Step 4 EITHER Finalise uploaded file API
  phrasing_intents:
  - id: FinaliseAnUploadedFile
    intent: Finalise a chunked upload (first form)
    question: How do I finalize a chunked upload when the upload id is in the path?
  - id: FinaliseAnUploadedFile
    intent: Finalize a completed chunked upload
    question: How do I finalize a standard upload once all chunks are uploaded?
  phrasing_ops: 2
  slug: bynder-step-4-either-finalise-uploaded-file-api
- baseURL: https://your-bynder-domainDefaultValue
  baseurl_source: declared
  description: The Step 4 OR Finalize and save an additional uploaded file as a new asset. API from Bynder — 1 operation(s) for step 4 or finalize and save an additional uploaded file as a new asset..
  name: Bynder Step 4 OR Finalize and save an additional uploaded file as a new asset. API
  phrasing_intents:
  - id: FinalizeAdditionalFile
    intent: Save an additional uploaded file as an asset
    question: How do I save an extra file I uploaded as a new asset?
  phrasing_ops: 1
  slug: bynder-step-4-or-finalize-and-save-an-additional-uploaded-file-as-a-new-asset-api
- baseURL: https://your-bynder-domainDefaultValue
  baseurl_source: declared
  description: This endpoint allows you to check the processing status of a finalized upload. It should be called repeatedly until the response indicates that the processing is complete or provides the item IDs of t
  name: Bynder Step 5 Poll for processing status API
  phrasing_intents:
  - id: RetrievePollState
    intent: Poll an upload for processing status
    question: Has my finalized file upload finished processing?
  phrasing_ops: 1
  slug: bynder-step-5-poll-for-processing-status-api
- baseURL: https://your-bynder-domainDefaultValue
  baseurl_source: declared
  description: This endpoint finalizes the upload after all chunks have been uploaded. You need to provide the file ID and details about the file, including its name, size, and the number of chunks it was split into
  name: Bynder Step 6 EITHER Save as a new asset API
  phrasing_intents:
  - id: Saveasanewasset
    intent: Save a chunked upload as a new asset
    question: How do I turn a finished chunked upload into a new asset?
  phrasing_ops: 1
  slug: bynder-step-6-either-save-as-a-new-asset-api
- baseURL: https://your-bynder-domainDefaultValue
  baseurl_source: declared
  description: The Step 6 OR Save uploaded file to existing asset API from Bynder — 1 operation(s) for step 6 or save uploaded file to existing asset.
  name: Bynder Step 6 OR Save uploaded file to existing asset API
  phrasing_intents:
  - id: SaveUploadedFileToExistingAsset
    intent: Save an uploaded file to an existing asset
    question: How do I attach a processed upload to an existing asset?
  phrasing_ops: 1
  slug: bynder-step-6-or-save-uploaded-file-to-existing-asset-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Metaproperty operations API from Bynder, for metaproperty operations.
  name: Bynder Metaproperty operations API
  slug: bynder-metaproperty-operations-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Options V1 API from Bynder, for options v1.
  name: Bynder Options V1 API
  slug: bynder-options-v1-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Search API from Bynder, for search.
  name: Bynder Search API
  slug: bynder-search-api
- baseURL: https://yourportal.bynder.com
  baseurl_source: declared
  description: The Specific metaproperty operations API from Bynder, for specific metaproperty operations.
  name: Bynder Specific metaproperty operations API
  slug: bynder-specific-metaproperty-operations-api
artifact_total: 174
asyncapis:
- description: ''
  name: Bynder Webhooks
  slug: bynder-webhooks
collections:
- collection_type: open
  name: Access Rights and Optiops API
  slug: open-bynder-access-rights-and-options-v4
- collection_type: open
  name: Access Rights API
  slug: open-bynder-access-rights-v4
- collection_type: open
  name: Account API
  slug: open-bynder-account-v4
- collection_type: open
  name: Analytics API
  slug: open-bynder-analytics
- collection_type: open
  name: Antivirus API
  slug: open-bynder-antivirus
- collection_type: open
  name: Download API
  slug: open-bynder-asset-download
- collection_type: open
  name: Upload Assets API
  slug: open-bynder-asset-upload
- collection_type: open
  name: Asset Usage API
  slug: open-bynder-asset-usage-v4
- collection_type: open
  name: Asset Management API
  slug: open-bynder-asset-v4
- collection_type: open
  name: Automation Workflow API
  slug: open-bynder-automation-workflow-svc
- collection_type: open
  name: Adaptive Video Streaming API
  slug: open-bynder-avs
- collection_type: open
  name: Brands
  slug: open-bynder-brands-v4
- collection_type: open
  name: Brandstore API
  slug: open-bynder-brandstore
- collection_type: open
  name: Collections API
  slug: open-bynder-collections-v4
- collection_type: open
  name: Dynamic Asset Transformations API
  slug: open-bynder-dat
- collection_type: open
  name: Derivative Presets API
  slug: open-bynder-derivative-presets
- collection_type: open
  name: Groups
  slug: open-bynder-groups-v4
- collection_type: open
  name: Metaproperty Operations
  slug: open-bynder-metaproperty-v4
- collection_type: open
  name: Modern Stack File Upload
  slug: open-bynder-modern-stack-upload
- collection_type: open
  name: OAuth 2.0
  slug: open-bynder-oauth2
- collection_type: open
  name: Metaproperty Options API
  slug: open-bynder-options-v4
- collection_type: open
  name: Product Layer Metaproperties API
  slug: open-bynder-product-layer-v4
- collection_type: open
  name: Security Roles
  slug: open-bynder-securityroles-v4
- collection_type: open
  name: Similar Assets Search API
  slug: open-bynder-similar-assets
- collection_type: open
  name: Smartfilters API
  slug: open-bynder-smartfilter-v4
- collection_type: open
  name: Taxonomy
  slug: open-bynder-taxonomy-v1
- collection_type: open
  name: TEA - Public API
  slug: open-bynder-tea
- collection_type: open
  name: Trash API
  slug: open-bynder-trash-v4
- collection_type: open
  name: Users
  slug: open-bynder-users-v4
- collection_type: open
  name: Webhooks API
  slug: open-bynder-webhooks
- collection_type: open
  name: Workflow Campaigns API
  slug: open-bynder-wf-campaigns-v4
- collection_type: open
  name: Workflow Jobs API
  slug: open-bynder-wf-jobs-v4
- collection_type: open
  name: Workflow Metaproperties API
  slug: open-bynder-wf-metaproperties-v4
- collection_type: open
  name: Workflow Users and Groups API
  slug: open-bynder-wf-users-groups-v4
- collection_type: open
  name: Bynder API
  slug: open-bynder
common:
- group: commercial
  href: https://artifacts.apis.io/bynder/finops/bynder-finops.yml
  title: ''
  type: FinOps
  url: finops/bynder-finops.yml
- group: design
  href: https://artifacts.apis.io/bynder/rules/bynder-rules.yml
  title: ''
  type: Spectral
  url: rules/bynder-rules.yml
- group: design
  href: https://artifacts.apis.io/bynder/json-ld/bynder-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bynder-context.jsonld
- group: design
  href: https://artifacts.apis.io/bynder/vocabulary/bynder-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bynder-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/bynder/lifecycle/bynder-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/bynder-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/bynder/overlays/bynder-access-rights-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bynder-access-rights-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/bynder/mcp/bynder-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/bynder-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/bynder/mcp/bynder-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bynder-mcp.yml
- group: other
  href: https://artifacts.apis.io/bynder/hosts/bynder-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bynder-hosts.yml
- group: build
  href: https://artifacts.apis.io/bynder/integrations/bynder-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/bynder-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bynder/vendors/bynder-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bynder-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://community.bynder.com/member/register
- group: other
  href: https://artifacts.apis.io/bynder/capabilities/bynder-capability-edges.yml
  title: Bynder Business Capability Map
  type: CapabilityMap
  url: capabilities/bynder-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.bynder.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.bynder.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://api.bynder.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://api.bynder.com/docs/getting-started
- group: company
  title: ''
  type: Website
  url: https://www.bynder.com
- group: company
  title: ''
  type: Blog
  url: https://www.bynder.com/en/blog/
- group: company
  title: ''
  type: BlogFeed
  url: https://www.bynder.com/en/blog/rss.xml
- group: operate
  title: ''
  type: Support
  url: https://support.bynder.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.bynder.com/hc/en-us
- group: operate
  title: ''
  type: Community
  url: https://community.bynder.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Bynder
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bynder
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bynder.com/en/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bynder.com/en/legal/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bynder.com/en/legal/privacy-policy/
- group: build
  href: https://artifacts.apis.io/bynder/collections/bynder.postman_collection.json
  title: ''
  type: Postman
  url: collections/bynder.postman_collection.json
- group: build
  title: ''
  type: PostmanCollection
  url: https://dam.bynder.com/m/5f2d178f1d6308bf/original/Bynder-Postman-Collection.json
- group: operate
  href: https://artifacts.apis.io/bynder/changelog/bynder-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bynder-changelog.yml
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://api.bynder.com/changelog/2025
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bynder.com
- group: design
  href: https://artifacts.apis.io/bynder/lifecycle/bynder-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bynder-lifecycle.yml
- group: operate
  title: ''
  type: SLA
  url: https://www.bynder.com/en/legal/service-level-agreement-v12/
- group: auth
  href: https://artifacts.apis.io/bynder/authentication/bynder-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bynder-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bynder/scopes/bynder-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bynder-scopes.yml
- group: design
  href: https://artifacts.apis.io/bynder/conventions/bynder-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bynder-conventions.yml
- group: design
  href: https://artifacts.apis.io/bynder/errors/bynder-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bynder-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bynder/data-model/bynder-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bynder-data-model.yml
- group: operate
  href: https://artifacts.apis.io/bynder/rate-limits/bynder-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bynder-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bynder/plans/bynder-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bynder-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bynder/conformance/bynder-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bynder-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.bynder.com/
- group: auth
  href: https://artifacts.apis.io/bynder/security/bynder-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bynder-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://www.bynder.com/en/legal/responsible-disclosure-policy/
- group: auth
  href: https://artifacts.apis.io/bynder/security/bynder-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bynder-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bynder/security/bynder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bynder-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bynder/well-known/bynder-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bynder-security.txt
- group: agent
  href: https://artifacts.apis.io/bynder/well-known/bynder-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bynder-well-known.yml
- group: agent
  href: https://artifacts.apis.io/bynder/llms/bynder-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bynder-llms.txt
- group: build
  href: https://artifacts.apis.io/bynder/packages/bynder-packages.yml
  title: ''
  type: Packages
  url: packages/bynder-packages.yml
- group: build
  href: https://artifacts.apis.io/bynder/packages/bynder-packages.yml
  title: ''
  type: SDKs
  url: packages/bynder-packages.yml
- group: build
  title: ''
  type: JavaScript SDK
  url: https://github.com/Bynder/bynder-js-sdk
- group: build
  title: ''
  type: PHP SDK
  url: https://github.com/Bynder/bynder-php-sdk
- group: build
  title: ''
  type: Python SDK
  url: https://github.com/Bynder/bynder-python-sdk
- group: build
  title: ''
  type: Java SDK
  url: https://github.com/Bynder/bynder-java-sdk
- group: build
  title: ''
  type: C# SDK
  url: https://github.com/Bynder/bynder-c-sharp-sdk
- group: design
  href: https://artifacts.apis.io/bynder/components/bynder-components.yml
  title: ''
  type: Components
  url: components/bynder-components.yml
- group: design
  href: https://artifacts.apis.io/bynder/asyncapi/bynder-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bynder-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/bynder/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/bynder/agentic-access/bynder-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bynder-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/bynder/terms/bynder-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bynder-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bynder/privacy/bynder-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bynder-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bynder/compliance/bynder-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bynder-compliance.yml
- group: other
  href: https://artifacts.apis.io/bynder/eligibility/bynder-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bynder-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bynder/data-license/bynder-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bynder-data-license.yml
- group: other
  href: https://artifacts.apis.io/bynder/regulatory/bynder-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/bynder-regulatory-posture.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.bynder.com/en/legal/privacy-policy/
- group: other
  title: ''
  type: Subprocessors
  url: https://www.bynder.com/en/legal/sub-processors-bynder/
- group: other
  title: ''
  type: AITransparency
  url: https://www.bynder.com/en/legal/artificial-intelligence-policy-v1/
created: '2026-05-11'
description: 'Bynder is a cloud-based digital asset management (DAM) platform used to store, organize, distribute and analyze brand and marketing assets. Its REST API is not one service but a federation of them behind each customer''s own portal domain: the /api/v4 asset bank (assets, collections, metaproperties, brands, tags, smart filters, users and security profiles), an /api/1 taxonomy and content-access layer, /v6 OAuth 2.0 authorization, /v7 upload, webhooks and antivirus services, /api/workflow campaigns and jobs, and /api/store Brandstore ordering. Bynder publishes 34 OpenAPI 3.1 definitions covering 156 operations through its own API registry, a dated changelog, a documentation llms.txt, first-party SDKs for JavaScript, Python, PHP, Java and C#, and an embeddable asset-picker component. Authentication is OAuth 2.0 with JWT bearer tokens, layered on top of named security roles that gate operations independently of scope.'
finops:
- has_sources: true
  method: derived
  name: Bynder Finops
  primary_unit: ''
  service_category: ''
  slug: bynder-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bynder.png
json_schemas:
- name: accessType
  property_count: 0
  slug: bynder-access-type
- name: ApiContentAccessMetapropertiesRequest
  property_count: 2
  slug: bynder-api-content-access-metaproperties-request
- name: ApiContentAccessMetapropertiesRequest1
  property_count: 1
  slug: bynder-api-content-access-metaproperties-request1
- name: ApiContentAccessMetapropertiesResponse
  property_count: 9
  slug: bynder-api-content-access-metaproperties-response
- name: ApiContentAccessMetapropertiesResponse1
  property_count: 2
  slug: bynder-api-content-access-metaproperties-response1
- name: ApiUploadInitResponse
  property_count: 4
  slug: bynder-api-upload-init-response
- name: ApiV4UploadResponse
  property_count: 8
  slug: bynder-api-v4-upload-response
- name: ApiV4UploadResponse1
  property_count: 7
  slug: bynder-api-v4-upload-response1
- name: ApiV7WebhooksPublicApiSubscriptionsRequest
  property_count: 5
  slug: bynder-api-v7-webhooks-public-api-subscriptions-request
- name: ApiV7WebhooksPublicApiSubscriptionsRequest1
  property_count: 2
  slug: bynder-api-v7-webhooks-public-api-subscriptions-request1
- name: ApiV7WebhooksPublicApiSubscriptionsRequest2
  property_count: 2
  slug: bynder-api-v7-webhooks-public-api-subscriptions-request2
- name: ApiV7WebhooksPublicApiSubscriptionsResponse
  property_count: 1
  slug: bynder-api-v7-webhooks-public-api-subscriptions-response
- name: AutomationWorkflowActionsResponse
  property_count: 1
  slug: bynder-automation-workflow-actions-response
- name: AutomationWorkflowConditionsResponse
  property_count: 2
  slug: bynder-automation-workflow-conditions-response
- name: AutomationWorkflowRuleBody
  property_count: 3
  slug: bynder-automation-workflow-rule-body
- name: AutomationWorkflowTriggersResponse
  property_count: 1
  slug: bynder-automation-workflow-triggers-response
- name: CreateAutomationWorkflowRuleResponse
  property_count: 8
  slug: bynder-create-automation-workflow-rule-response
- name: DocumentContentBody
  property_count: 1
  slug: bynder-document-content-body
- name: EditAutomationWorkflowRuleBody
  property_count: 3
  slug: bynder-edit-automation-workflow-rule-body
- name: ListAutomationWorkflowRulesResponse
  property_count: 2
  slug: bynder-list-automation-workflow-rules-response
- name: ListOptionsOutput
  property_count: 2
  slug: bynder-list-options-output
- name: PublicLinks
  property_count: 3
  slug: bynder-public-links
- name: SingleRuleAutomationWorkflowResponse
  property_count: 10
  slug: bynder-single-rule-automation-workflow-response
- name: UpdateStatusAutomationWorkflowRuleBody
  property_count: 1
  slug: bynder-update-status-automation-workflow-rule-body
- name: User
  property_count: 16
  slug: bynder-user
jsonld:
- class_count: 56
  name: Bynder Context
  property_count: 104
  slug: bynder-context
layout: provider
mcp_servers:
- description: Bynder's first-party, hosted MCP server. It connects AI clients (Claude, GitHub Copilot, ChatGPT, Gemini, CLI tools) to a customer's Bynder DAM portal for asset search and retrieval and, where the org
  name: Bynder MCP
  slug: bynder-mcp
modified: '2026-11-17'
name: Bynder
nav: Providers
network: true
overview: 'Bynder publishes 45 API contracts, indexed on the [APIs.io](https://apis.io/) network as 95 APIs, including Access rights API, Account API, Asset Usage API, and 92 more. Tagged areas include Digital Asset Management, Brand Management, Content Management, Marketing, and Asset Workflow.


  The Bynder catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Bynder''s developer surface includes signup flow, documentation, API reference, getting-started guide, engineering blog, support, pricing, and 64 more developer resources.'
plans:
- name: Bynder Plans Pricing
  plan_count: 1
  slug: bynder-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 1
  name: Bynder Rate Limits
  slug: bynder-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Bynder API Rules
  rule_count: 56
  severity_counts:
    error: 31
    hint: 0
    info: 10
    warn: 15
  slug: bynder-rules
scopes:
- name: Bynder Scopes
  scope_count: 29
  slug: bynder-scopes
  summary_line: 29 scopes · authorizationCode/clientCredentials
score:
  band: exemplar
  composite: 75.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.73
      facet: regulatory
      mean: 15.1
      score: 53.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 70.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.41
  coverage:
    artifact_dirs: 48
    catalog_earned: 81.8
    catalog_earned_first_party: 16.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 79.0
    developer_ergonomics: 68.0
    discoverability: 73.3
    operational_transparency: 81.0
  previous_composite: 75.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 56.3
      derived: 0
      marker_coverage: 89.5
      total: 95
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
    score: 0.0
screenshot: https://apis.io/screenshots/bynder/bynder-2026-06-20T173826.png
security:
- kind: authentication
  name: Bynder Authentication
  slug: bynder-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Bynder Domain Security
  slug: bynder-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bynder Vulnerability Disclosure
  slug: bynder-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Bynder Trust Center
  slug: bynder-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27018, HIPAA, GDPR
skill_count: 6
skills:
- name: bynder-authenticate
  slug: bynder-authenticate
  url: https://artifacts.apis.io/bynder/skills/bynder-authenticate.md
- name: bynder-curate-collection
  slug: bynder-curate-collection
  url: https://artifacts.apis.io/bynder/skills/bynder-curate-collection.md
- name: bynder-find-and-download-asset
  slug: bynder-find-and-download-asset
  url: https://artifacts.apis.io/bynder/skills/bynder-find-and-download-asset.md
- name: bynder-run-workflow-job
  slug: bynder-run-workflow-job
  url: https://artifacts.apis.io/bynder/skills/bynder-run-workflow-job.md
- name: bynder-subscribe-to-events
  slug: bynder-subscribe-to-events
  url: https://artifacts.apis.io/bynder/skills/bynder-subscribe-to-events.md
- name: bynder-upload-asset
  slug: bynder-upload-asset
  url: https://artifacts.apis.io/bynder/skills/bynder-upload-asset.md
slug: bynder
tags:
- Digital Asset Management
- Brand Management
- Content Management
- Marketing
- Asset Workflow
- Metadata
- Content Operations
- Media
- Analytics
website: https://www.bynder.com
---
