---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: quarter
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 0
  name: Salesforce Experience Cloud Agentic Access
  operation_count: 89
  slug: salesforce-experience-cloud-agentic-access
  summary_line: 89 operations · 28 acting
api_count: 9
apis:
- description: Deploy and retrieve Experience Cloud site configurations, navigation menus, and digital experience bundles. Enables programmatic management of ExperienceBundle and Network metadata types for CI/CD wor
  name: Metadata API (Experience Cloud)
  slug: metadata-api-experience-cloud
- description: Build and customize Lightning Web Runtime sites for Experience Cloud. Provides documentation for creating LWR-based digital experiences with custom components, page layouts, and theme configurations.
  name: LWR Sites API
  slug: lwr-sites-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Available actions for records and objects
  name: Salesforce Experience Cloud Actions API
  phrasing_intents:
  - id: getRecordActions
    intent: Get actions available for a record
    question: What actions can the current user perform on a record?
  phrasing_ops: 1
  slug: salesforce-experience-cloud-actions-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Branding set management
  name: Salesforce Experience Cloud Branding Sets API
  phrasing_intents:
  - id: listBrandingSets
    intent: List branding sets for a community
    question: Which branding sets are configured for my Experience Cloud site?
  - id: getBrandingSet
    intent: Get a branding set
    question: What colors, fonts and images does a specific branding set use?
  - id: updateBrandingSet
    intent: Update a branding set
    question: How do I change the colors or fonts in an existing branding set?
  phrasing_ops: 3
  slug: salesforce-experience-cloud-branding-sets-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: CMS channel management
  name: Salesforce Experience Cloud Channels API
  phrasing_intents:
  - id: listCmsChannels
    intent: List CMS channels
    question: Which Experience Cloud sites and apps can I publish content to?
  - id: getCmsChannel
    intent: Get a CMS channel
    question: What domain and content types does a specific CMS channel have?
  phrasing_ops: 2
  slug: salesforce-experience-cloud-channels-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Content collection delivery operations
  name: Salesforce Experience Cloud Collections API
  phrasing_intents:
  - id: listDeliveryCollections
    intent: List content collections in a delivery channel
    question: Which content collections are published in my Experience Cloud delivery channel?
  - id: getDeliveryCollection
    intent: Get a content collection and its items
    question: How do I fetch one content collection with all its items from a delivery channel?
  phrasing_ops: 2
  slug: salesforce-experience-cloud-collections-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: CMS content management operations
  name: Salesforce Experience Cloud Content API
  phrasing_intents:
  - id: listCmsContents
    intent: List Experience Cloud CMS content
    question: How do I list the CMS content items in Experience Cloud?
  - id: createCmsContent
    intent: Create a CMS content item
    question: How do I create a new article or page in Experience Cloud CMS?
  - id: getCmsContent
    intent: Get a CMS content item
    question: How do I fetch one Experience Cloud CMS content item with its body?
  - id: updateCmsContent
    intent: Update a CMS content item
    question: How do I edit the title or body of existing CMS content?
  - id: deleteCmsContent
    intent: Delete a CMS content item
    question: How do I delete a CMS content item?
  - id: publishCmsContent
    intent: Publish CMS content to channels
    question: How do I publish CMS content so it becomes live?
  - id: unpublishCmsContent
    intent: Unpublish CMS content from channels
    question: How do I take CMS content offline?
  phrasing_ops: 7
  slug: salesforce-experience-cloud-content-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Content delivery operations for headless consumption
  name: Salesforce Experience Cloud Content Delivery API
  phrasing_intents:
  - id: queryDeliveryContent
    intent: Query published content from a delivery channel
    question: How do I pull all published articles from a delivery channel?
  - id: searchDeliveryContent
    intent: Search published content in a delivery channel
    question: How do I find a page by its title or body text?
  - id: getDeliveryContentItem
    intent: Get one published content item by key or ID
    question: How do I fetch a single page by its content key?
  phrasing_ops: 3
  slug: salesforce-experience-cloud-content-delivery-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: CMS content type operations
  name: Salesforce Experience Cloud Content Types API
  phrasing_intents:
  - id: listContentTypes
    intent: List CMS content types
    question: What content types are available in Experience Cloud CMS?
  phrasing_ops: 1
  slug: salesforce-experience-cloud-content-types-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Managed content delivery channel operations
  name: Salesforce Experience Cloud Delivery Channels API
  phrasing_intents:
  - id: listDeliveryChannels
    intent: List managed content delivery channels
    question: Which delivery channels are available to publish Experience Cloud content to?
  - id: getDeliveryChannel
    intent: Get a managed content delivery channel
    question: What type and content types does a specific delivery channel support?
  phrasing_ops: 2
  slug: salesforce-experience-cloud-delivery-channels-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Object and field metadata
  name: Salesforce Experience Cloud Describe API
  phrasing_intents:
  - id: describeGlobal
    intent: List all sObjects in the org
    question: Which objects can I create, query and search in my Experience Cloud org?
  - id: describeSObject
    intent: Describe an sObject's fields and relationships
    question: What fields, picklists and child relationships does the Account object have?
  phrasing_ops: 2
  slug: salesforce-experience-cloud-describe-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: User favorites management
  name: Salesforce Experience Cloud Favorites API
  phrasing_intents:
  - id: getFavorites
    intent: List my favorites
    question: What records and list views have I favorited?
  - id: addFavorite
    intent: Add a favorite
    question: How do I add a record to my favorites?
  - id: removeFavorite
    intent: Remove a favorite
    question: How do I unfavorite a record I no longer need?
  phrasing_ops: 3
  slug: salesforce-experience-cloud-favorites-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Feed and feed item operations
  name: Salesforce Experience Cloud Feeds API
  phrasing_intents:
  - id: getNewsFeed
    intent: Read a community's news feed
    question: What is posted on the news feed of my Experience Cloud community?
  - id: postFeedElement
    intent: Post to a community's news feed
    question: How do I post a text update to my Experience Cloud community's feed?
  - id: getFeedElement
    intent: Get a community feed post
    question: Who wrote a particular post on my Experience Cloud community feed?
  - id: deleteFeedElement
    intent: Delete a community feed post
    question: How do I delete a post from my Experience Cloud community feed?
  - id: getFeedElementComments
    intent: List comments on a feed post
    question: What comments have been left on a post in my Experience Cloud community?
  - id: postComment
    intent: Comment on a community feed post
    question: How do I reply to a post on my Experience Cloud community feed?
  - id: getFeedElementLikes
    intent: List likes on a feed post
    question: Who has liked a post in my Experience Cloud community?
  - id: likeFeedElement
    intent: Like a community feed post
    question: How do I like a post on my Experience Cloud community feed?
  phrasing_ops: 8
  slug: salesforce-experience-cloud-feeds-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: CMS folder management
  name: Salesforce Experience Cloud Folders API
  phrasing_intents:
  - id: listCmsFolders
    intent: List CMS folders
    question: Which folders organize my Experience Cloud CMS content?
  phrasing_ops: 1
  slug: salesforce-experience-cloud-folders-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Knowledge article operations within communities
  name: Salesforce Experience Cloud Knowledge API
  phrasing_intents:
  - id: getKnowledgeArticles
    intent: List knowledge articles on a community site
    question: What knowledge articles are published on my Experience Cloud community?
  phrasing_ops: 1
  slug: salesforce-experience-cloud-knowledge-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Page layout metadata
  name: Salesforce Experience Cloud Layouts API
  phrasing_intents:
  - id: getRecordLayout
    intent: Get a record layout for an object
    question: How do I get the layout metadata for an object like Account or Contact?
  phrasing_ops: 1
  slug: salesforce-experience-cloud-layouts-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: API usage limits and quotas
  name: Salesforce Experience Cloud Limits API
  phrasing_intents:
  - id: getLimits
    intent: Get API usage limits for the org
    question: How many API requests has my org used today?
  phrasing_ops: 1
  slug: salesforce-experience-cloud-limits-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: List view data and metadata
  name: Salesforce Experience Cloud List Views API
  phrasing_intents:
  - id: getListViewData
    intent: Get the records and metadata of a list view
    question: How do I fetch the records shown in a list view along with its columns and sorting?
  - id: getListViewsByObject
    intent: List the list views available for an object
    question: Which list views exist for the Account object?
  phrasing_ops: 2
  slug: salesforce-experience-cloud-list-views-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Managed content retrieval and search
  name: Salesforce Experience Cloud Managed Content API
  phrasing_intents:
  - id: queryChannelContent
    intent: Get published content from a CMS delivery channel
    question: How do I pull the latest published articles from a CMS delivery channel?
  - id: searchChannelContent
    intent: Search published content in a delivery channel
    question: How do I search a CMS delivery channel's published content by keyword?
  - id: getChannelContentItem
    intent: Retrieve one published content item by key or ID
    question: How do I fetch a single published content item from a delivery channel using its content key?
  - id: queryCommunityManagedContent
    intent: Get published content for an Experience Cloud site
    question: How do I get the published content for a specific Experience Cloud site?
  - id: searchCommunityManagedContent
    intent: Search published content on an Experience Cloud site
    question: How do I search the published content of an Experience Cloud site?
  phrasing_ops: 5
  slug: salesforce-experience-cloud-managed-content-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: CMS media file operations
  name: Salesforce Experience Cloud Media API
  phrasing_intents:
  - id: listCmsMedia
    intent: List media files in the CMS
    question: Which images and documents are stored in my Experience Cloud CMS?
  - id: uploadCmsMedia
    intent: Upload a media file to the CMS
    question: How do I upload an image into the Experience Cloud CMS?
  - id: getCmsMedia
    intent: Get metadata for a media file
    question: What is the URL, dimensions and alt text of a media file?
  - id: deleteCmsMedia
    intent: Delete a media file from the CMS
    question: How do I remove an image from the Experience Cloud CMS?
  phrasing_ops: 4
  slug: salesforce-experience-cloud-media-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Media content delivery operations
  name: Salesforce Experience Cloud Media Delivery API
  phrasing_intents:
  - id: getDeliveryContentBinary
    intent: Stream a published media file
    question: How do I download an image or video from Experience Cloud CMS?
  phrasing_ops: 1
  slug: salesforce-experience-cloud-media-delivery-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Community member operations
  name: Salesforce Experience Cloud Members API
  phrasing_intents:
  - id: getCurrentUser
    intent: Get the logged-in user's profile
    question: Who am I logged in as in this Experience Cloud community?
  - id: getCommunityMembers
    intent: List members of an Experience Cloud community
    question: Which users belong to my Experience Cloud community?
  - id: getUserReputation
    intent: Get a user's reputation score
    question: What reputation score does a specific user have in my community?
  phrasing_ops: 3
  slug: salesforce-experience-cloud-members-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Content moderation operations
  name: Salesforce Experience Cloud Moderation API
  phrasing_intents:
  - id: getFlaggedElements
    intent: List content flagged for moderation
    question: Which posts or comments have been flagged for review on my Experience Cloud site?
  phrasing_ops: 1
  slug: salesforce-experience-cloud-moderation-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Site navigation menu operations
  name: Salesforce Experience Cloud Navigation API
  phrasing_intents:
  - id: getNavigationMenuItems
    intent: Get a community's navigation menu
    question: What links are in the navigation menu of my Experience Cloud site?
  phrasing_ops: 1
  slug: salesforce-experience-cloud-navigation-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Object metadata for UI rendering
  name: Salesforce Experience Cloud Object Info API
  phrasing_intents:
  - id: getObjectInfo
    intent: Get metadata for an object
    question: What fields, record types and child relationships does an object have?
  phrasing_ops: 1
  slug: salesforce-experience-cloud-object-info-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Site publishing operations
  name: Salesforce Experience Cloud Publish API
  phrasing_intents:
  - id: publishExperienceCloudSite
    intent: Publish an Experience Cloud site
    question: How do I make my Experience Cloud site live with pending changes?
  phrasing_ops: 1
  slug: salesforce-experience-cloud-publish-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: SOQL query execution
  name: Salesforce Experience Cloud Query API
  phrasing_intents:
  - id: executeQuery
    intent: Run a SOQL query
    question: How do I fetch records from Experience Cloud with a SOQL query?
  - id: executeQueryAll
    intent: Query including deleted records
    question: Can I include deleted and archived records in a SOQL query?
  - id: getNextQueryPage
    intent: Get the next page of a query
    question: How do I fetch the next page of a large SOQL result set?
  phrasing_ops: 3
  slug: salesforce-experience-cloud-query-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Record data and UI operations
  name: Salesforce Experience Cloud Records API
  phrasing_intents:
  - id: getRecordUi
    intent: Get layout and field data for records
    question: How do I render a record detail page with its layout sections and field values?
  - id: getRecord
    intent: Get field values for a record
    question: What are the values of specific fields on a record?
  - id: updateRecord
    intent: Update a record's fields
    question: How do I change the values of fields on an existing record?
  - id: deleteRecord
    intent: Delete a record to the Recycle Bin
    question: How do I delete a record so it can be restored later?
  - id: createRecord
    intent: Create a record
    question: How do I create a new record of a given object type?
  phrasing_ops: 5
  slug: salesforce-experience-cloud-records-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Available REST resources
  name: Salesforce Experience Cloud Resources API
  phrasing_intents:
  - id: listResources
    intent: List available API resources
    question: Which resources does the Experience Cloud API version expose?
  phrasing_ops: 1
  slug: salesforce-experience-cloud-resources-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: SOSL search execution
  name: Salesforce Experience Cloud Search API
  phrasing_intents:
  - id: executeSearch
    intent: Search across Experience Cloud objects
    question: How do I find records across multiple Experience Cloud objects with a full-text search?
  phrasing_ops: 1
  slug: salesforce-experience-cloud-search-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Experience Cloud site management operations
  name: Salesforce Experience Cloud Sites API
  phrasing_intents:
  - id: listExperienceCloudSites
    intent: List Experience Cloud sites
    question: Which Experience Cloud sites do I have access to?
  - id: createExperienceCloudSite
    intent: Create an Experience Cloud site
    question: How do I create a new Experience Cloud site with a template and URL prefix?
  - id: getExperienceCloudSite
    intent: Get an Experience Cloud site
    question: What template and login URLs does a specific Experience Cloud site use?
  - id: updateExperienceCloudSite
    intent: Update an Experience Cloud site
    question: Can I rename an existing Experience Cloud site or change its status?
  phrasing_ops: 4
  slug: salesforce-experience-cloud-sites-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Site template management
  name: Salesforce Experience Cloud Templates API
  phrasing_intents:
  - id: listSiteTemplates
    intent: List Experience Cloud site templates
    question: Which Experience Cloud templates can I use to create a new site?
  - id: getSiteTemplate
    intent: Get the template of an Experience Cloud site
    question: What template is my Experience Cloud site currently using?
  phrasing_ops: 2
  slug: salesforce-experience-cloud-templates-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Topic management and assignments
  name: Salesforce Experience Cloud Topics API
  phrasing_intents:
  - id: getTopics
    intent: List topics in a community
    question: What topics exist in my Experience Cloud community?
  - id: createTopic
    intent: Create a topic in a community
    question: How do I create a new topic for organizing discussions?
  - id: getTopic
    intent: Get a topic's details
    question: What name and description does a specific topic have?
  - id: updateTopic
    intent: Rename or redescribe a topic
    question: Can I rename an existing topic?
  - id: deleteTopic
    intent: Delete a topic from a community
    question: How do I remove a topic from my community?
  phrasing_ops: 5
  slug: salesforce-experience-cloud-topics-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: API version discovery
  name: Salesforce Experience Cloud Versions API
  phrasing_intents:
  - id: listApiVersions
    intent: List available API versions
    question: Which REST API versions are available for Experience Cloud?
  phrasing_ops: 1
  slug: salesforce-experience-cloud-versions-api
- baseURL: https://yourInstance.salesforce.com/services/Soap/m/59.0
  baseurl_source: declared
  description: GraphQL query and mutation operations
  name: Salesforce Experience Cloud Graph QL API
  phrasing_intents:
  - id: executeGraphqlQuery
    intent: Run a GraphQL query or mutation against Experience Cloud
    question: How do I fetch Experience Cloud records through GraphQL?
  phrasing_ops: 1
  slug: salesforce-experience-cloud-graph-ql-api
- baseURL: https://yourInstance.salesforce.com/services/Soap/m/59.0
  baseurl_source: declared
  description: Salesforce object operations
  name: Salesforce Experience Cloud s Objects API
  phrasing_intents:
  - id: getSObjectBasicInfo
    intent: Describe an object's metadata and recent records
    question: What fields and relationships does an object have?
  - id: createSObjectRecord
    intent: Create a record on an object
    question: How do I create a new account or contact record?
  - id: getSObjectRecord
    intent: Get a record's field values
    question: How do I read the field values of a specific record?
  - id: updateSObjectRecord
    intent: Update a record's field values
    question: How do I change the values of existing fields on a record?
  - id: deleteSObjectRecord
    intent: Delete a record
    question: How do I delete a record so it goes into the recycle bin?
  phrasing_ops: 5
  slug: salesforce-experience-cloud-s-objects-api
- baseURL: https://yourInstance.salesforce.com/services/Soap/m/59.0
  baseurl_source: declared
  description: Site theme and branding operations
  name: Salesforce Experience Cloud Themes API
  phrasing_intents:
  - id: getSiteThemes
    intent: List themes available for a site
    question: Which themes can I choose from for my Experience Cloud site?
  - id: getActiveTheme
    intent: Get the currently active site theme
    question: What theme is currently active on my Experience Cloud site?
  - id: setActiveTheme
    intent: Activate a theme on a site
    question: How do I change which theme is active on my Experience Cloud site?
  phrasing_ops: 3
  slug: salesforce-experience-cloud-themes-api
arazzos:
- description: Create an Account, add a Contact under it, then open a Case for that Contact.
  name: Salesforce Experience Cloud Account Contact Case Onboarding
  slug: salesforce-experience-cloud-account-contact-case-onboarding-workflow
- description: Read a site branding set, then update its name, description, and properties.
  name: Salesforce Experience Cloud Branding Set Revision
  slug: salesforce-experience-cloud-branding-set-revise-workflow
- description: Find an open Case by number with SOQL, escalate it, and reload it.
  name: Salesforce Experience Cloud Case Escalation
  slug: salesforce-experience-cloud-case-escalation-workflow
- description: Create a CMS content item, read it back, then publish it to channels.
  name: Salesforce Experience Cloud CMS Content Publish
  slug: salesforce-experience-cloud-cms-content-publish-workflow
- description: Update an existing CMS content item, then republish it to channels.
  name: Salesforce Experience Cloud CMS Content Revise and Republish
  slug: salesforce-experience-cloud-cms-content-revise-republish-workflow
- description: Create a Contact, then open a support Case linked to that Contact.
  name: Salesforce Experience Cloud Contact and Case Intake
  slug: salesforce-experience-cloud-contact-case-intake-workflow
- description: Add a favorite, list the user's favorites, then remove the favorite.
  name: Salesforce Experience Cloud Favorite Lifecycle
  slug: salesforce-experience-cloud-favorite-lifecycle-workflow
- description: Fetch a feed element, inspect its comments, then delete it if it exists.
  name: Salesforce Experience Cloud Feed Element Moderation Delete
  slug: salesforce-experience-cloud-feed-element-moderation-delete-workflow
- description: Post a feed element to a community, read it back, and comment on it.
  name: Salesforce Experience Cloud Feed Post and Comment
  slug: salesforce-experience-cloud-feed-post-comment-workflow
- description: Post a feed element to a community and like it on behalf of the user.
  name: Salesforce Experience Cloud Feed Post and Like
  slug: salesforce-experience-cloud-feed-post-like-workflow
- description: Resolve a record ID via a GraphQL query, then update it through the REST API.
  name: Salesforce Experience Cloud GraphQL Query and REST Update
  slug: salesforce-experience-cloud-graphql-query-rest-update-workflow
- description: Resolve a delivery channel, query its published content, then fetch one item.
  name: Salesforce Experience Cloud Headless Content Delivery
  slug: salesforce-experience-cloud-headless-content-delivery-workflow
- description: Identify the current community user, search members, and read a member's reputation.
  name: Salesforce Experience Cloud Member Reputation Lookup
  slug: salesforce-experience-cloud-member-reputation-lookup-workflow
- description: Read object metadata, find its list views, and load the first list view's data.
  name: Salesforce Experience Cloud Object List View Exploration
  slug: salesforce-experience-cloud-object-listview-explore-workflow
- description: Create an Experience Cloud site, read it back, then publish it.
  name: Salesforce Experience Cloud Site Provision and Publish
  slug: salesforce-experience-cloud-site-provision-publish-workflow
- description: List a site's themes, activate one, then publish the site to apply it.
  name: Salesforce Experience Cloud Site Theme Activate and Publish
  slug: salesforce-experience-cloud-site-theme-activate-publish-workflow
- description: Update an Experience Cloud site's settings, then publish the changes.
  name: Salesforce Experience Cloud Site Update and Publish
  slug: salesforce-experience-cloud-site-update-publish-workflow
- description: Create an sObject record, read it back, then update it via the REST API.
  name: Salesforce Experience Cloud sObject Record Lifecycle
  slug: salesforce-experience-cloud-sobject-record-lifecycle-workflow
- description: Run a SOQL query to find a record, then update the first match.
  name: Salesforce Experience Cloud SOQL Query and Update
  slug: salesforce-experience-cloud-soql-query-update-workflow
- description: Search community topics by name and create one if it does not exist, else update it.
  name: Salesforce Experience Cloud Topic Upsert
  slug: salesforce-experience-cloud-topic-upsert-workflow
- description: Create, read, and update a record through the User Interface API.
  name: Salesforce Experience Cloud UI API Record Lifecycle
  slug: salesforce-experience-cloud-ui-record-lifecycle-workflow
artifact_total: 284
collections:
- collection_type: postman
  name: Salesforce Experience Cloud Salesforce CMS Connect API
  slug: postman-salesforce-experience-cloud-cms-connect
- collection_type: postman
  name: Salesforce Experience Cloud Salesforce CMS Delivery API
  slug: postman-salesforce-experience-cloud-cms-delivery
- collection_type: postman
  name: Salesforce Experience Cloud Salesforce CMS Managed Content API
  slug: postman-salesforce-experience-cloud-cms-managed-content
- collection_type: postman
  name: Salesforce Experience Cloud Salesforce Connect REST API (Communities)
  slug: postman-salesforce-experience-cloud-connect-communities
- collection_type: postman
  name: Salesforce Experience Cloud Salesforce GraphQL API
  slug: postman-salesforce-experience-cloud-graphql
- collection_type: postman
  name: Salesforce Experience Cloud Salesforce REST API
  slug: postman-salesforce-experience-cloud-rest-api
- collection_type: postman
  name: Salesforce Experience Cloud Sites API
  slug: postman-salesforce-experience-cloud-sites
- collection_type: postman
  name: Salesforce Experience Cloud Templates API
  slug: postman-salesforce-experience-cloud-templates
- collection_type: postman
  name: Salesforce Experience Cloud Salesforce User Interface API
  slug: postman-salesforce-experience-cloud-user-interface
- collection_type: open
  name: Salesforce Experience Cloud Salesforce CMS Connect Actions API
  slug: open-salesforce-experience-cloud-actions-api
- collection_type: open
  name: Salesforce Experience Cloud Salesforce CMS Connect Actions Branding Sets API
  slug: open-salesforce-experience-cloud-branding-sets-api
- collection_type: open
  name: Salesforce Experience Cloud Salesforce CMS Connect Actions Channels API
  slug: open-salesforce-experience-cloud-channels-api
- collection_type: open
  name: Salesforce Experience Cloud Salesforce CMS Connect API
  slug: open-salesforce-experience-cloud-cms-connect
- collection_type: open
  name: Salesforce Experience Cloud Salesforce CMS Delivery API
  slug: open-salesforce-experience-cloud-cms-delivery
- collection_type: open
  name: Salesforce Experience Cloud Salesforce CMS Managed Content API
  slug: open-salesforce-experience-cloud-cms-managed-content
- collection_type: open
  name: Salesforce Experience Cloud Salesforce CMS Connect Actions Collections API
  slug: open-salesforce-experience-cloud-collections-api
- collection_type: open
  name: Salesforce Experience Cloud Salesforce Connect REST API (Communities)
  slug: open-salesforce-experience-cloud-connect-communities
- collection_type: open
  name: Salesforce Experience Cloud Salesforce CMS Connect Actions Content API
  slug: open-salesforce-experience-cloud-content-api
- collection_type: open
  name: Salesforce Experience Cloud Salesforce CMS Connect Actions Content Delivery API
  slug: open-salesforce-experience-cloud-content-delivery-api
- collection_type: open
  name: Salesforce Experience Cloud Salesforce CMS Connect Actions Content Types API
  slug: open-salesforce-experience-cloud-content-types-api
- collection_type: open
  name: Salesforce Experience Cloud Salesforce CMS Connect Actions Delivery Channels API
  slug: open-salesforce-experience-cloud-delivery-channels-api
- collection_type: open
  name: Salesforce Experience Cloud Salesforce CMS Connect Actions Describe API
  slug: open-salesforce-experience-cloud-describe-api
- collection_type: open
  name: Salesforce Experience Cloud Salesforce CMS Connect Actions Favorites API
  slug: open-salesforce-experience-cloud-favorites-api
- collection_type: open
  name: Salesforce Experience Cloud Salesforce CMS Connect Actions Feeds API
  slug: open-salesforce-experience-cloud-feeds-api
- collection_type: open
  name: Salesforce Experience Cloud Salesforce CMS Connect Actions Folders API
  slug: open-salesforce-experience-cloud-folders-api
- collection_type: open
  name: Salesforce Experience Cloud Salesforce CMS Connect Actions GraphQL API
  slug: open-salesforce-experience-cloud-graphql-api
- collection_type: open
  name: Salesforce Experience Cloud Salesforce GraphQL API
  slug: open-salesforce-experience-cloud-graphql
- collection_type: open
  name: Salesforce Experience Cloud Salesforce CMS Connect Actions Knowledge API
  slug: open-salesforce-experience-cloud-knowledge-api
- collection_type: open
  name: Salesforce Experience Cloud Salesforce CMS Connect Actions Layouts API
  slug: open-salesforce-experience-cloud-layouts-api
- collection_type: open
  name: Salesforce Experience Cloud Salesforce CMS Connect Actions Limits API
  slug: open-salesforce-experience-cloud-limits-api
- collection_type: open
  name: Salesforce Experience Cloud Salesforce CMS Connect Actions List Views API
  slug: open-salesforce-experience-cloud-list-views-api
- collection_type: open
  name: Salesforce Experience Cloud Salesforce CMS Connect Actions Managed Content API
  slug: open-salesforce-experience-cloud-managed-content-api
- collection_type: open
  name: Salesforce Experience Cloud Salesforce CMS Connect Actions Media API
  slug: open-salesforce-experience-cloud-media-api
- collection_type: open
  name: Salesforce Experience Cloud Salesforce CMS Connect Actions Media Delivery API
  slug: open-salesforce-experience-cloud-media-delivery-api
- collection_type: open
  name: Salesforce Experience Cloud Salesforce CMS Connect Actions Members API
  slug: open-salesforce-experience-cloud-members-api
- collection_type: open
  name: Salesforce Experience Cloud Salesforce CMS Connect Actions Moderation API
  slug: open-salesforce-experience-cloud-moderation-api
- collection_type: open
  name: Salesforce Experience Cloud Salesforce CMS Connect Actions Navigation API
  slug: open-salesforce-experience-cloud-navigation-api
- collection_type: open
  name: Salesforce Experience Cloud Salesforce CMS Connect Actions Object Info API
  slug: open-salesforce-experience-cloud-object-info-api
- collection_type: open
  name: Salesforce Experience Cloud Salesforce CMS Connect Actions Publish API
  slug: open-salesforce-experience-cloud-publish-api
- collection_type: open
  name: Salesforce Experience Cloud Salesforce CMS Connect Actions Query API
  slug: open-salesforce-experience-cloud-query-api
- collection_type: open
  name: Salesforce Experience Cloud Salesforce CMS Connect Actions Records API
  slug: open-salesforce-experience-cloud-records-api
- collection_type: open
  name: Salesforce Experience Cloud Salesforce CMS Connect Actions Resources API
  slug: open-salesforce-experience-cloud-resources-api
- collection_type: open
  name: Salesforce Experience Cloud Salesforce REST API
  slug: open-salesforce-experience-cloud-rest-api
- collection_type: open
  name: Salesforce Experience Cloud Salesforce CMS Connect Actions Search API
  slug: open-salesforce-experience-cloud-search-api
- collection_type: open
  name: Salesforce Experience Cloud Salesforce CMS Connect Actions Sites API
  slug: open-salesforce-experience-cloud-sites-api
- collection_type: open
  name: Salesforce Experience Cloud Sites API
  slug: open-salesforce-experience-cloud-sites
- collection_type: open
  name: Salesforce Experience Cloud Salesforce CMS Connect Actions sObjects API
  slug: open-salesforce-experience-cloud-sobjects-api
- collection_type: open
  name: Salesforce Experience Cloud Salesforce CMS Connect Actions Templates API
  slug: open-salesforce-experience-cloud-templates-api
- collection_type: open
  name: Salesforce Experience Cloud Templates API
  slug: open-salesforce-experience-cloud-templates
- collection_type: open
  name: Salesforce Experience Cloud Salesforce CMS Connect Actions Themes API
  slug: open-salesforce-experience-cloud-themes-api
- collection_type: open
  name: Salesforce Experience Cloud Salesforce CMS Connect Actions Topics API
  slug: open-salesforce-experience-cloud-topics-api
- collection_type: open
  name: Salesforce Experience Cloud Salesforce User Interface API
  slug: open-salesforce-experience-cloud-user-interface
- collection_type: open
  name: Salesforce Experience Cloud Salesforce CMS Connect Actions Versions API
  slug: open-salesforce-experience-cloud-versions-api
common:
- group: operate
  href: https://artifacts.apis.io/salesforce-experience-cloud/rate-limits/salesforce-experience-cloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/salesforce-experience-cloud-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/salesforce-experience-cloud/rules/salesforce-experience-cloud-rules.yml
  title: ''
  type: Spectral
  url: rules/salesforce-experience-cloud-rules.yml
- group: design
  href: https://artifacts.apis.io/salesforce-experience-cloud/rules/salesforce-experience-cloud-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/salesforce-experience-cloud-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/salesforce-experience-cloud/json-ld/salesforce-experience-cloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/salesforce-experience-cloud-context.jsonld
- group: design
  href: https://artifacts.apis.io/salesforce-experience-cloud/data-model/salesforce-experience-cloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/salesforce-experience-cloud-data-model.yml
- group: build
  href: https://artifacts.apis.io/salesforce-experience-cloud/cli/salesforce-experience-cloud-cli.yml
  title: ''
  type: CLI
  url: cli/salesforce-experience-cloud-cli.yml
- group: design
  href: https://artifacts.apis.io/salesforce-experience-cloud/errors/salesforce-experience-cloud-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/salesforce-experience-cloud-problem-types.yml
- group: design
  href: https://artifacts.apis.io/salesforce-experience-cloud/conformance/salesforce-experience-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/salesforce-experience-cloud-conformance.yml
- group: agent
  href: https://artifacts.apis.io/salesforce-experience-cloud/llms/salesforce-experience-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/salesforce-experience-cloud-llms.txt
- group: agent
  href: https://artifacts.apis.io/salesforce-experience-cloud/mcp/salesforce-experience-cloud-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/salesforce-experience-cloud-mcp.yml
- group: agent
  href: https://artifacts.apis.io/salesforce-experience-cloud/well-known/salesforce-experience-cloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/salesforce-experience-cloud-well-known.yml
- group: other
  href: https://artifacts.apis.io/salesforce-experience-cloud/hosts/salesforce-experience-cloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/salesforce-experience-cloud-hosts.yml
- group: other
  href: https://artifacts.apis.io/salesforce-experience-cloud/vendors/salesforce-experience-cloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/salesforce-experience-cloud-vendors.yml
- group: build
  href: https://artifacts.apis.io/salesforce-experience-cloud/packages/salesforce-experience-cloud-packages.yml
  title: ''
  type: Packages
  url: packages/salesforce-experience-cloud-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.salesforce.com/
- group: auth
  title: ''
  type: Security
  url: https://admin.salesforce.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.salesforce.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.salesforce.com/company/leadership/
- group: company
  title: ''
  type: Website
  url: https://www.salesforce.com/products/experience-cloud/overview/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.salesforce.com/products/experience-cloud/pricing/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.salesforce.com/
- group: operate
  title: ''
  type: Support
  url: https://help.salesforce.com/s/?language=en_US
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.salesforce.com/company/legal/sfdc-website-terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.salesforce.com/company/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forcedotcom
- group: start
  title: ''
  type: SignUp
  url: https://www.salesforce.com/platform/free-trial/signup/?d=pb
- group: commercial
  href: https://artifacts.apis.io/salesforce-experience-cloud/plans/salesforce-experience-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/salesforce-experience-cloud-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/salesforce-experience-cloud/finops/salesforce-experience-cloud-finops.yml
  title: ''
  type: FinOps
  url: finops/salesforce-experience-cloud-finops.yml
- group: other
  href: https://artifacts.apis.io/salesforce-experience-cloud/capabilities/salesforce-experience-cloud-capability-edges.yml
  title: Salesforce Experience Cloud Business Capability Map
  type: CapabilityMap
  url: capabilities/salesforce-experience-cloud-capability-edges.yml
- group: other
  title: Salesforce
  type: ParentCompany
  url: https://apis.io/providers/salesforce/
- group: agent
  href: https://artifacts.apis.io/salesforce-experience-cloud/agentic-access/salesforce-experience-cloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/salesforce-experience-cloud-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/salesforce-experience-cloud/security/salesforce-experience-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salesforce-experience-cloud-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/salesforce-experience-cloud/authentication/salesforce-experience-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/salesforce-experience-cloud-authentication.yml
- group: auth
  href: https://artifacts.apis.io/salesforce-experience-cloud/scopes/salesforce-experience-cloud-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/salesforce-experience-cloud-scopes.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/salesforce-experience-cloud/overview
- group: design
  href: https://artifacts.apis.io/salesforce-experience-cloud/arazzo/salesforce-experience-cloud-account-contact-case-onboarding-workflow.yml
  title: Salesforce Experience Cloud Account Contact Case Onboarding
  type: Arazzo
  url: arazzo/salesforce-experience-cloud-account-contact-case-onboarding-workflow.yml
- group: design
  href: https://artifacts.apis.io/salesforce-experience-cloud/arazzo/salesforce-experience-cloud-branding-set-revise-workflow.yml
  title: Salesforce Experience Cloud Branding Set Revision
  type: Arazzo
  url: arazzo/salesforce-experience-cloud-branding-set-revise-workflow.yml
- group: design
  href: https://artifacts.apis.io/salesforce-experience-cloud/arazzo/salesforce-experience-cloud-case-escalation-workflow.yml
  title: Salesforce Experience Cloud Case Escalation
  type: Arazzo
  url: arazzo/salesforce-experience-cloud-case-escalation-workflow.yml
- group: design
  href: https://artifacts.apis.io/salesforce-experience-cloud/arazzo/salesforce-experience-cloud-cms-content-publish-workflow.yml
  title: Salesforce Experience Cloud CMS Content Publish
  type: Arazzo
  url: arazzo/salesforce-experience-cloud-cms-content-publish-workflow.yml
- group: design
  href: https://artifacts.apis.io/salesforce-experience-cloud/arazzo/salesforce-experience-cloud-cms-content-revise-republish-workflow.yml
  title: Salesforce Experience Cloud CMS Content Revise and Republish
  type: Arazzo
  url: arazzo/salesforce-experience-cloud-cms-content-revise-republish-workflow.yml
- group: design
  href: https://artifacts.apis.io/salesforce-experience-cloud/arazzo/salesforce-experience-cloud-contact-case-intake-workflow.yml
  title: Salesforce Experience Cloud Contact and Case Intake
  type: Arazzo
  url: arazzo/salesforce-experience-cloud-contact-case-intake-workflow.yml
- group: design
  href: https://artifacts.apis.io/salesforce-experience-cloud/arazzo/salesforce-experience-cloud-favorite-lifecycle-workflow.yml
  title: Salesforce Experience Cloud Favorite Lifecycle
  type: Arazzo
  url: arazzo/salesforce-experience-cloud-favorite-lifecycle-workflow.yml
- group: design
  href: https://artifacts.apis.io/salesforce-experience-cloud/arazzo/salesforce-experience-cloud-feed-element-moderation-delete-workflow.yml
  title: Salesforce Experience Cloud Feed Element Moderation Delete
  type: Arazzo
  url: arazzo/salesforce-experience-cloud-feed-element-moderation-delete-workflow.yml
- group: design
  href: https://artifacts.apis.io/salesforce-experience-cloud/arazzo/salesforce-experience-cloud-feed-post-comment-workflow.yml
  title: Salesforce Experience Cloud Feed Post and Comment
  type: Arazzo
  url: arazzo/salesforce-experience-cloud-feed-post-comment-workflow.yml
- group: design
  href: https://artifacts.apis.io/salesforce-experience-cloud/arazzo/salesforce-experience-cloud-feed-post-like-workflow.yml
  title: Salesforce Experience Cloud Feed Post and Like
  type: Arazzo
  url: arazzo/salesforce-experience-cloud-feed-post-like-workflow.yml
- group: design
  href: https://artifacts.apis.io/salesforce-experience-cloud/arazzo/salesforce-experience-cloud-graphql-query-rest-update-workflow.yml
  title: Salesforce Experience Cloud GraphQL Query and REST Update
  type: Arazzo
  url: arazzo/salesforce-experience-cloud-graphql-query-rest-update-workflow.yml
- group: design
  href: https://artifacts.apis.io/salesforce-experience-cloud/arazzo/salesforce-experience-cloud-headless-content-delivery-workflow.yml
  title: Salesforce Experience Cloud Headless Content Delivery
  type: Arazzo
  url: arazzo/salesforce-experience-cloud-headless-content-delivery-workflow.yml
- group: design
  href: https://artifacts.apis.io/salesforce-experience-cloud/arazzo/salesforce-experience-cloud-member-reputation-lookup-workflow.yml
  title: Salesforce Experience Cloud Member Reputation Lookup
  type: Arazzo
  url: arazzo/salesforce-experience-cloud-member-reputation-lookup-workflow.yml
- group: design
  href: https://artifacts.apis.io/salesforce-experience-cloud/arazzo/salesforce-experience-cloud-object-listview-explore-workflow.yml
  title: Salesforce Experience Cloud Object List View Exploration
  type: Arazzo
  url: arazzo/salesforce-experience-cloud-object-listview-explore-workflow.yml
- group: design
  href: https://artifacts.apis.io/salesforce-experience-cloud/arazzo/salesforce-experience-cloud-site-provision-publish-workflow.yml
  title: Salesforce Experience Cloud Site Provision and Publish
  type: Arazzo
  url: arazzo/salesforce-experience-cloud-site-provision-publish-workflow.yml
- group: design
  href: https://artifacts.apis.io/salesforce-experience-cloud/arazzo/salesforce-experience-cloud-site-theme-activate-publish-workflow.yml
  title: Salesforce Experience Cloud Site Theme Activate and Publish
  type: Arazzo
  url: arazzo/salesforce-experience-cloud-site-theme-activate-publish-workflow.yml
- group: design
  href: https://artifacts.apis.io/salesforce-experience-cloud/arazzo/salesforce-experience-cloud-site-update-publish-workflow.yml
  title: Salesforce Experience Cloud Site Update and Publish
  type: Arazzo
  url: arazzo/salesforce-experience-cloud-site-update-publish-workflow.yml
- group: design
  href: https://artifacts.apis.io/salesforce-experience-cloud/arazzo/salesforce-experience-cloud-sobject-record-lifecycle-workflow.yml
  title: Salesforce Experience Cloud sObject Record Lifecycle
  type: Arazzo
  url: arazzo/salesforce-experience-cloud-sobject-record-lifecycle-workflow.yml
- group: design
  href: https://artifacts.apis.io/salesforce-experience-cloud/arazzo/salesforce-experience-cloud-soql-query-update-workflow.yml
  title: Salesforce Experience Cloud SOQL Query and Update
  type: Arazzo
  url: arazzo/salesforce-experience-cloud-soql-query-update-workflow.yml
- group: design
  href: https://artifacts.apis.io/salesforce-experience-cloud/arazzo/salesforce-experience-cloud-topic-upsert-workflow.yml
  title: Salesforce Experience Cloud Topic Upsert
  type: Arazzo
  url: arazzo/salesforce-experience-cloud-topic-upsert-workflow.yml
- group: design
  href: https://artifacts.apis.io/salesforce-experience-cloud/arazzo/salesforce-experience-cloud-ui-record-lifecycle-workflow.yml
  title: Salesforce Experience Cloud UI API Record Lifecycle
  type: Arazzo
  url: arazzo/salesforce-experience-cloud-ui-record-lifecycle-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/salesforce-experience-cloud
- group: start
  title: ''
  type: Portal
  url: https://developer.salesforce.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.salesforce.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.salesforce.com/docs/atlas.en-us.communities_dev.meta/communities_dev/communities_dev_intro_before.htm
- group: auth
  title: ''
  type: Authentication
  url: https://developer.salesforce.com/docs/atlas.en-us.api_rest.meta/api_rest/intro_oauth_and_connected_apps.htm
- group: company
  title: ''
  type: Blog
  url: https://developer.salesforce.com/blogs
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.salesforce.com/blogs/2026/01/developers-guide-to-the-spring-26-release
- group: operate
  title: ''
  type: StatusPage
  url: https://status.salesforce.com/
- group: operate
  title: ''
  type: Support
  url: https://help.salesforce.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.salesforce.com/company/legal/sfdc-website-terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.salesforce.com/company/privacy/full_privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/salesforce
- group: operate
  title: ''
  type: Community
  url: https://trailhead.salesforce.com/trailblazer-community/topics/salesforcedeveloper
- group: company
  title: ''
  type: Website
  url: https://www.salesforce.com/products/experience-cloud/overview/
- group: start
  title: ''
  type: Login
  url: https://login.salesforce.com/
- group: start
  title: ''
  type: Signup
  url: https://developer.salesforce.com/signup
- group: operate
  title: ''
  type: RateLimits
  url: https://developer.salesforce.com/docs/atlas.en-us.salesforce_app_limits_cheatsheet.meta/salesforce_app_limits_cheatsheet/
- group: build
  title: ''
  type: SDKs
  url: https://developer.salesforce.com/developer-centers/lightning-web-components
- group: learn
  title: ''
  type: Trailhead Learning
  url: https://trailhead.salesforce.com/
- group: build
  title: ''
  type: PostmanCollection
  url: https://www.postman.com/salesforce-developers/workspace/salesforce-developers
- group: build
  title: ''
  type: API Library
  url: https://developer.salesforce.com/docs/apis
- group: other
  title: ''
  type: Developer Center
  url: https://developer.salesforce.com/developer-centers/experience-cloud
- group: design
  href: https://artifacts.apis.io/salesforce-experience-cloud/json-ld/salesforce-experience-cloud-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/salesforce-experience-cloud-context.jsonld
- group: docs
  href: https://artifacts.apis.io/salesforce-experience-cloud/json-schema/salesforce-experience-cloud-site-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/salesforce-experience-cloud-site-schema.json
- group: docs
  href: https://artifacts.apis.io/salesforce-experience-cloud/json-schema/salesforce-experience-cloud-managed-content-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/salesforce-experience-cloud-managed-content-schema.json
- group: docs
  href: https://artifacts.apis.io/salesforce-experience-cloud/json-schema/salesforce-experience-cloud-feed-element-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/salesforce-experience-cloud-feed-element-schema.json
- group: docs
  href: https://artifacts.apis.io/salesforce-experience-cloud/json-schema/salesforce-experience-cloud-community-user-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/salesforce-experience-cloud-community-user-schema.json
- group: docs
  href: https://artifacts.apis.io/salesforce-experience-cloud/json-schema/salesforce-experience-cloud-cms-channel-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/salesforce-experience-cloud-cms-channel-schema.json
- group: docs
  href: https://artifacts.apis.io/salesforce-experience-cloud/json-schema/salesforce-experience-cloud-sobject-record-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/salesforce-experience-cloud-sobject-record-schema.json
- group: design
  href: https://artifacts.apis.io/salesforce-experience-cloud/rules/salesforce-experience-cloud-rules.yml
  title: ''
  type: SpectralRules
  url: rules/salesforce-experience-cloud-rules.yml
- group: design
  href: https://artifacts.apis.io/salesforce-experience-cloud/json-structure/salesforce-experience-cloud-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/salesforce-experience-cloud-structure.json
- group: design
  href: https://artifacts.apis.io/salesforce-experience-cloud/vocabulary/salesforce-experience-cloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/salesforce-experience-cloud-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/salesforce-experience-cloud/terms/salesforce-experience-cloud-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/salesforce-experience-cloud-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/salesforce-experience-cloud/privacy/salesforce-experience-cloud-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/salesforce-experience-cloud-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/salesforce-experience-cloud/eligibility/salesforce-experience-cloud-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/salesforce-experience-cloud-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/salesforce-experience-cloud/ai-preferences/salesforce-experience-cloud-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/salesforce-experience-cloud-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/salesforce-experience-cloud/data-license/salesforce-experience-cloud-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/salesforce-experience-cloud-data-license.yml
created: '2024'
description: APIs for building and managing Salesforce Experience Cloud sites, communities, and digital experiences including content management, theming, navigation, and Lightning Web Runtime powered portals.
examples:
- key_count: 6
  name: Salesforce Experience Cloud Cms Content Example
  slug: salesforce-experience-cloud-cms-content-example
- key_count: 6
  name: Salesforce Experience Cloud Create Site Example
  slug: salesforce-experience-cloud-create-site-example
- key_count: 6
  name: Salesforce Experience Cloud Executegraphqlquery Example
  slug: salesforce-experience-cloud-executegraphqlquery-example
finops:
- has_sources: true
  method: derived
  name: Salesforce Experience Cloud Finops
  primary_unit: user
  service_category: ''
  slug: salesforce-experience-cloud-finops
  template: false
graphqls:
- description: Query Salesforce data using GraphQL for Experience Cloud. Offers a flexible query language for retrieving exactly the data needed, reducing over-fetching and improving performance for digital experien
  name: Salesforce Experience Cloud GraphQL API
  slug: salesforce-experience-cloud-graphql
image: https://www.salesforce.com/content/dam/web/en_us/www/images/nav/salesforce-logo.svg
json_schemas:
- name: ActorReference
  property_count: 4
  slug: salesforce-experience-cloud-actorreference
- name: ApiVersion
  property_count: 3
  slug: salesforce-experience-cloud-api-version
- name: ApiVersion
  property_count: 3
  slug: salesforce-experience-cloud-apiversion
- name: BrandingSetCollection
  property_count: 2
  slug: salesforce-experience-cloud-branding-set-collection
- name: BrandingSetInput
  property_count: 3
  slug: salesforce-experience-cloud-branding-set-input
- name: BrandingSet
  property_count: 4
  slug: salesforce-experience-cloud-branding-set
- name: BrandingProperty
  property_count: 3
  slug: salesforce-experience-cloud-brandingproperty
- name: BrandingSet
  property_count: 4
  slug: salesforce-experience-cloud-brandingset
- name: BrandingSetCollection
  property_count: 2
  slug: salesforce-experience-cloud-brandingsetcollection
- name: BrandingSetInput
  property_count: 3
  slug: salesforce-experience-cloud-brandingsetinput
- name: ChannelCollection
  property_count: 4
  slug: salesforce-experience-cloud-channel-collection
- name: Channel
  property_count: 7
  slug: salesforce-experience-cloud-channel
- name: ChannelCollection
  property_count: 4
  slug: salesforce-experience-cloud-channelcollection
- name: ChildRelationship
  property_count: 8
  slug: salesforce-experience-cloud-childrelationship
- name: CMS Channel
  property_count: 7
  slug: salesforce-experience-cloud-cms-channel
- name: CollectionList
  property_count: 4
  slug: salesforce-experience-cloud-collection-list
- name: CollectionList
  property_count: 4
  slug: salesforce-experience-cloud-collectionlist
- name: CollectionSummary
  property_count: 4
  slug: salesforce-experience-cloud-collectionsummary
- name: CommentPage
  property_count: 6
  slug: salesforce-experience-cloud-comment-page
- name: Comment
  property_count: 7
  slug: salesforce-experience-cloud-comment
- name: CommentInput
  property_count: 1
  slug: salesforce-experience-cloud-commentinput
- name: CommentPage
  property_count: 6
  slug: salesforce-experience-cloud-commentpage
- name: CommunityListResponse
  property_count: 2
  slug: salesforce-experience-cloud-community-list-response
- name: Community
  property_count: 19
  slug: salesforce-experience-cloud-community
- name: Community User
  property_count: 14
  slug: salesforce-experience-cloud-community-user
- name: CommunityListResponse
  property_count: 2
  slug: salesforce-experience-cloud-communitylistresponse
- name: CommunityUser
  property_count: 14
  slug: salesforce-experience-cloud-communityuser
- name: ContentCollection
  property_count: 4
  slug: salesforce-experience-cloud-content-collection
- name: ContentInput
  property_count: 5
  slug: salesforce-experience-cloud-content-input
- name: Content
  property_count: 11
  slug: salesforce-experience-cloud-content
- name: ContentTypeCollection
  property_count: 2
  slug: salesforce-experience-cloud-content-type-collection
- name: ContentCollection
  property_count: 4
  slug: salesforce-experience-cloud-contentcollection
- name: ContentInput
  property_count: 5
  slug: salesforce-experience-cloud-contentinput
- name: ContentNode
  property_count: 5
  slug: salesforce-experience-cloud-contentnode
- name: ContentType
  property_count: 3
  slug: salesforce-experience-cloud-contenttype
- name: ContentTypeCollection
  property_count: 2
  slug: salesforce-experience-cloud-contenttypecollection
- name: CreateCommunityInput
  property_count: 4
  slug: salesforce-experience-cloud-create-community-input
- name: CreateResult
  property_count: 3
  slug: salesforce-experience-cloud-create-result
- name: CreateCommunityInput
  property_count: 4
  slug: salesforce-experience-cloud-createcommunityinput
- name: CreateResult
  property_count: 3
  slug: salesforce-experience-cloud-createresult
- name: DeliveryChannelCollection
  property_count: 4
  slug: salesforce-experience-cloud-delivery-channel-collection
- name: DeliveryChannel
  property_count: 6
  slug: salesforce-experience-cloud-delivery-channel
- name: DeliveryCollection
  property_count: 6
  slug: salesforce-experience-cloud-delivery-collection
- name: DeliveryContentCollection
  property_count: 6
  slug: salesforce-experience-cloud-delivery-content-collection
- name: DeliveryContentItem
  property_count: 10
  slug: salesforce-experience-cloud-delivery-content-item
- name: DeliveryChannel
  property_count: 6
  slug: salesforce-experience-cloud-deliverychannel
- name: DeliveryChannelCollection
  property_count: 4
  slug: salesforce-experience-cloud-deliverychannelcollection
- name: DeliveryCollection
  property_count: 6
  slug: salesforce-experience-cloud-deliverycollection
- name: DeliveryContentCollection
  property_count: 6
  slug: salesforce-experience-cloud-deliverycontentcollection
- name: DeliveryContentItem
  property_count: 10
  slug: salesforce-experience-cloud-deliverycontentitem
- name: DescribeGlobalResult
  property_count: 3
  slug: salesforce-experience-cloud-describe-global-result
- name: DescribeSObjectResult
  property_count: 35
  slug: salesforce-experience-cloud-describe-sobject-result
- name: DescribeGlobalResult
  property_count: 3
  slug: salesforce-experience-cloud-describeglobalresult
- name: DescribeSObjectResult
  property_count: 35
  slug: salesforce-experience-cloud-describesobjectresult
- name: ErrorResponse
  property_count: 2
  slug: salesforce-experience-cloud-errorresponse
- name: FavoriteInput
  property_count: 4
  slug: salesforce-experience-cloud-favorite-input
- name: Favorite
  property_count: 7
  slug: salesforce-experience-cloud-favorite
- name: FavoriteInput
  property_count: 4
  slug: salesforce-experience-cloud-favoriteinput
- name: FavoritesRepresentation
  property_count: 1
  slug: salesforce-experience-cloud-favorites-representation
- name: FavoritesRepresentation
  property_count: 1
  slug: salesforce-experience-cloud-favoritesrepresentation
- name: FeedElementInput
  property_count: 3
  slug: salesforce-experience-cloud-feed-element-input
- name: FeedElementPage
  property_count: 9
  slug: salesforce-experience-cloud-feed-element-page
- name: Feed Element
  property_count: 10
  slug: salesforce-experience-cloud-feed-element
- name: FeedElement
  property_count: 10
  slug: salesforce-experience-cloud-feedelement
- name: FeedElementCapabilities
  property_count: 2
  slug: salesforce-experience-cloud-feedelementcapabilities
- name: FeedElementInput
  property_count: 3
  slug: salesforce-experience-cloud-feedelementinput
- name: FeedElementPage
  property_count: 9
  slug: salesforce-experience-cloud-feedelementpage
- name: FieldDescribe
  property_count: 57
  slug: salesforce-experience-cloud-fielddescribe
- name: FieldValueRepresentation
  property_count: 2
  slug: salesforce-experience-cloud-fieldvaluerepresentation
- name: FolderCollection
  property_count: 2
  slug: salesforce-experience-cloud-folder-collection
- name: Folder
  property_count: 3
  slug: salesforce-experience-cloud-folder
- name: FolderCollection
  property_count: 2
  slug: salesforce-experience-cloud-foldercollection
- name: GraphQLRequest
  property_count: 3
  slug: salesforce-experience-cloud-graph-qlrequest
- name: GraphQLResponse
  property_count: 3
  slug: salesforce-experience-cloud-graph-qlresponse
- name: GraphQLConnection
  property_count: 3
  slug: salesforce-experience-cloud-graphqlconnection
- name: GraphQLEdge
  property_count: 2
  slug: salesforce-experience-cloud-graphqledge
- name: GraphQLError
  property_count: 4
  slug: salesforce-experience-cloud-graphqlerror
- name: GraphQLFieldValue
  property_count: 2
  slug: salesforce-experience-cloud-graphqlfieldvalue
- name: GraphQLRequest
  property_count: 3
  slug: salesforce-experience-cloud-graphqlrequest
- name: GraphQLResponse
  property_count: 3
  slug: salesforce-experience-cloud-graphqlresponse
- name: LayoutItem
  property_count: 7
  slug: salesforce-experience-cloud-layoutitem
- name: LayoutSection
  property_count: 7
  slug: salesforce-experience-cloud-layoutsection
- name: LikePage
  property_count: 6
  slug: salesforce-experience-cloud-like-page
- name: Like
  property_count: 4
  slug: salesforce-experience-cloud-like
- name: LikePage
  property_count: 6
  slug: salesforce-experience-cloud-likepage
- name: ListViewRepresentation
  property_count: 9
  slug: salesforce-experience-cloud-list-view-representation
- name: ListViewSummaryCollection
  property_count: 7
  slug: salesforce-experience-cloud-list-view-summary-collection
- name: ListViewInfo
  property_count: 13
  slug: salesforce-experience-cloud-listviewinfo
- name: ListViewRepresentation
  property_count: 9
  slug: salesforce-experience-cloud-listviewrepresentation
- name: ListViewSummaryCollection
  property_count: 7
  slug: salesforce-experience-cloud-listviewsummarycollection
- name: ManagedContentDeliveryPage
  property_count: 4
  slug: salesforce-experience-cloud-managed-content-delivery-page
- name: Managed Content Version
  property_count: 11
  slug: salesforce-experience-cloud-managed-content
- name: ManagedContentVersionCollection
  property_count: 6
  slug: salesforce-experience-cloud-managed-content-version-collection
- name: ManagedContentVersion
  property_count: 10
  slug: salesforce-experience-cloud-managed-content-version
- name: ManagedContentDeliveryPage
  property_count: 4
  slug: salesforce-experience-cloud-managedcontentdeliverypage
- name: ManagedContentVersion
  property_count: 10
  slug: salesforce-experience-cloud-managedcontentversion
- name: ManagedContentVersionCollection
  property_count: 6
  slug: salesforce-experience-cloud-managedcontentversioncollection
- name: MediaCollection
  property_count: 4
  slug: salesforce-experience-cloud-media-collection
- name: MediaFile
  property_count: 8
  slug: salesforce-experience-cloud-media-file
- name: MediaCollection
  property_count: 4
  slug: salesforce-experience-cloud-mediacollection
- name: MediaFile
  property_count: 8
  slug: salesforce-experience-cloud-mediafile
- name: MessageBody
  property_count: 3
  slug: salesforce-experience-cloud-messagebody
- name: MessageBodyInput
  property_count: 1
  slug: salesforce-experience-cloud-messagebodyinput
- name: MessageSegment
  property_count: 2
  slug: salesforce-experience-cloud-messagesegment
- name: MessageSegmentInput
  property_count: 2
  slug: salesforce-experience-cloud-messagesegmentinput
- name: ModerationFlagCollection
  property_count: 5
  slug: salesforce-experience-cloud-moderation-flag-collection
- name: ModerationFlagCollection
  property_count: 5
  slug: salesforce-experience-cloud-moderationflagcollection
- name: NavigationMenuItemCollection
  property_count: 2
  slug: salesforce-experience-cloud-navigation-menu-item-collection
- name: NavigationMenuItem
  property_count: 7
  slug: salesforce-experience-cloud-navigationmenuitem
- name: NavigationMenuItemCollection
  property_count: 2
  slug: salesforce-experience-cloud-navigationmenuitemcollection
- name: ObjectInfoRepresentation
  property_count: 21
  slug: salesforce-experience-cloud-object-info-representation
- name: ObjectInfoRepresentation
  property_count: 21
  slug: salesforce-experience-cloud-objectinforepresentation
- name: OrgLimits
  property_count: 0
  slug: salesforce-experience-cloud-org-limits
- name: OrgLimits
  property_count: 0
  slug: salesforce-experience-cloud-orglimits
- name: PublishResult
  property_count: 2
  slug: salesforce-experience-cloud-publish-result
- name: PublishStatus
  property_count: 2
  slug: salesforce-experience-cloud-publish-status
- name: PublishResult
  property_count: 2
  slug: salesforce-experience-cloud-publishresult
- name: PublishStatus
  property_count: 2
  slug: salesforce-experience-cloud-publishstatus
- name: QueryResult
  property_count: 4
  slug: salesforce-experience-cloud-query-result
- name: QueryResult
  property_count: 4
  slug: salesforce-experience-cloud-queryresult
- name: RecordActionsRepresentation
  property_count: 1
  slug: salesforce-experience-cloud-record-actions-representation
- name: RecordInput
  property_count: 2
  slug: salesforce-experience-cloud-record-input
- name: RecordLayoutRepresentation
  property_count: 4
  slug: salesforce-experience-cloud-record-layout-representation
- name: RecordRepresentation
  property_count: 11
  slug: salesforce-experience-cloud-record-representation
- name: RecordUiRepresentation
  property_count: 4
  slug: salesforce-experience-cloud-record-ui-representation
- name: RecordActionsRepresentation
  property_count: 1
  slug: salesforce-experience-cloud-recordactionsrepresentation
- name: RecordInput
  property_count: 2
  slug: salesforce-experience-cloud-recordinput
- name: RecordLayoutRepresentation
  property_count: 4
  slug: salesforce-experience-cloud-recordlayoutrepresentation
- name: RecordRepresentation
  property_count: 11
  slug: salesforce-experience-cloud-recordrepresentation
- name: RecordTypeInfo
  property_count: 8
  slug: salesforce-experience-cloud-recordtypeinfo
- name: RecordUiRepresentation
  property_count: 4
  slug: salesforce-experience-cloud-recorduirepresentation
- name: Reputation
  property_count: 2
  slug: salesforce-experience-cloud-reputation
- name: SearchResult
  property_count: 1
  slug: salesforce-experience-cloud-search-result
- name: SearchResult
  property_count: 1
  slug: salesforce-experience-cloud-searchresult
- name: Experience Cloud Site
  property_count: 19
  slug: salesforce-experience-cloud-site
- name: SObjectBasicInfo
  property_count: 2
  slug: salesforce-experience-cloud-sobject-basic-info
- name: sObject Record
  property_count: 11
  slug: salesforce-experience-cloud-sobject-record
- name: SObjectBasicInfo
  property_count: 2
  slug: salesforce-experience-cloud-sobjectbasicinfo
- name: SObjectDescribeBrief
  property_count: 26
  slug: salesforce-experience-cloud-sobjectdescribebrief
- name: SObjectRecord
  property_count: 2
  slug: salesforce-experience-cloud-sobjectrecord
- name: TemplateCollection
  property_count: 2
  slug: salesforce-experience-cloud-template-collection
- name: Template
  property_count: 9
  slug: salesforce-experience-cloud-template
- name: TemplateCollection
  property_count: 2
  slug: salesforce-experience-cloud-templatecollection
- name: Theme_2
  property_count: 6
  slug: salesforce-experience-cloud-theme-2
- name: ThemeCollection
  property_count: 1
  slug: salesforce-experience-cloud-theme-collection
- name: Theme
  property_count: 4
  slug: salesforce-experience-cloud-theme
- name: ThemeCollection
  property_count: 1
  slug: salesforce-experience-cloud-themecollection
- name: ThemeProperty
  property_count: 4
  slug: salesforce-experience-cloud-themeproperty
- name: TopicCollection
  property_count: 3
  slug: salesforce-experience-cloud-topic-collection
- name: Topic
  property_count: 7
  slug: salesforce-experience-cloud-topic
- name: TopicCollection
  property_count: 3
  slug: salesforce-experience-cloud-topiccollection
- name: TopicInput
  property_count: 2
  slug: salesforce-experience-cloud-topicinput
- name: UpdateCommunityInput
  property_count: 3
  slug: salesforce-experience-cloud-update-community-input
- name: UpdateCommunityInput
  property_count: 3
  slug: salesforce-experience-cloud-updatecommunityinput
- name: UserPage
  property_count: 5
  slug: salesforce-experience-cloud-user-page
- name: UserPage
  property_count: 5
  slug: salesforce-experience-cloud-userpage
json_structures:
- name: Salesforce Experience Cloud Structure
  property_count: 0
  slug: salesforce-experience-cloud-structure
jsonld:
- class_count: 0
  name: Salesforce Experience Cloud Context
  property_count: 14
  slug: salesforce-experience-cloud-context
layout: provider
mcp_servers:
- description: ''
  name: Salesforce DX MCP Server
  slug: salesforce-dx-mcp-server
modified: '2026-08-21'
name: Salesforce Experience Cloud
nav: Providers
network: true
overview: 'Salesforce Experience Cloud publishes 9 API contracts, indexed on the [APIs.io](https://apis.io/) network as 37 APIs, including Actions API, Branding Sets API, Channels API, and 34 more. Tagged areas include CMS, Community, CRM, Customer Portal, and Digital Experience.


  The Salesforce Experience Cloud catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Salesforce Experience Cloud''s developer surface includes CLI, pricing, support, signup flow, authentication, developer portal, documentation, and 86 more developer resources.'
plans:
- name: Salesforce Experience Cloud Plans Pricing
  plan_count: 7
  slug: salesforce-experience-cloud-plans-pricing
- name: Salesforce Experience Cloud Price Estimates
  plan_count: 0
  slug: salesforce-experience-cloud-price-estimates
random_paper: 32
rate_limits:
- limit_count: 1
  name: Salesforce Experience Cloud Rate Limits
  slug: salesforce-experience-cloud-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Salesforce Experience Cloud — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: salesforce-experience-cloud-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Salesforce Experience Cloud API Rules
  rule_count: 9
  severity_counts:
    error: 4
    hint: 2
    info: 0
    warn: 3
  slug: salesforce-experience-cloud-rules
scopes:
- name: Salesforce Experience Cloud Scopes
  scope_count: 5
  slug: salesforce-experience-cloud-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: exemplar
  composite: 70.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.79
      facet: regulatory
      mean: 15.1
      score: 40.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.13
  coverage:
    artifact_dirs: 47
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 22.0
    contract_quality: 75.0
    developer_ergonomics: 76.7
    discoverability: 71.7
    operational_transparency: 40.5
  previous_composite: 70.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 35
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/salesforce-experience-cloud/salesforce-experience-cloud-2026-06-20T193345.png
security:
- kind: authentication
  name: Salesforce Experience Cloud Authentication
  slug: salesforce-experience-cloud-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Salesforce Experience Cloud Domain Security
  slug: salesforce-experience-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: salesforce-experience-cloud
tags:
- CMS
- Community
- CRM
- Customer Portal
- Digital Experience
- Experience Cloud
- Partner Portal
website: https://www.salesforce.com/products/experience-cloud/overview/
---
