---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    openapi_examples: verified
    operation_distinctiveness: mostly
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
  score: 32.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 157
  human_in_the_loop: 1
  name: MediaValet Agentic Access
  operation_count: 312
  slug: mediavalet-agentic-access
  summary_line: 312 operations · 157 acting · 1 human-in-the-loop
api_count: 11
apis:
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Core digital asset objects, their media files, renditions, versions, comments, history, faces and video clips. The centre of the MediaValet data model. 54 operations.
  name: MediaValet Assets API
  phrasing_intents:
  - id: checkInAsset
    intent: Check in an uploaded asset
    question: How do I check in an uploaded file so it shows up in the library?
  - id: updateCheckedInAsset
    intent: Update a checked-in asset
    question: Can I change the status or comment on an asset after it's checked in?
  - id: assetsGetFacesInAsset
    intent: List the faces detected in an asset
    question: Which faces were detected in a particular asset?
  - id: retrieveVideoClip
    intent: Get a video clip inside an asset
    question: How do I retrieve a specific clip from a video asset?
  - id: retrieveAssetRelatedAssets
    intent: List assets related to an asset
    question: Which assets are related to a given asset?
  - id: createAssociationWithAssetAndRelatedAssets
    intent: Add related assets to an asset
    question: How do I link other assets to an asset as related?
  - id: retrieveVideoIntelligenceLimits
    intent: Check video intelligence limits and usage
    question: What are the video intelligence limits for my account?
  - id: retrieveAssetMetadata
    intent: Get metadata for an asset
    question: How do I retrieve the metadata for an asset?
  phrasing_ops: 54
  slug: mediavalet-assets-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Hierarchical categories (folders) that organize assets and carry the permission sets granted to user groups. 18 operations.
  name: MediaValet Categories API
  phrasing_intents:
  - id: retrieveFolderAssets
    intent: List assets in a folder
    question: Which assets are in a particular folder?
  - id: retrieveCategoryAssets
    intent: List assets in a category
    question: What assets belong to a given category?
  - id: retrieveCategoryAssetsBasicInformation
    intent: Get basic info for category assets
    question: Can I get just the basic details of the assets in a category?
  - id: retrieveCategories
    intent: List library categories
    question: What categories exist in my library?
  - id: createCategory
    intent: Create a category
    question: How do I create a new category in the library?
  - id: retrieveRootSubCategories
    intent: List root-level subcategories
    question: Which subcategories sit at the root of the category tree?
  - id: retrieveFolders
    intent: Get a folder's details
    question: What are the details of a specific folder?
  - id: retrieveCategory
    intent: Get a category's details
    question: What are the details of a specific category?
  phrasing_ops: 18
  slug: mediavalet-categories-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Users, their profiles, permissions, entitlements and public self-registration. 18 operations.
  name: MediaValet Users API
  phrasing_intents:
  - id: retrieveUsers
    intent: List users in the library
    question: Who are all the users in my MediaValet library?
  - id: createUser
    intent: Create a user in the library
    question: How do I add a new user to the library?
  - id: retrieveCurrentUser
    intent: Get the current user's details
    question: What are the details of the user I'm logged in as?
  - id: updateCurrentUser
    intent: Update the current user's details
    question: How do I change my own user profile details?
  - id: retrieveUser
    intent: Get a user's details by ID
    question: How do I look up one user's details by their user ID?
  - id: updateUser
    intent: Replace a user's details
    question: How do I overwrite a user's profile with a full set of new values?
  - id: removeUser
    intent: Remove a user
    question: How do I delete a user from the library?
  - id: updateUser2
    intent: Patch a user's details
    question: How do I change just a user's phone number without resending the whole profile?
  phrasing_ops: 18
  slug: mediavalet-users-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Lightboxes — user-curated collections of assets that can be shared by share code. 15 operations.
  name: MediaValet Lightbox API
  phrasing_intents:
  - id: retrieveLightboxAssets
    intent: List the assets in a lightbox
    question: Which assets are in a particular lightbox?
  - id: createLightboxAssociationWithAssets
    intent: Add assets to a lightbox
    question: How do I add several assets to a lightbox at once?
  - id: removeAssetsFromLightbox
    intent: Remove assets from a lightbox
    question: How do I take assets out of a lightbox?
  - id: retrieveLightboxesForApproval
    intent: List lightboxes awaiting approval
    question: Which lightboxes are waiting for approval?
  - id: returnAllPoliciesOfALightbox
    intent: List a lightbox's policies
    question: What policies apply to a lightbox?
  - id: lightboxUpdateLightboxPolicies
    intent: Change a lightbox's policies
    question: How do I change who can view or edit a lightbox?
  - id: retrieveLightboxes
    intent: List all lightboxes
    question: What lightboxes exist in my account?
  - id: createLightbox
    intent: Create a lightbox
    question: How do I create a new lightbox?
  phrasing_ops: 15
  slug: mediavalet-lightbox-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Third-party integration registration — apps, allowed origins for iframe embedding, subscriptions, users and entitlements. 12 operations.
  name: MediaValet Integrations API
  phrasing_intents:
  - id: listWhitelistedOriginsForAnIntegration
    intent: List allowed origins for an integration
    question: Which origins are whitelisted for my third-party integration?
  - id: whitelistAnOriginForAnIntegration
    intent: Add an origin to an integration's allowlist
    question: How do I let a new domain embed my third-party integration?
  - id: removeOneOrMoreAllowedOrigins
    intent: Remove origins from an integration's allowlist
    question: How do I stop a domain from embedding my integration?
  - id: deleteAThirdPartyIntegration
    intent: Delete a third-party integration
    question: How do I remove a third-party integration I registered?
  - id: listYourTenantSIntegrations
    intent: List all integrations in my tenant
    question: What integrations are registered to my tenant?
  - id: registerANewThirdPartyIntegration
    intent: Register a third-party integration
    question: How do I register a new third-party integration?
  - id: renameAThirdPartyIntegration
    intent: Rename a third-party integration
    question: Can I rename a third-party integration?
  - id: getActiveSubscriptionForAnIntegration
    intent: Get an integration's active subscription
    question: What subscription is active for an integration?
  phrasing_ops: 12
  slug: mediavalet-integrations-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Chunked ingest of new files and new asset versions into a library, via MediaValet-issued Azure blob upload URLs. 11 operations.
  name: MediaValet Uploads API
  phrasing_intents:
  - id: completeUpload
    intent: Complete an uploaded asset
    question: How do I finish uploading a file so it shows up as an asset?
  - id: updateAsset
    intent: Update an existing asset
    question: Can I change the metadata of an asset I already uploaded?
  - id: createAsset2
    intent: Create an asset from a file
    question: How do I upload a new file and create an asset from it?
  - id: validateUploads
    intent: Validate a batch of uploads
    question: Can I check several uploads for errors before saving them?
  - id: createAssetAssociationWithKeywords
    intent: Add keywords to an asset
    question: How do I tag an asset with keywords?
  - id: createAssetAttributes2
    intent: Add attributes to an asset
    question: Can I attach attributes like brand or product to an asset?
  - id: createAssetAssociationWithCategories
    intent: Add an asset to categories
    question: How do I put an asset into a category?
  - id: createAssetAssociationWithLightbox
    intent: Add an asset to a lightbox
    question: How do I add an asset to a lightbox?
  phrasing_ops: 11
  slug: mediavalet-uploads-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Custom metadata attribute definitions, their data types (including the Status type added in API version 1.1) and embedded-data mappings. 10 operations.
  name: MediaValet Attributes API
  phrasing_intents:
  - id: retrieveAttributes
    intent: List attributes in a library
    question: What attributes are defined in my MediaValet library?
  - id: createAttribute
    intent: Create an attribute
    question: How do I add a new metadata attribute to a library?
  - id: retrieveAttributeByID
    intent: Get an attribute by ID
    question: What type and options does a specific attribute have?
  - id: updateAttributes
    intent: Update an attribute
    question: How do I rename an existing attribute?
  - id: removeAttribute
    intent: Delete an attribute
    question: How do I remove an attribute from a library?
  - id: retrieveAttributesEmbeddedDataTypes
    intent: List embedded data types
    question: What embedded data types can attributes be mapped to?
  - id: retrieveAttributesDataTypes
    intent: List attribute data types
    question: What data types can attributes have, like text or number?
  - id: retrieveCascadingAttributes
    intent: List cascading attributes
    question: Which attributes cascade their values to other attributes?
  phrasing_ops: 10
  slug: mediavalet-attributes-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Usage and activity reporting across the library. 10 operations.
  name: MediaValet Reports API
  phrasing_intents:
  - id: retrieveReportTypes
    intent: List report types
    question: Which report types can I request?
  - id: retrieveReport
    intent: Run a report
    question: How do I run a report of a given type?
  - id: retrieveReports
    intent: List reports of a type
    question: Can I list all reports of one type?
  - id: retrieveUsersReport
    intent: Report on users
    question: How do I get a report on users?
  - id: retrieveGroupsReport
    intent: Report on groups
    question: How do I get a report on groups?
  - id: retrieveUsersAssetsReport
    intent: Report on a user's assets
    question: How do I get a report of one user's assets?
  - id: retrieveUserGroupsReport
    intent: Get user group reports
    question: Which users are in a particular group?
  - id: retrieveUserGroupAssetsReport
    intent: List a user's stored assets
    question: What assets has a user stored in a group?
  phrasing_ops: 10
  slug: mediavalet-reports-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Asset download requests, packaged downloads and download presets. 9 operations.
  name: MediaValet Downloads API
  phrasing_intents:
  - id: retrieveDownloads
    intent: List all downloads
    question: Which downloads have been created in MediaValet?
  - id: createDownloadById
    intent: Create a download from a batch of attributes
    question: How do I create a download from a list of attribute IDs?
  - id: retrieveDownloadDetailedInformation
    intent: Get a download's details
    question: What are the details of one specific download?
  - id: createANewDownloadById
    intent: Create a download by id
    question: How do I create a download for a specific id?
  - id: removeDownload
    intent: Remove a download
    question: How do I delete a download?
  - id: downloadsGetImmediateDownloadAsync
    intent: Start an immediate download of assets
    question: How do I kick off an immediate download of several assets?
  - id: validateDownload
    intent: Validate a download
    question: Can I check a download is valid before starting it?
  - id: downloadsGetAssetUrlsForDownloadAsync
    intent: Get download URLs for assets
    question: How do I get the download URLs for a batch of assets?
  phrasing_ops: 9
  slug: mediavalet-downloads-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: In-product notifications and notification preferences. 9 operations.
  name: MediaValet Notification API
  phrasing_intents:
  - id: notificationGetAssetFollowers
    intent: List who follows an asset
    question: Who is following a particular asset in MediaValet?
  - id: notificationGetInAppNotifications
    intent: List in-app notifications
    question: What in-app notifications do I have?
  - id: notificationMarkAllInAppNotificationAsRead
    intent: Mark all in-app notifications as read
    question: How do I mark every in-app notification as read at once?
  - id: notificationMarkInAppNotificationAsRead
    intent: Mark one in-app notification as read
    question: Can I mark a single in-app notification as read?
  - id: notificationSendNotificationAsync
    intent: Send an in-app notification to users
    question: How do I send a notification to a group of users?
  - id: notificationSearchUsersAndUserGroups
    intent: Search users and user groups for notifications
    question: How do I find a user or user group to notify?
  - id: notificationFollowAssetAsync
    intent: Follow an asset for notifications
    question: How do I start getting notifications when an asset is updated?
  - id: createVideoIntelligenceTrialRequest
    intent: Start a video intelligence trial
    question: How do I start a trial of the video intelligence feature?
  phrasing_ops: 9
  slug: mediavalet-notification-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Sharing of assets and lightboxes with external recipients by share code. 9 operations.
  name: MediaValet Sharing API
  phrasing_intents:
  - id: retrieveSharedAssetInformation
    intent: Get information about a shared asset link
    question: What does a public share link contain about the assets it holds?
  - id: retrieveSharedAssets
    intent: List the assets in a shared link
    question: Which images or videos are included in a shared asset link?
  - id: retrievesSharedAssetSRenditionTypesByShareCode
    intent: List rendition kinds available for a share
    question: What image sizes or formats can I download from a shared link?
  - id: retrieveSharedAsset
    intent: Get one asset from a shared link
    question: Can I fetch a single asset from a shared link by its ID?
  - id: retrievesSharedAssetSRenditionTypes
    intent: List rendition kinds for a shared asset
    question: What sizes and formats are available for one asset in a share?
  - id: retrieveSharedAssetSRendition
    intent: Get a specific rendition of a shared asset
    question: Can I download a specific size of an image from a shared link?
  - id: createShare
    intent: Share a set of assets by email
    question: How do I email a collection of images to someone from the DAM?
  - id: createShareForLightboxSet
    intent: Share a lightbox collection
    question: Can I share an entire lightbox as a collection?
  phrasing_ops: 9
  slug: mediavalet-sharing-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Server-side cropping of image assets, including reusable crop templates. 8 operations.
  name: MediaValet Crop API
  phrasing_intents:
  - id: retrieveCrop
    intent: Get a cropped image URL
    question: How do I get the URL of a cropped image?
  - id: retrieveCropTemplates
    intent: List crop templates
    question: What crop templates are available?
  - id: createCropTemplate
    intent: Create a crop template
    question: How do I save a custom crop size for reuse?
  - id: retrievePredefinedCropTemplates
    intent: List predefined crop templates
    question: Which crop ratios are predefined?
  - id: updateCropTemplate
    intent: Update a crop template
    question: How do I change an existing crop template?
  - id: removeCropTemplate
    intent: Delete a crop template
    question: How do I delete a custom crop template?
  - id: createCrop
    intent: Crop an asset at an offset
    question: How do I crop an image to a specific rectangle?
  - id: createCropFromTemplate
    intent: Crop an asset using a template
    question: How do I crop an image using a saved crop template?
  phrasing_ops: 8
  slug: mediavalet-crop-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Person and face recognition records used to tag the people appearing in assets. 8 operations.
  name: MediaValet Persons API
  phrasing_intents:
  - id: personsGetPersonsInCategoryAsync
    intent: List all people in a category
    question: Who are the people tagged in a particular category?
  - id: retrieveFacesInMostViewedAssets
    intent: Get people faces from the most-viewed assets
    question: Which people were most often seen in my most-viewed assets?
  - id: personsGetIdentifiedPersonsInCategoryAsync
    intent: List identified people in a category
    question: Which people in a category have been identified by face recognition?
  - id: personsGetUnidentifiedPersonsInCategoryAsync
    intent: List unidentified people in a category
    question: Who are the people in a category that face recognition hasn't identified yet?
  - id: retrieveFacesOfRecentlyUploadedAssets
    intent: Get people faces from recently uploaded assets
    question: Who appears in assets my team just uploaded?
  - id: personsGetIdentifiedPersons
    intent: Search identified people across the library
    question: How do I search the library for people who have been identified by face recognition?
  - id: personsGetUnidentifiedPersons
    intent: Search unidentified people across the library
    question: How do I find people in the library that face recognition hasn't identified yet?
  - id: updatePersonName
    intent: Rename a person
    question: How do I change the name stored for a person?
  phrasing_ops: 8
  slug: mediavalet-persons-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: SkyHOOK webhook and Azure Event Grid subscription management for MediaValet events. 5 operations.
  name: MediaValet Webhooks API
  phrasing_intents:
  - id: createWebhookSubscription
    intent: Subscribe to Skyhook events
    question: How do I get notified when a file is uploaded to Skyhook?
  - id: updateWebhookSubscription
    intent: Update a Skyhook subscription
    question: How do I change the events a Skyhook subscription listens to?
  - id: deleteSubscription
    intent: Delete a Skyhook subscription
    question: How do I stop Skyhook notifications for good?
  - id: getSubscription
    intent: List my Skyhook subscriptions
    question: Which Skyhook webhook subscriptions do I have?
  - id: getEventsTypes
    intent: List Skyhook event types
    question: What event types can I subscribe to?
  phrasing_ops: 5
  slug: mediavalet-webhooks-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Authorization and permission checks for the calling user. 3 operations.
  name: MediaValet Authorization API
  phrasing_intents:
  - id: returnAllPoliciesForALibraryBasedOnAuthenticatedUser
    intent: List the library's policies
    question: Which policies apply to the library I'm signed in to?
  - id: createOrRemovePolicies
    intent: Add or remove library policies
    question: How do I add a new policy to a library?
  - id: getAllResourcesThatHaveAtLeastOneExplicitPolicyDefined
    intent: List resources with explicit policies
    question: Which assets have an explicit policy set on them?
  phrasing_ops: 3
  slug: mediavalet-authorization-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: The controlled keyword vocabulary and per-asset tagging, with keyword approval workflow. 3 operations.
  name: MediaValet Keywords API
  phrasing_intents:
  - id: retrieveKeywords
    intent: List all keywords in the library
    question: What keywords are available in my MediaValet library?
  - id: createKeyword
    intent: Add a new keyword to the library
    question: How do I add a new keyword like Product Category?
  - id: updateKeyword
    intent: Rename or change a keyword
    question: How do I rename an existing keyword?
  phrasing_ops: 3
  slug: mediavalet-keywords-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Search across the library, including the filter and facet grammar. 3 operations.
  name: MediaValet Searches API
  phrasing_intents:
  - id: retrieveMostViewedAssets
    intent: List most-viewed assets
    question: Which assets have been viewed most in MediaValet?
  - id: retrieveFacets
    intent: Get the facets for a search
    question: What search facets can I use to filter assets by metadata?
  - id: retrieveRecentlyUploadedAssets
    intent: List recently uploaded assets
    question: Which assets were uploaded most recently?
  phrasing_ops: 3
  slug: mediavalet-searches-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Library and account configuration. 2 operations.
  name: MediaValet Config API
  phrasing_intents:
  - id: retrieveCognitiveConfiguration
    intent: Get the cognitive tag configuration
    question: What settings does MediaValet use for cognitive tagging?
  - id: retrieveRenditionKinds
    intent: List supported rendition kinds
    question: Which rendition kinds can I request for media?
  phrasing_ops: 2
  slug: mediavalet-config-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: The hypermedia entry point and the bulk batching endpoint. 2 operations.
  name: MediaValet Home API
  phrasing_intents:
  - id: retrieveJsonHomeDocument
    intent: Get the API's discoverable endpoints
    question: Which endpoints does the MediaValet API expose to me?
  - id: homeBulk
    intent: Send a bulk request to the home endpoint
    question: Can I send several requests to the home endpoint in one call?
  phrasing_ops: 2
  slug: mediavalet-home-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Branded Portals — externally shareable, branded views onto a subset of the library.
  name: MediaValet Branded Portals API
  phrasing_intents:
  - id: retrieveBrandedPortals
    intent: List branded portals
    question: Which branded portals exist in my MediaValet account?
  - id: createBrandedPortal
    intent: Create a branded portal
    question: How do I create a branded portal with its own host and path?
  - id: searchBrandedPortalAssets
    intent: Search assets in a branded portal
    question: How do I search assets across all branded portals?
  - id: retrieveBrandedPortal
    intent: Get one branded portal
    question: What are the settings of a specific branded portal?
  - id: removeBrandedPortal
    intent: Delete a branded portal
    question: How do I delete a branded portal?
  - id: retrieveLiveBrandedPortal
    intent: Open a live branded portal
    question: How do I open a branded portal by its host and path?
  - id: getAllPoliciesOfABrandedportals
    intent: List a branded portal's policies
    question: What policies apply to a branded portal?
  - id: updatesPolicyOfBrandedPortal
    intent: Update a branded portal's policies
    question: How do I add or remove policies on a branded portal?
  phrasing_ops: 46
  slug: mediavalet-brandedportals-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Introductory and help resources served by the API.
  name: MediaValet Introduction And Help API
  phrasing_intents:
  - id: retrieveIntroductionAndHelp
    intent: Get the onboarding introduction and help assets
    question: What welcome assets introduce new users to the DAM?
  phrasing_ops: 1
  slug: mediavalet-introductionandhelp-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Groupings of controlled-vocabulary keywords.
  name: MediaValet Keyword Groups API
  phrasing_intents:
  - id: retrieveAllKeywordGroups
    intent: List keyword groups in the library
    question: What keyword groups exist in my MediaValet library?
  - id: createAKeywordGroup
    intent: Create a keyword group
    question: How do I create a new keyword group for my library?
  - id: retrieveKeywordGroupsByParentKeywordGroupId
    intent: List sub-groups of a keyword group
    question: Which keyword groups sit under a given parent keyword group?
  - id: removeKeywordGroup
    intent: Delete a keyword group
    question: How do I delete a keyword group from my library?
  - id: updateKeywordGroup
    intent: Update a keyword group
    question: How do I rename or re-parent an existing keyword group?
  phrasing_ops: 5
  slug: mediavalet-keywordgroups-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Version 2 of the usage and activity reporting surface.
  name: MediaValet Reports V2 API
  phrasing_intents:
  - id: retrieveAListOfAllAvailableReports
    intent: List available reports
    question: Which reports can I generate from MediaValet?
  - id: retrieveAnEmbedTokenForTheSpecifiedReport
    intent: Get an embed token for a report
    question: How do I embed a report in a dashboard?
  phrasing_ops: 2
  slug: mediavalet-reportsv2-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Groupings of custom metadata attributes.
  name: MediaValet Attribute Groups API
  phrasing_intents:
  - id: getsAllAttributeGroupsForTheCurrentLibrary
    intent: List attribute groups in the library
    question: What attribute groups exist in my MediaValet library?
  - id: createsANewAttributeGroup
    intent: Create an attribute group
    question: How do I create a new attribute group?
  - id: getsTheDetailsOfASpecificAttributeGroupByID
    intent: Get an attribute group by ID
    question: How do I look up one attribute group by its ID?
  - id: deletesAnAttributeGroup
    intent: Delete an attribute group
    question: Can I delete an attribute group I no longer use?
  - id: attributeGroupsUpdateAttributeGroupAsync
    intent: Update an attribute group
    question: How do I rename or reorder an existing attribute group?
  - id: getsAllAttributesForASpecificAttributeGroupByID
    intent: List attributes in an attribute group
    question: Which attributes are in a given attribute group?
  phrasing_ops: 6
  slug: mediavalet-attribute-groups-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Direct/CDN links to assets and renditions for external distribution.
  name: MediaValet Direct Links API
  phrasing_intents:
  - id: retrieveDirectLinks
    intent: Export direct links as a zip
    question: Can I download all direct links as a zip file?
  - id: retrieveDirectLinks2
    intent: Get direct links for an asset
    question: What direct links exist for one asset?
  - id: createADirectLink
    intent: Create a direct link to an asset
    question: How do I generate a direct link to an asset or one of its renditions?
  - id: listAllDirectLinks
    intent: List all direct links in the library
    question: Which direct links exist across my whole library?
  - id: retrievesCDNReportForAGivenTimePeriod
    intent: Get a CDN report for a time period
    question: Can I get a CDN report of direct link usage for a date range?
  - id: activateAllDirectLinks
    intent: Activate all direct links on an asset
    question: How do I turn on every direct link for an asset at once?
  - id: deactivateAllDirectLinks
    intent: Deactivate all direct links on an asset
    question: Can I pause every direct link on an asset in one request?
  - id: archiveDirectLink
    intent: Archive a direct link
    question: How do I archive a direct link so it's no longer accessible?
  phrasing_ops: 12
  slug: mediavalet-direct-links-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Organizational units (libraries) and their configuration.
  name: MediaValet Org unit API
  phrasing_intents:
  - id: retrieveOrgUnitInformationById
    intent: Get an organizational unit's details
    question: What are the details of a specific organizational unit?
  - id: retrieveCurrentOrgUnitInformation
    intent: Get the current user's organizational unit
    question: Which organizational unit is the current user signed in to?
  - id: retrievesPortalsDetailsForCurrentOrgUnit
    intent: List the portals of my org unit
    question: What portals exist under my organizational unit?
  - id: retrieveCurrentOrgUnitLibrariesInformation
    intent: List the libraries in my org unit
    question: Which libraries belong to my organizational unit?
  - id: retrieveOrgUnitInformation
    intent: Get an org unit by its hostname
    question: How do I find an organizational unit when I only know its hostname?
  - id: retrieveCurrentLibrarySSkinColors
    intent: Get the current library's skin colors
    question: What colors are used for the current library's interface?
  - id: updateCurrentLibrarySSkinColors
    intent: Update the current library's skin colors
    question: How do I change the colors of the current library's interface?
  - id: retrieveCurrentLibrarySSkinColors2
    intent: Get a portal's skin colors
    question: What colors does a specific portal use?
  phrasing_ops: 15
  slug: mediavalet-org-unit-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Saved searches and their execution.
  name: MediaValet Saved Searches API
  phrasing_intents:
  - id: retrieveSavedSearches
    intent: List all saved searches
    question: Which saved searches do I have stored?
  - id: createSavedSearch
    intent: Save a new custom search
    question: How do I save a search so I can run it again?
  - id: retrievePinnedSavedSearches
    intent: List pinned saved searches
    question: Which saved searches are pinned to my dashboard?
  - id: retrieveSavedSearch
    intent: Get a saved search
    question: How do I view the query of one saved search?
  - id: removeSavedSearch
    intent: Delete a saved search
    question: How do I delete a saved search?
  - id: updateSavedSearch
    intent: Update a saved search
    question: Can I change the query of an existing saved search?
  - id: retrieveSavedSearchShares
    intent: List shares of a saved search
    question: Who has been shared a saved search?
  - id: createSavedSearch2
    intent: Share a saved search with users or groups
    question: How do I share a saved search with colleagues?
  phrasing_ops: 8
  slug: mediavalet-saved-searches-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: Terms and conditions acceptance.
  name: MediaValet Terms And Conditions API
  phrasing_intents:
  - id: retrieveTermsAndConditions
    intent: Get a domain's terms and conditions
    question: What are the terms and conditions for a MediaValet domain?
  phrasing_ops: 1
  slug: mediavalet-terms-and-conditions-api
- baseURL: https://api.mediavalet.com
  baseurl_source: declared
  description: User groups and group membership.
  name: MediaValet User Groups API
  phrasing_intents:
  - id: retrieveGroups
    intent: List user groups in an org unit
    question: Which user groups exist in my organizational unit?
  - id: createGroup
    intent: Create a user group with permissions
    question: How do I create a new user group with its own permissions?
  - id: retrieveGroupDetails
    intent: Get a user group's details
    question: What are the details of a specific user group?
  - id: retrieveGroupCategories
    intent: List categories a group has access to
    question: Which categories does a user group have access to?
  - id: updateGroupWithPatchOperations
    intent: Patch a group's categories
    question: Can I change which categories a group has access to with a list of operations?
  - id: updateGroup
    intent: Update a user group's permissions
    question: How do I give or revoke a group's library permissions?
  - id: removeGroup
    intent: Delete a user group
    question: How do I remove a user group and detach its permissions?
  phrasing_ops: 7
  slug: mediavalet-user-groups-api
artifact_total: 73
asyncapis:
- description: SkyHOOK is MediaValet's event subscription service. It delivers MediaValet asset, category, keyword and attribute events either directly to a subscriber-owned HTTPS endpoint (webhook) or into a privat
  name: MediaValet SkyHOOK Events
  slug: mediavalet-skyhook-asyncapi
collections:
- collection_type: open
  name: MediaValet Assets API
  slug: open-mediavalet-assets-api
- collection_type: open
  name: MediaValet AttributeGroups API
  slug: open-mediavalet-attribute-groups-api
- collection_type: open
  name: MediaValet Attributes API
  slug: open-mediavalet-attributes-api
- collection_type: open
  name: MediaValet Authorization API
  slug: open-mediavalet-authorization-api
- collection_type: open
  name: MediaValet BrandedPortals API
  slug: open-mediavalet-branded-portals-api
- collection_type: open
  name: MediaValet Categories API
  slug: open-mediavalet-categories-api
- collection_type: open
  name: MediaValet Config API
  slug: open-mediavalet-config-api
- collection_type: open
  name: MediaValet Crop API
  slug: open-mediavalet-crop-api
- collection_type: open
  name: MediaValet DirectLinks API
  slug: open-mediavalet-direct-links-api
- collection_type: open
  name: MediaValet Downloads API
  slug: open-mediavalet-downloads-api
- collection_type: open
  name: MediaValet Home API
  slug: open-mediavalet-home-api
- collection_type: open
  name: MediaValet Integrations API
  slug: open-mediavalet-integrations-api
- collection_type: open
  name: MediaValet IntroductionAndHelp API
  slug: open-mediavalet-introduction-and-help-api
- collection_type: open
  name: MediaValet KeywordGroups API
  slug: open-mediavalet-keyword-groups-api
- collection_type: open
  name: MediaValet Keywords API
  slug: open-mediavalet-keywords-api
- collection_type: open
  name: MediaValet Lightbox API
  slug: open-mediavalet-lightbox-api
- collection_type: open
  name: MediaValet Notification API
  slug: open-mediavalet-notification-api
- collection_type: open
  name: MediaValet OrgUnit API
  slug: open-mediavalet-org-unit-api
- collection_type: open
  name: MediaValet Persons API
  slug: open-mediavalet-persons-api
- collection_type: open
  name: MediaValet Reports API
  slug: open-mediavalet-reports-api
- collection_type: open
  name: MediaValet ReportsV2 API
  slug: open-mediavalet-reports-v2-api
- collection_type: open
  name: MediaValet SavedSearches API
  slug: open-mediavalet-saved-searches-api
- collection_type: open
  name: MediaValet Searches API
  slug: open-mediavalet-searches-api
- collection_type: open
  name: MediaValet Sharing API
  slug: open-mediavalet-sharing-api
- collection_type: open
  name: MediaValet TermsAndConditions API
  slug: open-mediavalet-terms-and-conditions-api
- collection_type: open
  name: MediaValet Uploads API
  slug: open-mediavalet-uploads-api
- collection_type: open
  name: MediaValet UserGroups API
  slug: open-mediavalet-user-groups-api
- collection_type: open
  name: MediaValet Users API
  slug: open-mediavalet-users-api
- collection_type: open
  name: MediaValet Webhooks API
  slug: open-mediavalet-webhooks-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.mediavalet.com/feed
- group: other
  href: https://artifacts.apis.io/mediavalet/capabilities/mediavalet-capability-edges.yml
  title: MediaValet Business Capability Map
  type: CapabilityMap
  url: capabilities/mediavalet-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mediavalet/agentic-access/mediavalet-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mediavalet-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mediavalet/authentication/mediavalet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mediavalet-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mediavalet/scopes/mediavalet-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mediavalet-scopes.yml
- group: design
  href: https://artifacts.apis.io/mediavalet/conventions/mediavalet-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mediavalet-conventions.yml
- group: design
  href: https://artifacts.apis.io/mediavalet/errors/mediavalet-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mediavalet-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mediavalet/lifecycle/mediavalet-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mediavalet-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/mediavalet/lifecycle/mediavalet-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/mediavalet-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/mediavalet/changelog/mediavalet-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mediavalet-changelog.yml
- group: design
  href: https://artifacts.apis.io/mediavalet/data-model/mediavalet-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mediavalet-data-model.yml
- group: design
  href: https://artifacts.apis.io/mediavalet/conformance/mediavalet-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mediavalet-conformance.yml
- group: auth
  href: https://artifacts.apis.io/mediavalet/conformance/mediavalet-conformance.yml
  title: ''
  type: Compliance
  url: conformance/mediavalet-conformance.yml
- group: start
  href: https://artifacts.apis.io/mediavalet/sandbox/mediavalet-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/mediavalet-sandbox.yml
- group: design
  href: https://artifacts.apis.io/mediavalet/components/mediavalet-components.yml
  title: ''
  type: Components
  url: components/mediavalet-components.yml
- group: build
  href: https://artifacts.apis.io/mediavalet/packages/mediavalet-packages.yml
  title: ''
  type: Packages
  url: packages/mediavalet-packages.yml
- group: agent
  href: https://artifacts.apis.io/mediavalet/mcp/mediavalet-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/mediavalet-mcp.yml
- group: docs
  href: https://artifacts.apis.io/mediavalet/asyncapi/mediavalet-skyhook-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/mediavalet-skyhook-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/mediavalet/asyncapi/mediavalet-skyhook-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/mediavalet-skyhook-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/mediavalet/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/mediavalet/overlays/mediavalet-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mediavalet-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/mediavalet/llms/mediavalet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mediavalet-llms.txt
- group: agent
  href: https://artifacts.apis.io/mediavalet/well-known/mediavalet-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mediavalet-well-known.yml
- group: other
  href: https://artifacts.apis.io/mediavalet/well-known/mediavalet-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/mediavalet-openid-configuration.json
- group: build
  href: https://artifacts.apis.io/mediavalet/collections/mediavalet-api.postman_collection.json
  title: ''
  type: Postman
  url: collections/mediavalet-api.postman_collection.json
- group: build
  href: https://artifacts.apis.io/mediavalet/collections/mediavalet-api.postman_collection.json
  title: ''
  type: PostmanCollection
  url: collections/mediavalet-api.postman_collection.json
- group: auth
  href: https://artifacts.apis.io/mediavalet/security/mediavalet-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mediavalet-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mediavalet/security/mediavalet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mediavalet-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/mediavalet/plans/mediavalet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mediavalet-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mediavalet/rate-limits/mediavalet-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mediavalet-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mediavalet/finops/mediavalet-finops.yml
  title: ''
  type: FinOps
  url: finops/mediavalet-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.mediavalet.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.mediavalet.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mediavalet.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mediavalet.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.mediavalet.com/getting-started
- group: start
  title: ''
  type: SignUp
  url: https://developer.mediavalet.com/signup
- group: start
  title: ''
  type: Login
  url: https://developer.mediavalet.com/signin
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mediavalet.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://support.mediavalet.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mediavalet.com/terms-and-condition
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mediavalet.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MediaValet
- group: company
  title: ''
  type: Blog
  url: https://www.mediavalet.com/blog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mediavalet
- group: commercial
  href: https://artifacts.apis.io/mediavalet/terms/mediavalet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mediavalet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mediavalet/privacy/mediavalet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mediavalet-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mediavalet/compliance/mediavalet-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mediavalet-compliance.yml
- group: other
  href: https://artifacts.apis.io/mediavalet/eligibility/mediavalet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mediavalet-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mediavalet/ai-preferences/mediavalet-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mediavalet-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mediavalet/data-license/mediavalet-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mediavalet-data-license.yml
created: '2026-07-05'
description: MediaValet is a cloud-native, Microsoft Azure-based digital asset management (DAM) platform for storing, organizing, governing, sharing and distributing an organization's images, videos, documents and other brand, campaign and product assets. Its Open API is a RESTful, JSON, hypermedia-driven service at https://api.mediavalet.com, fronted by Azure API Management and secured with BOTH an OAuth 2.0 / OpenID Connect bearer token (issuer https://iam.mediavalet.com) and a per-account Ocp-Apim-Subscription-Key. The published surface runs to 312 operations across 29 resources - assets, categories, attributes, keywords, uploads, users, user groups, branded portals, lightboxes, direct/CDN links, downloads, sharing, crops, persons, saved searches, reports, notifications, organizational units and third-party integrations - plus SkyHOOK, an event service that delivers CloudEvents 1.0 messages to a webhook or a private Azure Event Grid instance. API versions are selected per request with
  the x-mv-api-version header (1.0 default, 1.1, 1.2). MediaValet publishes no OpenAPI; its machine-readable contract is a Postman Collection v2.1.0 at docs.mediavalet.com, from which the definitions in this repo are derived. Access requires an existing MediaValet subscription and an approved Developer Portal account.
finops:
- has_sources: true
  method: derived
  name: MediaValet Finops
  primary_unit: ''
  service_category: ''
  slug: mediavalet-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mediavalet.png
layout: provider
modified: '2026-10-06'
name: MediaValet
nav: Providers
network: true
overview: 'MediaValet publishes 11 API contracts, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Assets API, Categories API, Users API, and 26 more. Tagged areas include Digital Asset Management, Media, Assets, Content, and Marketing.


  The MediaValet catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  MediaValet''s developer surface includes authentication, changelog, sandbox, documentation, API reference, getting-started guide, signup flow, and 44 more developer resources.'
plans:
- name: MediaValet Plans Pricing
  plan_count: 0
  slug: mediavalet-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: MediaValet Rate Limits
  slug: mediavalet-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: MediaValet API Rules
  rule_count: 67
  severity_counts:
    error: 56
    hint: 0
    info: 4
    warn: 7
  slug: mediavalet-rules
scopes:
- name: MediaValet Scopes
  scope_count: 7
  slug: mediavalet-scopes
  summary_line: 7 scopes · authorizationCode/clientCredentials/password
score:
  band: strong
  composite: 59.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 15.1
      score: 33.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.57
  coverage:
    artifact_dirs: 43
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 31.8
    contract_quality: 58.9
    developer_ergonomics: 65.7
    discoverability: 78.6
    operational_transparency: 33.3
  previous_composite: 59.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 29
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mediavalet/mediavalet-2026-08-07T172338.png
security:
- kind: authentication
  name: MediaValet Authentication
  slug: mediavalet-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: MediaValet Domain Security
  slug: mediavalet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: MediaValet Trust Center
  slug: mediavalet-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 5
skills:
- name: mediavalet-distribute-with-direct-links
  slug: mediavalet-distribute-with-direct-links
  url: https://artifacts.apis.io/mediavalet/skills/mediavalet-distribute-with-direct-links.md
- name: mediavalet-search-assets
  slug: mediavalet-search-assets
  url: https://artifacts.apis.io/mediavalet/skills/mediavalet-search-assets.md
- name: mediavalet-subscribe-to-events
  slug: mediavalet-subscribe-to-events
  url: https://artifacts.apis.io/mediavalet/skills/mediavalet-subscribe-to-events.md
- name: mediavalet-tag-and-describe-asset
  slug: mediavalet-tag-and-describe-asset
  url: https://artifacts.apis.io/mediavalet/skills/mediavalet-tag-and-describe-asset.md
- name: mediavalet-upload-asset
  slug: mediavalet-upload-asset
  url: https://artifacts.apis.io/mediavalet/skills/mediavalet-upload-asset.md
slug: mediavalet
tags:
- Digital Asset Management
- Media
- Assets
- Content
- Marketing
- Brand Management
- Cloud Storage
- Metadata
- Video
- Image
- Webhook
- Microsoft Azure
website: https://www.mediavalet.com
---
