---
access_model:
  confidence: medium
  label: Public docs, gated onboarding
  onboarding: unknown
  pricing: paid
  public: true
  source:
  - https://developer.goacoustic.com
  - https://www.acoustic.com/pricing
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
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 78
  human_in_the_loop: 1
  name: Acoustic Agentic Access
  operation_count: 187
  slug: acoustic-agentic-access
  summary_line: 187 operations · 78 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api-campaign-us-1.goacoustic.com/rest
  baseurl_source: declared
  description: REST API for the Acoustic Campaign (formerly Silverpop Engage) marketing automation platform, covering contact databases, relational tables, programs, contact sources, channels (push, SMS, in-app, ric
  name: Acoustic Campaign REST API
  slug: acoustic-campaign-rest-api
- description: The long-lived XML-over-HTTP API for Acoustic Campaign, inherited from Silverpop Engage. A single POST endpoint per regional pod accepts XML request documents for contact list management, recipient ma
  name: Acoustic Campaign XML API
  slug: acoustic-campaign-xml-api
- description: The GraphQL API for Acoustic Connect — the platform's contact, consent, audience, reference-set, product-catalog, product-performance and signal surface. A single POST endpoint at the region host root
  name: Acoustic Connect API
  slug: acoustic-connect-api
- description: Real-time personalization library and APIs for delivering optimized, tailored content to each visitor based on behavior and contextual data, with product catalog, recommendations, zones, geolocation a
  name: Acoustic Personalization
  slug: acoustic-personalization
- baseURL: https://content-us-1.content-cms.com/api/{tenantId}
  baseurl_source: declared
  description: The Administering user profiles API from Acoustic — 3 operation(s) for administering user profiles.
  name: Acoustic Administering user profiles API
  phrasing_intents:
  - id: getUserProfileV1UsersCurrentuser
    intent: Find the current user
    question: Who am I logged in as in Acoustic?
  - id: getUserProfileV1Users
    intent: List all users
    question: Who are all the users in the system?
  - id: postUserProfileV1Users
    intent: Add a new user
    question: How do I add a new user with roles?
  - id: getUserProfileV1UsersById
    intent: Get a user by ID
    question: What are the roles of a specific user?
  - id: putUserProfileV1UsersById
    intent: Update an existing user
    question: How do I change a user's roles?
  - id: deleteUserProfileV1UsersById
    intent: Delete a user
    question: How do I remove a user?
  phrasing_ops: 6
  slug: acoustic-administering-user-profiles-api
- baseURL: https://content-us-1.content-cms.com/api/{tenantId}
  baseurl_source: declared
  description: '## General Use the Content Asset service Rest APIs to work with assets. Assets are file types that are uploaded or created such as an image file, video file, or text that are used in content items. Yo'
  name: Acoustic Authoring assets API
  phrasing_intents:
  - id: getAuthoringV1Assets
    intent: List authoring assets
    question: What assets have been added to the authoring database?
  - id: postAuthoringV1Assets
    intent: Create an authoring asset
    question: How do I upload a file and create an asset for it in one step?
  - id: getAuthoringV1AssetsById
    intent: Get an authoring asset
    question: What are the details of a specific authoring asset?
  - id: deleteAuthoringV1AssetsById
    intent: Delete an authoring asset
    question: How do I permanently remove an authoring asset?
  - id: putAuthoringV1AssetsById
    intent: Update an authoring asset
    question: How do I change the path or tags on an existing authoring asset?
  - id: getAuthoringV1AssetsRecord
    intent: Get an authoring asset by path
    question: How do I find an authoring asset using its path?
  - id: postAuthoringV1AssetsByIdAnalyze
    intent: Run AI analysis on an asset
    question: How do I trigger AI tag analysis on an existing authoring asset?
  - id: postAuthoringV1AssetsByIdCreateDraft
    intent: Create a draft of an asset
    question: How do I create a draft of an existing authoring asset?
  phrasing_ops: 9
  slug: acoustic-authoring-assets-api
- baseURL: https://content-us-1.content-cms.com/api/{tenantId}
  baseurl_source: declared
  description: Use the Acoustic Content category authoring data service Rest APIs to work with category and taxonomy items.
  name: Acoustic Authoring categories API
  phrasing_intents:
  - id: getAuthoringV1Categories
    intent: List root taxonomies
    question: What root categories are defined in the authoring system?
  - id: postAuthoringV1Categories
    intent: Create a category
    question: How do I create a new category in the authoring system?
  - id: getAuthoringV1CategoriesById
    intent: Get a category
    question: What are the details of a specific category?
  - id: putAuthoringV1CategoriesById
    intent: Update a category
    question: How do I rename an existing category?
  - id: deleteAuthoringV1CategoriesById
    intent: Delete a category and its children
    question: How do I delete a category and everything under it?
  - id: getAuthoringV1CategoriesViewsByModified
    intent: List categories modified in a date range
    question: Which categories were changed between two dates?
  - id: getAuthoringV1CategoriesByIdChildren
    intent: List a category's children (v1)
    question: What child categories does a taxonomy have?
  - id: getAuthoringV2CategoriesByIdChildren
    intent: List a category's children (v2)
    question: How deep can I get into a category's children with the v2 endpoint?
  phrasing_ops: 9
  slug: acoustic-authoring-categories-api
- baseURL: https://content-us-1.content-cms.com/api/{tenantId}
  baseurl_source: declared
  description: Use the Content Authoring Changes Rest APIs to apply changes, including bulk actions, to multiple types of Content items.
  name: Acoustic Authoring changes API
  phrasing_intents:
  - id: postAuthoringV1ChangesStatusReady
    intent: Mark several items ready for publishing
    question: How do I mark a batch of items as ready for publishing?
  - id: postAuthoringV1ChangesStatusRetire
    intent: Retire several items in bulk
    question: How do I retire a batch of items at once?
  - id: postAuthoringV1ChangesDelete
    intent: Delete several items in bulk
    question: How do I delete multiple items at once?
  - id: postAuthoringV1ChangesSetLibrary
    intent: Move several items to another library
    question: How do I move a batch of items into a different library?
  - id: postAuthoringV1ChangesByUidStatusReady
    intent: Mark one item ready for publishing
    question: How do I mark a single item as ready for publishing?
  - id: postAuthoringV1ChangesByUidStatusRetire
    intent: Retire one item
    question: How do I retire a single item?
  - id: postAuthoringV1ChangesByClassificationByIdStatusReady
    intent: Mark one item ready by classification and ID
    question: How do I mark a single item ready using its classification and ID?
  - id: postAuthoringV1ChangesByClassificationByIdStatusRetire
    intent: Retire an item by its classification and ID
    question: How do I take an asset or content item out of use when I only know its classification and ID?
  phrasing_ops: 8
  slug: acoustic-authoring-changes-api
- baseURL: https://content-us-1.content-cms.com/api/{tenantId}
  baseurl_source: declared
  description: Use the Content Authoring comment APIs to work with comments. Comments are a simple way to associate a message to an item in Content. Comments are associated with a single item and user (creatorId). A
  name: Acoustic Authoring comments API
  phrasing_intents:
  - id: postAuthoringV1Comments
    intent: Comment on a content item
    question: How do I leave a comment on a content item?
  - id: getAuthoringV1CommentsById
    intent: Get a comment
    question: How do I read a single comment by ID?
  - id: putAuthoringV1CommentsById
    intent: Edit a comment
    question: How do I edit a comment I already posted?
  - id: deleteAuthoringV1CommentsById
    intent: Delete a comment
    question: How do I delete a comment?
  - id: getAuthoringV1CommentsByItemByClassificationById
    intent: List comments on an item
    question: How do I see all comments on a content item?
  - id: getAuthoringV1CommentsByUserByUserId
    intent: List comments by a user
    question: How do I see every comment a user has left?
  phrasing_ops: 6
  slug: acoustic-authoring-comments-api
- baseURL: https://content-us-1.content-cms.com/api/{tenantId}
  baseurl_source: declared
  description: '## General Use the Content content authoring data service Rest APIs to work with content documents. Content includes items that you compose in your content hub and upload from outside your content sub'
  name: Acoustic Authoring content API
  phrasing_intents:
  - id: getAuthoringV1Content
    intent: List all content items
    question: Which content items are stored in the authoring database?
  - id: postAuthoringV1Content
    intent: Create a content item
    question: How do I create a new content item with a name and elements?
  - id: getAuthoringV1ContentById
    intent: Retrieve a content item
    question: How do I fetch one content item by its ID?
  - id: putAuthoringV1ContentById
    intent: Update a content item
    question: How do I change the text of an existing content item?
  - id: deleteAuthoringV1ContentById
    intent: Delete a content item
    question: How do I delete a content item?
  - id: postAuthoringV1ContentByIdUnpublish
    intent: Unpublish a content item
    question: How do I unpublish a published content item?
  - id: getAuthoringV1ContentViewsByType
    intent: List content of one type
    question: Which content items are of a given content type?
  - id: getAuthoringV1ContentViewsByModified
    intent: List content modified in a date range
    question: Which content items were modified between two dates?
  phrasing_ops: 12
  slug: acoustic-authoring-content-api
- baseURL: https://content-us-1.content-cms.com/api/{tenantId}
  baseurl_source: declared
  description: 'The Authoring context search is a discretional middleware service that is positioned before the Search service. Use the Authoring context search Rest APIs to retrieve user targeted content items. You '
  name: Acoustic Authoring context search API
  phrasing_intents:
  - id: getAuthoringV1Contextualsearch
    intent: Search content in the authoring collection
    question: How do I find content in the authoring collection matching a keyword?
  phrasing_ops: 1
  slug: acoustic-authoring-context-search-api
- baseURL: https://content-us-1.content-cms.com/api/{tenantId}
  baseurl_source: declared
  description: Use the Acoustic Content authoring image profile service Rest APIs to work with image profiles. You can create, retrieve, and update image profiles in a database.
  name: Acoustic Authoring image profiles API
  phrasing_intents:
  - id: postAuthoringV1ImageProfiles
    intent: Create an image profile
    question: How do I create an image profile for authoring?
  - id: getAuthoringV1ImageProfiles
    intent: List image profiles
    question: What image profiles are defined for authoring?
  - id: getAuthoringV1ImageProfilesCount
    intent: Count image profiles
    question: How many image profiles are defined?
  - id: putAuthoringV1ImageProfilesById
    intent: Update an image profile
    question: How do I change the dimensions of an existing image profile?
  - id: deleteAuthoringV1ImageProfilesById
    intent: Delete an image profile
    question: How do I delete an image profile?
  - id: getAuthoringV1ImageProfilesById
    intent: Get an image profile
    question: How do I look up one image profile by ID?
  - id: getAuthoringV1ImageProfilesViewsByModified
    intent: List image profiles by last modified
    question: Which image profiles were modified most recently?
  phrasing_ops: 7
  slug: acoustic-authoring-image-profiles-api
- baseURL: https://content-us-1.content-cms.com/api/{tenantId}
  baseurl_source: declared
  description: Provides generic copying and importing functionality
  name: Acoustic Authoring Import API
  phrasing_intents:
  - id: postAuthoringV1CopySync
    intent: Copy documents for the current tenant
    question: How do I copy content and assets for my tenant?
  phrasing_ops: 1
  slug: acoustic-authoring-import-api
- baseURL: https://content-us-1.content-cms.com/api/{tenantId}
  baseurl_source: declared
  description: Use the Content content authoring layout service Rest APIs to work with layouts and layout mappings. Layouts define the template for the type documents. They define the markup and how to add content p
  name: Acoustic Authoring layouts API
  phrasing_intents:
  - id: postAuthoringV1Layouts
    intent: Create an authoring layout
    question: How do I create a new layout for authoring content?
  - id: getAuthoringV1Layouts
    intent: List all authoring layouts
    question: What layouts are available for content authoring?
  - id: getAuthoringV1LayoutsByContentByContentId
    intent: List layouts for a content item
    question: Which layouts are assigned to a given content item?
  - id: getAuthoringV1LayoutsByPath
    intent: Find an authoring layout by path
    question: How do I look up an authoring layout when I know its path?
  - id: getAuthoringV1LayoutsCount
    intent: Count authoring layouts
    question: How many layouts exist in the authoring database?
  - id: putAuthoringV1LayoutsById
    intent: Update an authoring layout
    question: How do I change the template of an existing authoring layout?
  - id: deleteAuthoringV1LayoutsById
    intent: Delete an authoring layout
    question: How do I delete an authoring layout?
  - id: getAuthoringV1LayoutsById
    intent: Get an authoring layout
    question: How do I fetch one authoring layout by its ID?
  phrasing_ops: 23
  slug: acoustic-authoring-layouts-api
- baseURL: https://content-us-1.content-cms.com/api/{tenantId}
  baseurl_source: declared
  description: Use the Content library Rest APIs to work with libraries. Libraries currently support having content and asset items added to them.
  name: Acoustic Authoring library API
  phrasing_intents:
  - id: getAuthoringV1LibrariesById
    intent: Get an authoring library
    question: How do I look up one authoring library by ID?
  - id: putAuthoringV1LibrariesById
    intent: Update an authoring library
    question: How do I rename or reconfigure an existing authoring library?
  - id: deleteAuthoringV1LibrariesById
    intent: Delete an authoring library
    question: How do I delete an authoring library?
  - id: getAuthoringV1Libraries
    intent: List authoring libraries
    question: Which authoring libraries exist in my subscription?
  - id: postAuthoringV1Libraries
    intent: Create an authoring library
    question: How do I create a new authoring library?
  - id: getAuthoringV1LibrariesViewsByModified
    intent: List libraries modified in a date range
    question: Which authoring libraries were changed recently?
  - id: getAuthoringV1LibrariesCount
    intent: Count authoring libraries
    question: How many authoring libraries are in my subscription?
  phrasing_ops: 7
  slug: acoustic-authoring-library-api
- baseURL: https://content-us-1.content-cms.com/api/{tenantId}
  baseurl_source: declared
  description: 'The Content Authoring reference API is used to retrieve information about references between items in the system. The type of relationships that are tracked depends on the type of item. Typically, if '
  name: Acoustic Authoring reference API
  phrasing_intents:
  - id: postAuthoringV1ReferencesOutgoing
    intent: Look up outgoing references for items
    question: Which items point to a given asset?
  - id: getAuthoringV1ReferencesOutgoingByClassificationById
    intent: Look up outgoing references for one item
    question: What points to a specific asset?
  - id: postAuthoringV1ReferencesIncoming
    intent: Look up incoming references for items
    question: Which items reference a given asset?
  - id: getAuthoringV1ReferencesIncomingByClassificationById
    intent: Look up incoming references for one item
    question: What references a specific asset?
  phrasing_ops: 4
  slug: acoustic-authoring-reference-api
- baseURL: https://content-us-1.content-cms.com/api/{tenantId}
  baseurl_source: declared
  description: Use the Content renditions data service Rest APIs to work with image renditions. A 'rendition' of an image defines how you can customize a source image such as the width and height to be shown for a p
  name: Acoustic Authoring renditions API
  phrasing_intents:
  - id: getAuthoringV1Renditions
    intent: List all renditions
    question: Which image renditions exist in the authoring database?
  - id: postAuthoringV1Renditions
    intent: Create an image rendition
    question: How do I generate a cropped and scaled rendition of an image asset?
  - id: getAuthoringV1RenditionsById
    intent: Get an existing rendition
    question: What are the parameters of a rendition I already created?
  - id: getAuthoringV1RenditionsViewsByCreated
    intent: List renditions created in a date range
    question: Which renditions were created between two dates?
  phrasing_ops: 4
  slug: acoustic-authoring-renditions-api
- baseURL: https://content-us-1.content-cms.com/api/{tenantId}
  baseurl_source: declared
  description: 'Use the Content resources data service Rest APIs to work with resources. Resources are binary files that are stored in the CMS and used in content or site design. Resources that are not referenced by '
  name: Acoustic Authoring resources API
  phrasing_intents:
  - id: postAuthoringV1Resources
    intent: Upload a file as a resource
    question: How do I upload a binary file so it can be referenced in authoring content?
  - id: getAuthoringV1ResourcesById
    intent: Download a resource
    question: How do I download a file I uploaded as a resource?
  - id: putAuthoringV1ResourcesById
    intent: Create or replace a binary resource
    question: How do I upload a binary file and give it a fixed ID?
  - id: getAuthoringV1ResourcesViewsByCreated
    intent: List resources created in a date range
    question: Which resources were created between two dates?
  phrasing_ops: 4
  slug: acoustic-authoring-resources-api
- baseURL: https://content-us-1.content-cms.com/api/{tenantId}
  baseurl_source: declared
  description: Use the Content Review Rest APIs to review assets and content. Use reviews to receive feedback from other members of your team. You can start, update, and complete the reviews that are set up. You can
  name: Acoustic Authoring review API
  phrasing_intents:
  - id: postAuthoringV1Review
    intent: Start a review of content or assets
    question: How do I start a review of a batch of content or assets?
  - id: getAuthoringV1ReviewById
    intent: Get an existing review
    question: What are the details of a review I started?
  - id: putAuthoringV1ReviewById
    intent: Update an existing review
    question: Can I rename a review or change its due date?
  - id: deleteAuthoringV1ReviewById
    intent: Delete a review
    question: How do I delete a review I no longer need?
  - id: postAuthoringV1ReviewByIdApprove
    intent: Approve specific items in a review
    question: Can I approve only certain items in a review?
  - id: postAuthoringV1ReviewByIdApproveAll
    intent: Approve every item in a review
    question: How do I approve all items in a review at once?
  - id: postAuthoringV1ReviewByIdComplete
    intent: Complete a review
    question: How do I end a review and mark it complete?
  phrasing_ops: 7
  slug: acoustic-authoring-review-api
- baseURL: https://content-us-1.content-cms.com/api/{tenantId}
  baseurl_source: declared
  description: '## General Use the Content authoring search service REST API to access assets, categories, content, content types, image profiles, and taxonomies by searching the content hub. You need prior authentic'
  name: Acoustic Authoring search API
  phrasing_intents:
  - id: getAuthoringV1Search
    intent: Search the authoring collection
    question: How do I search the authoring collection with a simple query?
  - id: postAuthoringV1SearchJson
    intent: Search the authoring collection with a JSON body
    question: Can I send an authoring search as a JSON body in a POST request?
  phrasing_ops: 2
  slug: acoustic-authoring-search-api
- baseURL: https://content-us-1.content-cms.com/api/{tenantId}
  baseurl_source: declared
  description: Use the Content authoring sites service Rest APIs to work with sites. Sites are comprised of a site metadata and a hierarchy of pages. You can retrieve or update site metadata and create, read, update
  name: Acoustic Authoring sites API
  phrasing_intents:
  - id: getAuthoringV1Sites
    intent: List authoring sites
    question: Which sites exist in my authoring environment?
  - id: postAuthoringV1Sites
    intent: Create an authoring site
    question: How do I create a new site for authoring?
  - id: getAuthoringV1SitesBySiteId
    intent: Get authoring site metadata
    question: What are the details of a specific authoring site?
  - id: putAuthoringV1SitesBySiteId
    intent: Update authoring site metadata
    question: How do I rename an authoring site?
  - id: deleteAuthoringV1SitesBySiteId
    intent: Delete an authoring site and its pages
    question: How do I delete an authoring site and all its pages?
  - id: postAuthoringV1SitesBySiteIdReady
    intent: Promote an authoring site to ready
    question: How do I publish an authoring site so it goes live?
  - id: postAuthoringV1SitesBySiteIdCancel
    intent: Cancel changes to an authoring site
    question: How do I undo changes to an authoring site without deleting it?
  - id: postAuthoringV1SitesBySiteIdPagesReady
    intent: Promote pages to ready in bulk
    question: Can I publish several pages of an authoring site at once?
  phrasing_ops: 17
  slug: acoustic-authoring-sites-api
- baseURL: https://content-us-1.content-cms.com/api/{tenantId}
  baseurl_source: declared
  description: Use the Acoustic Content authoring type service Rest APIs to work with content type documents. Content types define a set of related elements that are used to create content. You can create, retrieve,
  name: Acoustic Authoring types API
  phrasing_intents:
  - id: postAuthoringV1Types
    intent: Create a content type
    question: How do I define a new content type for authoring?
  - id: getAuthoringV1Types
    intent: List content types
    question: What content types are defined in the authoring database?
  - id: getAuthoringV1TypesByPath
    intent: Look up a content type by path
    question: How do I find a content type using its path?
  - id: getAuthoringV1TypesCount
    intent: Count content types
    question: How many content types exist in the authoring database?
  - id: putAuthoringV1TypesById
    intent: Update a content type
    question: How do I edit an existing content type?
  - id: deleteAuthoringV1TypesById
    intent: Delete a content type
    question: How do I delete a content type?
  - id: getAuthoringV1TypesById
    intent: Get a content type by ID
    question: How do I fetch one content type by its ID?
  - id: postAuthoringV1TypesByIdCopy
    intent: Copy a content type
    question: How do I duplicate an existing content type?
  phrasing_ops: 16
  slug: acoustic-authoring-types-api
- baseURL: https://content-us-1.content-cms.com/api/{tenantId}
  baseurl_source: declared
  description: Use the Content version Rest APIs to work with authoring items that have versions. Versioned documents currently includes assets and content items within Content. The version APIs allow you to retriev
  name: Acoustic Authoring version API
  phrasing_intents:
  - id: getAuthoringV1VersionsByClassificationById
    intent: List all versions of an authoring item
    question: What versions exist for a given content item?
  - id: getAuthoringV1VersionsByClassificationByIdByTimestamp
    intent: Get one version of an authoring item
    question: Can I fetch a specific version of an item by its timestamp?
  - id: postAuthoringV1VersionsRestore
    intent: Restore a versioned item
    question: Can I restore an asset to an earlier version?
  - id: getAuthoringV1VersionsPolicy
    intent: Check the version policy
    question: Is versioning turned on for my authoring items?
  - id: postAuthoringV1VersionsPolicyOn
    intent: Turn on the version policy
    question: How do I turn versioning back on?
  - id: postAuthoringV1VersionsPolicyOff
    intent: Turn off the version policy
    question: Can I switch off versioning for a while?
  - id: postAuthoringV1VersionsPolicyDisable
    intent: Disable the version policy
    question: Can I permanently disable the version policy?
  phrasing_ops: 7
  slug: acoustic-authoring-version-api
- baseURL: https://content-us-1.content-cms.com/api/{tenantId}
  baseurl_source: declared
  description: Use the Content delivery content service REST API to retrieve published content items. You can use the /delivery/v1/content routes to access content items as an unauthenticated user or the /mydelivery
  name: Acoustic Delivery content API
  phrasing_intents:
  - id: postDeliveryV1ContentBulkRetrieve
    intent: Bulk retrieve public content items
    question: How do I fetch several public content items by id at once?
  - id: postMydeliveryV1ContentBulkRetrieve
    intent: Bulk retrieve public and restricted content
    question: Can I fetch restricted content items in bulk?
  - id: getDeliveryV1ContentById
    intent: Get a public content item
    question: How do I read one public content item by id?
  - id: getMydeliveryV1ContentById
    intent: Get a content item, including restricted ones
    question: How do I read a restricted content item by id?
  phrasing_ops: 4
  slug: acoustic-delivery-content-api
- baseURL: https://content-us-1.content-cms.com/api/{tenantId}
  baseurl_source: declared
  description: The Delivery context search is a discretional middleware service that is positioned before the Search service. Use the Delivery context search Rest APIs to retrieve user targeted content items. You ca
  name: Acoustic Delivery context search API
  phrasing_intents:
  - id: getDeliveryV1Contextualsearch
    intent: Search contextual results from the delivery collection
    question: How do I find content in the delivery collection that matches a keyword?
  phrasing_ops: 1
  slug: acoustic-delivery-context-search-api
- baseURL: https://content-us-1.content-cms.com/api/{tenantId}
  baseurl_source: declared
  description: The Content Delivery rendering REST API provides information to render content and pages in client-side applications. **Client-side programming support** If you want to create a client-side applicatio
  name: Acoustic Delivery render API
  phrasing_intents:
  - id: getDeliveryV1RenderingRenderContentById
    intent: Render a content item with server-side rendering
    question: How do I get a server-side rendered version of a published content item?
  - id: getDeliveryV1RenderingSitesById
    intent: Get a delivery site's pages hierarchy
    question: What pages does a delivery site include?
  - id: getDeliveryV1RenderingContextById
    intent: Resolve a content item's rendering context
    question: How do I resolve a content item's references into its rendering context?
  - id: getDeliveryV1RenderingTypeById
    intent: Get aggregated type information for a content type
    question: What aggregated type information is available for a content type?
  - id: getDeliveryV1RenderingSearch
    intent: Search delivery rendering contexts
    question: How do I search delivery rendering contexts by content?
  - id: getMydeliveryV1RenderingRenderContentById
    intent: Render a content item in the mydelivery API
    question: Can I render a content item through the mydelivery rendering endpoint?
  - id: getMydeliveryV1RenderingTypeById
    intent: Get type information for a content type in mydelivery
    question: What type information does the mydelivery API return for a content type?
  phrasing_ops: 7
  slug: acoustic-delivery-render-api
- baseURL: https://content-us-1.content-cms.com/api/{tenantId}
  baseurl_source: declared
  description: The Delivery Resource Service (DRS) provides access to the published resources in Akamai. The recommended URL for addressing published resources is the Akamai URL which is a static file access. For mo
  name: Acoustic Delivery resources API
  phrasing_intents:
  - id: getDeliveryV1Resources
    intent: Get a delivery resource by path
    question: How do I fetch a published asset by its path?
  - id: getDeliveryV1ResourcesByFileIdentifier
    intent: Get a delivery resource by id
    question: How do I retrieve a resource using its file identifier?
  phrasing_ops: 2
  slug: acoustic-delivery-resources-api
- baseURL: https://content-us-1.content-cms.com/api/{tenantId}
  baseurl_source: declared
  description: 'Use the Watson Content Hub delivery search REST API to search for published assets, content items, categories and pages. You can use the /delivery/v1/search route to perform anonymous searches or the '
  name: Acoustic Delivery search API
  phrasing_intents:
  - id: getDeliveryV1Search
    intent: Search the delivery collection
    question: How do I search the delivery collection for content?
  - id: getMydeliveryV1Search
    intent: Search my delivery collection
    question: How do I search only the content I've delivered?
  phrasing_ops: 2
  slug: acoustic-delivery-search-api
- baseURL: https://content-us-1.content-cms.com/api/{tenantId}
  baseurl_source: declared
  description: Use the Content delivery sites service Rest APIs to retrieve published site artefacts.
  name: Acoustic Delivery sites API
  phrasing_intents:
  - id: getDeliveryV1SitesBySiteId
    intent: Get a public site descriptor
    question: What does the descriptor of a public site contain?
  - id: getMydeliveryV1SitesBySiteId
    intent: Get a public or protected site descriptor
    question: Can I read the descriptor of a protected site?
  - id: getDeliveryV2SitesBySiteId
    intent: Get a public site descriptor (v2)
    question: How do I get the v2 descriptor of a public site in Acoustic Content Delivery?
  - id: getMydeliveryV2SitesBySiteId
    intent: Get my delivery site descriptor
    question: How do I get a descriptor for a site that is protected?
  - id: getDeliveryV1SitesBySiteIdPagesByPageId
    intent: Get a public page descriptor
    question: What does the descriptor of a public page contain?
  - id: getMydeliveryV1SitesBySiteIdPagesByPageId
    intent: Get a public or protected page descriptor
    question: Can I read the descriptor of a protected page?
  - id: getDeliveryV1SitesBySiteIdPagesByParentByParentPageId
    intent: List public child pages of a parent
    question: Which public pages sit under a given parent page?
  - id: getMydeliveryV1SitesBySiteIdPagesByParentByParentPageId
    intent: List public or protected child pages of a parent
    question: Can I list protected child pages under a parent?
  phrasing_ops: 8
  slug: acoustic-delivery-sites-api
- baseURL: https://content-us-1.content-cms.com/api/{tenantId}
  baseurl_source: declared
  description: Login service offers endpoint to login into Acoustic Content.
  name: Acoustic Login service API
  phrasing_intents:
  - id: getLoginV1Removecookies
    intent: Clear the tenant and auth cookies
    question: How do I clear the authentication and tenant cookies for my domain?
  - id: getLoginV1Basicauth
    intent: Log in with basic auth using a GET request
    question: Can I log in with my Acoustic ID credentials using a GET request?
  - id: postLoginV1Basicauth
    intent: Log in with a user ID and password using POST
    question: How do I log in to Acoustic Content with a user ID and password using a POST request?
  phrasing_ops: 3
  slug: acoustic-login-service-api
- baseURL: https://content-us-1.content-cms.com/api/{tenantId}
  baseurl_source: declared
  description: Use the Content Publishing APIs to update the default site revision, which is a snapshot of your published site at a specific time. current-job instance is used to track the state of the job. A site r
  name: Acoustic Publishing API
  phrasing_intents:
  - id: postPublishingV1Jobs
    intent: Create a publishing job
    question: How do I kick off a site publish or rebuild?
  - id: getPublishingV1JobsCurrentJob
    intent: Get the current publishing job
    question: What is the current publishing job?
  - id: getPublishingV1JobsCurrentJobStatus
    intent: Check the status of the current job
    question: Has the current publishing job finished?
  - id: getPublishingV1SiteRevisionsDefault
    intent: Get the default site revision
    question: What is the default site revision?
  - id: putPublishingV1SiteRevisionsDefault
    intent: Update the default site revision
    question: How do I change the name or description of the default site revision?
  phrasing_ops: 5
  slug: acoustic-publishing-api
- baseURL: https://content-us-1.content-cms.com/api/{tenantId}
  baseurl_source: declared
  description: The Tenant Registry API from Acoustic — 1 operation(s) for tenant registry.
  name: Acoustic Tenant Registry API
  phrasing_intents:
  - id: getRegistryV1Currenttenant
    intent: Get the current tenant
    question: Which tenant is the current user authenticated against?
  - id: putRegistryV1Currenttenant
    intent: Update the current tenant
    question: How do I change the default locale of my tenant?
  phrasing_ops: 2
  slug: acoustic-tenant-registry-api
- baseURL: https://content-us-1.content-cms.com/api/{tenantId}
  baseurl_source: declared
  description: 'Use the Content webhook service Rest APIs to work with webhook profiles. You can create, retrieve and update webhook profiles in a database. ### Webhook Timeouts and Retry policy Webhooks will automat'
  name: Acoustic Webhook profiles API
  phrasing_intents:
  - id: getWebhookV1Profile
    intent: Get the webhook profile
    question: What webhook URLs are registered for my tenant?
  - id: putWebhookV1Profile
    intent: Set the webhook profile
    question: How do I register the URLs my tenant receives webhook notifications at?
  - id: deleteWebhookV1Profile
    intent: Delete the webhook profile
    question: How do I remove the webhook profile from my tenant?
  phrasing_ops: 3
  slug: acoustic-webhook-profiles-api
artifact_total: 58
asyncapis:
- description: ''
  name: Acoustic Webhooks
  slug: acoustic-webhooks
collections:
- collection_type: open
  name: API Collection
  slug: open-acoustic-campaign-channels-swagger
- collection_type: open
  name: API Collection
  slug: open-acoustic-campaign-contactsources-swagger
- collection_type: open
  name: API Collection
  slug: open-acoustic-campaign-databases-swagger
- collection_type: open
  name: API Collection
  slug: open-acoustic-campaign-events-swagger
- collection_type: open
  name: API Collection
  slug: open-acoustic-campaign-eventtypes-swagger
- collection_type: open
  name: API Collection
  slug: open-acoustic-campaign-gdpr_jobs-swagger
- collection_type: open
  name: API Collection
  slug: open-acoustic-campaign-messages-swagger
- collection_type: open
  name: API Collection
  slug: open-acoustic-campaign-orgs-swagger
- collection_type: open
  name: API Collection
  slug: open-acoustic-campaign-programs-swagger
- collection_type: open
  name: API Collection
  slug: open-acoustic-campaign-relationaltables-swagger
- collection_type: open
  name: API Collection
  slug: open-acoustic-campaign-rest-swagger-index
- collection_type: open
  name: API Collection
  slug: open-acoustic-campaign-webtracking-swagger
- collection_type: open
  name: Acoustic Content API
  slug: open-acoustic-content-openapi-original
common:
- group: other
  href: https://artifacts.apis.io/acoustic/capabilities/acoustic-capability-edges.yml
  title: Acoustic Business Capability Map
  type: CapabilityMap
  url: capabilities/acoustic-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/acoustic/agentic-access/acoustic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/acoustic-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/acoustic/security/acoustic-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/acoustic-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://www.acoustic.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.goacoustic.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.goacoustic.com
- group: docs
  title: ''
  type: APIReference
  url: https://developer.goacoustic.com/acoustic-content/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.goacoustic.com/acoustic-content/reference/get-started
- group: company
  title: ''
  type: Blog
  url: https://www.acoustic.com/resources/blog
- group: operate
  title: ''
  type: Support
  url: https://www.acoustic.com/support
- group: commercial
  title: ''
  type: Pricing
  url: https://www.acoustic.com/pricing
- group: start
  title: ''
  type: Login
  url: https://login.goacoustic.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.acoustic.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.acoustic.com/privacy-notice
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/acoustic-content-samples
- group: build
  title: ''
  type: Postman
  url: https://documenter.getpostman.com/view/1643559/2sBXqQEHNz
- group: operate
  title: ''
  type: StatusPage
  url: https://status.goacoustic.com
- group: auth
  href: https://artifacts.apis.io/acoustic/security/acoustic-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/acoustic-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.acoustic.com
- group: agent
  href: https://artifacts.apis.io/acoustic/llms/acoustic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/acoustic-llms.txt
- group: design
  href: https://artifacts.apis.io/acoustic/errors/acoustic-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/acoustic-problem-types.yml
- group: design
  href: https://artifacts.apis.io/acoustic/conventions/acoustic-conventions.yml
  title: ''
  type: Conventions
  url: conventions/acoustic-conventions.yml
- group: auth
  href: https://artifacts.apis.io/acoustic/security/acoustic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acoustic-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/acoustic/well-known/acoustic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/acoustic-well-known.yml
- group: other
  href: https://artifacts.apis.io/acoustic/well-known/acoustic-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/acoustic-api-catalog.json
- group: auth
  href: https://artifacts.apis.io/acoustic/authentication/acoustic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/acoustic-authentication.yml
- group: build
  href: https://artifacts.apis.io/acoustic/packages/acoustic-packages.yml
  title: ''
  type: Packages
  url: packages/acoustic-packages.yml
- group: build
  href: https://artifacts.apis.io/acoustic/packages/acoustic-packages.yml
  title: ''
  type: SDKs
  url: packages/acoustic-packages.yml
- group: build
  href: https://artifacts.apis.io/acoustic/cli/acoustic-cli.yml
  title: ''
  type: CLI
  url: cli/acoustic-cli.yml
- group: design
  href: https://artifacts.apis.io/acoustic/components/acoustic-components.yml
  title: ''
  type: Components
  url: components/acoustic-components.yml
- group: operate
  href: https://artifacts.apis.io/acoustic/changelog/acoustic-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/acoustic-changelog.yml
- group: design
  href: https://artifacts.apis.io/acoustic/lifecycle/acoustic-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/acoustic-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/acoustic/conformance/acoustic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/acoustic-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/acoustic/plans/acoustic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/acoustic-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/acoustic/rate-limits/acoustic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/acoustic-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/acoustic/data-model/acoustic-data-model.yml
  title: ''
  type: DataModel
  url: data-model/acoustic-data-model.yml
- group: design
  href: https://artifacts.apis.io/acoustic/asyncapi/acoustic-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/acoustic-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/acoustic/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/acoustic/mcp/acoustic-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/acoustic-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/acoustic/overlays/acoustic-content-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/acoustic-content-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/acoustic/terms/acoustic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/acoustic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/acoustic/privacy/acoustic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/acoustic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/acoustic/eligibility/acoustic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/acoustic-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/acoustic/ai-preferences/acoustic-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/acoustic-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/acoustic/data-license/acoustic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/acoustic-data-license.yml
created: '2026-07-17'
description: 'Acoustic is a real-time behavioral marketing platform for B2C companies, delivering omnichannel customer engagement across email, SMS, WhatsApp, mobile push and web. Its developer portal at developer.goacoustic.com publishes an RFC 9727 api-catalog advertising six API products: Acoustic Connect (a GraphQL API for contacts, consent, audiences, product catalog and signals), Acoustic Campaign (a long-lived REST + XML API estate inherited from Silverpop, with a live Swagger service description per regional pod), Acoustic Content (a headless CMS / digital asset management REST API covering authoring, delivery, rendering, publishing and webhooks), Acoustic Personalization (a client-side library for real-time content and product recommendations), Acoustic Experience Analytics (Tealeaf) and Acoustic Exchange. Formerly IBM Watson Marketing, Acoustic was carved out as an independent martech company and is a portfolio company of Sapphire Ventures.'
finops:
- has_sources: true
  method: derived
  name: Acoustic Finops
  primary_unit: ''
  service_category: ''
  slug: acoustic-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/acoustic.png
layout: provider
modified: '2026-08-13'
name: Acoustic
nav: Providers
network: true
overview: 'Acoustic publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Campaign REST API, Campaign XML API, Administering user profiles API, and 30 more. Tagged areas include Company, MarTech, Marketing, Marketing Automation, and Customer Engagement.


  The Acoustic catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Acoustic''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, authentication, and 38 more developer resources.'
plans:
- name: Acoustic Plans Pricing
  plan_count: 3
  slug: acoustic-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 4
  name: Acoustic Rate Limits
  slug: acoustic-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Acoustic API Rules
  rule_count: 56
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 13
  slug: acoustic-rules
score:
  band: strong
  composite: 65.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.22
      facet: regulatory
      mean: 20.4
      score: 21.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 64.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.18
  coverage:
    artifact_dirs: 42
    catalog_earned: 60.5
    catalog_earned_first_party: 24.0
    catalog_gap: 54.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 18.2
    contract_quality: 56.7
    developer_ergonomics: 73.8
    discoverability: 75.0
    operational_transparency: 61.9
  previous_composite: 65.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 29
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/acoustic/acoustic-2026-07-25T181511.png
security:
- kind: authentication
  name: Acoustic Authentication
  slug: acoustic-authentication
  summary_line: http/apiKey/oauth2 · 7 schemes
- kind: domain-security
  name: Acoustic Domain Security
  slug: acoustic-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Acoustic Trust Center
  slug: acoustic-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018
skill_count: 3
skills:
- name: Manage consent and send a channel message in Acoustic Campaign
  slug: acoustic-campaign-consent-and-messaging
  url: https://artifacts.apis.io/acoustic/skills/acoustic-campaign-consent-and-messaging.md
- name: Read and render Acoustic Content on the delivery surface
  slug: acoustic-content-deliver-personalized-content
  url: https://artifacts.apis.io/acoustic/skills/acoustic-content-deliver-personalized-content.md
- name: Publish an article in Acoustic Content
  slug: acoustic-content-publish-an-article
  url: https://artifacts.apis.io/acoustic/skills/acoustic-content-publish-an-article.md
slug: acoustic
tags:
- Company
- MarTech
- Marketing
- Marketing Automation
- Customer Engagement
- Content Management
- Personalization
- Email
- SMS
- Push Notifications
- Headless CMS
- Digital Asset Management
- Customer Data
- GraphQL
- Consent Management
website: https://www.acoustic.com
---
