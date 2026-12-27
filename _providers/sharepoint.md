---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: templated
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 843
  human_in_the_loop: 6
  name: Microsoft SharePoint Agentic Access
  operation_count: 2047
  slug: sharepoint-agentic-access
  summary_line: 2047 operations · 843 acting · 6 human-in-the-loop
api_count: 1
apis:
- description: Client-side object model for SharePoint that provides access to SharePoint objects through .NET managed or JavaScript libraries.
  name: SharePoint CSOM (Client-Side Object Model)
  slug: csom-client-side-object-model
- description: SharePoint webhooks provide a way to get notified about changes to SharePoint lists and document libraries.
  name: SharePoint Webhooks API
  slug: webhooks-api
- description: 'The Microsoft Graph SharePoint Sites API provides access to SharePoint sites, lists, and document libraries through the unified Microsoft Graph endpoint. It enables developers to manage site content, '
  name: Microsoft Graph SharePoint Sites API
  slug: graph-sites-api
- description: 'The SharePoint Search REST API provides full-text search capabilities across SharePoint content including sites, lists, libraries, and documents. It supports keyword query language, query refinement, '
  name: SharePoint Search REST API
  slug: search-api
- description: 'The SharePoint Framework (SPFx) is a development model for building client-side web parts, extensions, and adaptive card extensions for SharePoint and Microsoft Teams. It uses modern web technologies '
  name: SharePoint Framework (SPFx)
  slug: framework
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The admin.edge API from Microsoft SharePoint — 3 operation(s) for admin.edge.
  name: Microsoft SharePoint Admin.edge API
  phrasing_intents:
  - id: admin.edge.internetExplorerMode.siteLists.ListSites
    intent: List sites in an IE mode site list
    question: Which websites are on my Internet Explorer mode site list?
  - id: admin.edge.internetExplorerMode.siteLists.CreateSites
    intent: Add a site to an IE mode site list
    question: How do I add a website to an IE mode site list?
  - id: admin.edge.internetExplorerMode.siteLists.GetSites
    intent: Get a site in an IE mode site list
    question: What compatibility mode is set on one IE mode site?
  - id: admin.edge.internetExplorerMode.siteLists.UpdateSites
    intent: Update a site in an IE mode site list
    question: Can I change the compatibility mode of a site on an IE mode list?
  - id: admin.edge.internetExplorerMode.siteLists.DeleteSites
    intent: Remove a site from an IE mode site list
    question: How do I remove a website from an IE mode site list?
  - id: admin.edge.internetExplorerMode.siteLists.sites.GetCount-da97
    intent: Count sites in an IE mode site list
    question: How many sites are on my IE mode site list?
  phrasing_ops: 6
  slug: sharepoint-admin-edge-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The groups.group.Functions API from Microsoft SharePoint — 3 operation(s) for groups.group.functions.
  name: Microsoft SharePoint Groups.group.Functions API
  phrasing_intents:
  - id: groups.group.sites.site.getByPath.getActivitiesByInterval-4c35
    intent: Get a folder's activity history
    question: How do I see who edited a folder in a group site over the last week?
  - id: groups.group.sites.site.getByPath.getActivitiesByInterval-ad27
    intent: Get folder activity for a date range
    question: How do I see folder activity between two dates?
  - id: groups.group.sites.site.getByPath.getApplicableContentTypesForList
    intent: List content types a list can use
    question: Which content types can be added to a list in a group site?
  phrasing_ops: 3
  slug: sharepoint-groups-group-functions-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The groups.site API from Microsoft SharePoint — 638 operation(s) for groups.site.
  name: Microsoft SharePoint Groups.site API
  slug: sharepoint-groups-site-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The sites.baseItem API from Microsoft SharePoint — 4 operation(s) for sites.baseitem.
  name: Microsoft SharePoint Sites.base Item API
  phrasing_intents:
  - id: sites.ListItems
    intent: List items in a SharePoint site
    question: What files and folders are in a SharePoint site?
  - id: sites.GetItems
    intent: Get an item in a SharePoint site
    question: How do I fetch one file or folder from a site?
  - id: sites.items.GetCount-1b67
    intent: Count items in a SharePoint site
    question: How many items are in a SharePoint site?
  - id: sites.getByPath.ListItems
    intent: List items at a path in a site
    question: How do I list the items in a folder by its path?
  phrasing_ops: 4
  slug: sharepoint-sites-baseitem-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The sites.baseSitePage API from Microsoft SharePoint — 43 operation(s) for sites.basesitepage.
  name: Microsoft SharePoint Sites.base Site Page API
  phrasing_intents:
  - id: sites.getByPath.ListPages
    intent: List pages in a site subpath
    question: How do I list the pages in a subfolder of a SharePoint site?
  - id: sites.getByPath.CreatePages
    intent: Create a page in a site subpath
    question: Can I create a new page inside a subfolder of a SharePoint site?
  - id: sites.ListPages
    intent: List all pages in a site
    question: What pages exist in a SharePoint site?
  - id: sites.CreatePages
    intent: Create a page in a site's pages list
    question: How do I add a new page to the pages list of a SharePoint site?
  - id: sites.GetPages
    intent: Get a site page
    question: How do I read the metadata of one page in a SharePoint site?
  - id: sites.UpdatePages
    intent: Update a site page
    question: How do I rename an existing page in a SharePoint site?
  - id: sites.DeletePages
    intent: Delete a site page
    question: How do I delete a page from a SharePoint site?
  - id: sites.pages.GetCreatedByUser
    intent: Get who created a site page
    question: Who created a particular page in a SharePoint site?
  phrasing_ops: 70
  slug: sharepoint-sites-basesitepage-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The sites.columnDefinition API from Microsoft SharePoint — 9 operation(s) for sites.columndefinition.
  name: Microsoft SharePoint Sites.column Definition API
  phrasing_intents:
  - id: sites.ListColumns
    intent: List a site's reusable columns
    question: What reusable columns are defined on a SharePoint site?
  - id: sites.CreateColumns
    intent: Create a reusable column on a site
    question: How do I add a new reusable column to a SharePoint site?
  - id: sites.GetColumns
    intent: Get a reusable column on a site
    question: What type and default value does a specific reusable column on a site have?
  - id: sites.UpdateColumns
    intent: Update a reusable column on a site
    question: How do I change the default value of an existing reusable column?
  - id: sites.DeleteColumns
    intent: Delete a reusable column from a site
    question: How do I delete a reusable column from a SharePoint site?
  - id: sites.columns.GetSourceColumn
    intent: Get the source column of a site column
    question: Which column does a content type column inherit its definition from?
  - id: sites.columns.GetCount-a8bb
    intent: Count a site's reusable columns
    question: How many reusable columns does a SharePoint site have?
  - id: sites.ListExternalColumns
    intent: List external columns on a site
    question: What external columns are defined on a SharePoint site?
  phrasing_ops: 13
  slug: sharepoint-sites-columndefinition-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The sites.contentType API from Microsoft SharePoint — 26 operation(s) for sites.contenttype.
  name: Microsoft SharePoint Sites.content Type API
  phrasing_intents:
  - id: sites.ListContentTypes
    intent: List content types in a site
    question: What content types exist in a SharePoint site?
  - id: sites.CreateContentTypes
    intent: Create a content type in a site
    question: How do I create a new content type in a SharePoint site?
  - id: sites.GetContentTypes
    intent: Get a content type in a site
    question: What columns and settings does a site content type have?
  - id: sites.UpdateContentTypes
    intent: Update a content type in a site
    question: How do I rename a content type in a SharePoint site?
  - id: sites.DeleteContentTypes
    intent: Delete a content type from a site
    question: How do I remove a content type from a SharePoint site?
  - id: sites.contentTypes.GetBase
    intent: Get a content type's parent
    question: Which content type does a site content type inherit from?
  - id: sites.contentTypes.ListBaseTypes
    intent: List content types that inherit from a content type
    question: Which content types inherit from this one?
  - id: sites.contentTypes.GetBaseTypes
    intent: Get one ancestor type of a content type
    question: Can I fetch a single ancestor content type by id?
  phrasing_ops: 36
  slug: sharepoint-sites-contenttype-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The sites.drive API from Microsoft SharePoint — 6 operation(s) for sites.drive.
  name: Microsoft SharePoint Sites.drive API
  phrasing_intents:
  - id: sites.GetDrive
    intent: Get the default drive of a site
    question: What is the default document library drive of a SharePoint site?
  - id: sites.ListDrives
    intent: List the drives of a site
    question: Which document libraries (drives) exist under a SharePoint site?
  - id: sites.GetDrives
    intent: Get one drive of a site
    question: How do I fetch a specific document library drive from a site?
  - id: sites.drives.GetCount-5071
    intent: Count the drives of a site
    question: How many document libraries are on a SharePoint site?
  - id: sites.getByPath.GetDrive
    intent: Get the default drive of a site by path
    question: How do I get the default drive of a site using a relative path?
  - id: sites.getByPath.ListDrives
    intent: List drives of a site by path
    question: Which drives exist under a site when I give a relative path?
  phrasing_ops: 6
  slug: sharepoint-sites-drive-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The sites.itemAnalytics API from Microsoft SharePoint — 12 operation(s) for sites.itemanalytics.
  name: Microsoft SharePoint Sites.item Analytics API
  phrasing_intents:
  - id: sites.GetAnalytics
    intent: Get a site's view activity analytics
    question: How many times has my SharePoint site been viewed?
  - id: sites.UpdateAnalytics
    intent: Update a site's analytics
    question: Can I update the analytics object on a site?
  - id: sites.DeleteAnalytics
    intent: Delete a site's analytics
    question: Can I clear the analytics data for a site?
  - id: sites.analytics.GetAllTime
    intent: Get a site's all-time analytics
    question: What are the all-time view statistics for a site?
  - id: sites.analytics.ListItemActivityStats
    intent: List a site's item activity stats
    question: Which files on my site were accessed most recently?
  - id: sites.analytics.CreateItemActivityStats
    intent: Add item activity stats to a site
    question: How do I record new item activity stats for a site?
  - id: sites.analytics.GetItemActivityStats
    intent: Get one item activity stat from a site
    question: What does one item activity stat on a site show?
  - id: sites.analytics.UpdateItemActivityStats
    intent: Update an item activity stat on a site
    question: Can I edit an existing item activity stat on a site?
  phrasing_ops: 23
  slug: sharepoint-sites-itemanalytics-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The sites.list API from Microsoft SharePoint — 89 operation(s) for sites.list.
  name: Microsoft SharePoint Sites.list API
  phrasing_intents:
  - id: sites.ListLists
    intent: List the lists in a SharePoint site
    question: What lists exist in a SharePoint site?
  - id: sites.CreateLists
    intent: Create a list in a SharePoint site
    question: How do I create a new list in a SharePoint site?
  - id: sites.GetLists
    intent: Get a list's metadata in a site
    question: How do I see the metadata of one list in a SharePoint site?
  - id: sites.UpdateLists
    intent: Rename or change a list's columns
    question: How do I rename a list in a SharePoint site?
  - id: sites.DeleteLists
    intent: Delete a list from a SharePoint site
    question: How do I delete a list from a SharePoint site?
  - id: sites.lists.ListColumns
    intent: List columns in a SharePoint list
    question: What columns are defined in a SharePoint list?
  - id: sites.lists.CreateColumns
    intent: Add a column to a list
    question: How do I add a new column to a SharePoint list?
  - id: sites.lists.GetColumns
    intent: Get a column's definition in a list
    question: How do I see the definition of one column in a SharePoint list?
  phrasing_ops: 137
  slug: sharepoint-sites-list-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The sites.onenote API from Microsoft SharePoint — 104 operation(s) for sites.onenote.
  name: Microsoft SharePoint Sites.onenote API
  phrasing_intents:
  - id: sites.getByPath.GetOnenote
    intent: Get the OneNote service for a site path
    question: How do I access the OneNote service for a site using a path?
  - id: sites.getByPath.UpdateOnenote
    intent: Update the OneNote service for a site path
    question: How do I update the OneNote service for a site path?
  - id: sites.getByPath.DeleteOnenote
    intent: Delete the OneNote service for a site path
    question: How do I remove the OneNote service from a site path?
  - id: sites.GetOnenote
    intent: Get the OneNote service for a site
    question: How do I access the OneNote service for a SharePoint site?
  - id: sites.UpdateOnenote
    intent: Update the OneNote service for a site
    question: How do I update the OneNote service for a SharePoint site?
  - id: sites.DeleteOnenote
    intent: Delete the OneNote service for a site
    question: How do I remove the OneNote service from a site?
  - id: sites.onenote.ListNotebooks
    intent: List notebooks in a site's OneNote service
    question: Which OneNote notebooks are in a SharePoint site?
  - id: sites.onenote.CreateNotebooks
    intent: Create a notebook in a SharePoint site
    question: How do I start a brand-new OneNote notebook on a SharePoint site?
  phrasing_ops: 156
  slug: sharepoint-sites-onenote-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The sites.permission API from Microsoft SharePoint — 6 operation(s) for sites.permission.
  name: Microsoft SharePoint Sites.permission API
  phrasing_intents:
  - id: sites.getByPath.ListPermissions
    intent: List permissions on a site path
    question: Who has access to a folder or file at a specific path on a SharePoint site?
  - id: sites.getByPath.CreatePermissions
    intent: Share a site path with people
    question: How do I share a folder or file at a specific path on a site with someone?
  - id: sites.ListPermissions
    intent: List a site's permissions
    question: What permissions are set on a SharePoint site?
  - id: sites.CreatePermissions
    intent: Share a site with people
    question: How do I share a whole SharePoint site with someone?
  - id: sites.GetPermissions
    intent: Get a site permission
    question: What roles does a specific permission on a site grant?
  - id: sites.UpdatePermissions
    intent: Change a site permission's roles
    question: Can I change the roles granted by an existing site permission?
  - id: sites.DeletePermissions
    intent: Revoke a site permission
    question: How do I stop someone from accessing a site by revoking their permission?
  - id: sites.site.permissions.permission.grant
    intent: Grant access to a sharing link
    question: How do I grant access to a sharing link to specific recipients?
  phrasing_ops: 10
  slug: sharepoint-sites-permission-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The sites.richLongRunningOperation API from Microsoft SharePoint — 4 operation(s) for sites.richlongrunningoperation.
  name: Microsoft SharePoint Sites.rich Long Running Operation API
  phrasing_intents:
  - id: sites.getByPath.ListOperations
    intent: List long-running operations on a site by path
    question: How do I see the long-running operations on a site when I know its server-relative path?
  - id: sites.getByPath.CreateOperations
    intent: Create a long-running operation on a site by path
    question: How do I register a long-running operation on a site using its server-relative path?
  - id: sites.ListOperations
    intent: List long-running operations on a site
    question: What long-running operations have been run on a site?
  - id: sites.CreateOperations
    intent: Create a long-running operation on a site
    question: How do I start a long-running operation on a site?
  - id: sites.GetOperations
    intent: Get a long-running operation on a site
    question: How do I check the status of a long-running operation on a site?
  - id: sites.UpdateOperations
    intent: Update a long-running operation on a site
    question: How do I update the error or progress of an operation on a site?
  - id: sites.DeleteOperations
    intent: Delete a long-running operation on a site
    question: How do I remove a long-running operation from a site?
  - id: sites.operations.GetCount-71b0
    intent: Count long-running operations on a site
    question: How many long-running operations has a site had?
  phrasing_ops: 8
  slug: sharepoint-sites-richlongrunningoperation-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The sites.site.Actions API from Microsoft SharePoint — 2 operation(s) for sites.site.actions.
  name: Microsoft SharePoint Sites.site.Actions API
  phrasing_intents:
  - id: sites.add
    intent: Follow a site
    question: How do I follow a SharePoint site?
  - id: sites.remove
    intent: Unfollow a site
    question: How do I unfollow a site I no longer need?
  phrasing_ops: 2
  slug: sharepoint-sites-site-actions-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The sites.site API from Microsoft SharePoint — 7 operation(s) for sites.site.
  name: Microsoft SharePoint Sites.site API
  phrasing_intents:
  - id: sites.site.ListSite
    intent: List all sites in the organization
    question: How do I find every SharePoint site in my organization?
  - id: sites.site.GetSite
    intent: Get a SharePoint site
    question: What are the properties of a specific SharePoint site?
  - id: sites.site.UpdateSite
    intent: Rename a SharePoint site
    question: How do I rename a SharePoint site?
  - id: sites.getByPath.ListSites
    intent: List sub-sites under a path
    question: How do I list the sub-sites under a site at a given path?
  - id: sites.ListSites
    intent: List sub-sites of a site
    question: What sub-sites sit under a given site?
  - id: sites.GetSites
    intent: Get one sub-site by ID
    question: How do I fetch a single sub-site by its ID?
  - id: sites.sites.GetCount-f499
    intent: Count sub-sites under a site
    question: How many sub-sites does a site have?
  - id: sites.GetCount-6254
    intent: Count all sites in the organization
    question: How many sites exist across the whole organization?
  phrasing_ops: 8
  slug: sharepoint-sites-site-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The sites.site.Functions API from Microsoft SharePoint — 9 operation(s) for sites.site.functions.
  name: Microsoft SharePoint Sites.site.Functions API
  phrasing_intents:
  - id: sites.site.getActivitiesByInterval-4c35
    intent: Get site activity for a site
    question: How do I see the activity history of a SharePoint site?
  - id: sites.site.getActivitiesByInterval-ad27
    intent: Get site activity for a date range
    question: How do I get a SharePoint site's activity for a specific start and end date?
  - id: sites.site.getApplicableContentTypesForList
    intent: List content types a list can have
    question: Which content types can be added to a SharePoint list?
  - id: sites.site.getByPath
    intent: Look up a SharePoint site by path
    question: How do I resolve a SharePoint site path like /sites/contoso to its site ID?
  - id: sites.site.getByPath.getActivitiesByInterval-4c35
    intent: List activity across the site
    question: What has been happening in this SharePoint site recently?
  - id: sites.site.getByPath.getActivitiesByInterval-ad27
    intent: Get activity for a date range
    question: Can I break down site activity by day or week for a given time window?
  - id: sites.site.getByPath.getApplicableContentTypesForList
    intent: List content types a list can use
    question: Which content types can I add to a particular list on this site?
  - id: sites.delta
    intent: Get incremental changes to sites
    question: How do I sync my local store of SharePoint sites with only the changes?
  phrasing_ops: 9
  slug: sharepoint-sites-site-functions-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The sites.store API from Microsoft SharePoint — 310 operation(s) for sites.store.
  name: Microsoft SharePoint Sites.store API
  slug: sharepoint-sites-store-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The sites.user API from Microsoft SharePoint — 10 operation(s) for sites.user.
  name: Microsoft SharePoint Sites.user API
  phrasing_intents:
  - id: sites.GetCreatedByUser
    intent: Get who created a SharePoint site
    question: Who created a SharePoint site?
  - id: sites.createdByUser.GetMailboxSettings
    intent: Get mailbox settings of a site's creator
    question: What mailbox settings does the user who created a site have?
  - id: sites.createdByUser.UpdateMailboxSettings
    intent: Update mailbox settings of a site's creator
    question: How do I change the time zone of the user who created a site?
  - id: sites.createdByUser.ListServiceProvisioningErrors
    intent: List provisioning errors for a site's creator
    question: What provisioning errors exist for the user who created a site?
  - id: sites.createdByUser.ServiceProvisioningErrors.GetCount-c398
    intent: Count provisioning errors for a site's creator
    question: How many provisioning errors does the creator of a site have?
  - id: sites.GetLastModifiedByUser
    intent: Get who last modified a SharePoint site
    question: Who last modified a SharePoint site?
  - id: sites.lastModifiedByUser.GetMailboxSettings
    intent: Get mailbox settings of a site's last editor
    question: What mailbox settings does the user who last edited a site have?
  - id: sites.lastModifiedByUser.UpdateMailboxSettings
    intent: Update mailbox settings of a site's last editor
    question: How do I change the time zone of the user who last edited a site?
  phrasing_ops: 12
  slug: sharepoint-sites-user-api
arazzos:
- description: Find an item by title and create it only when missing, then read it back.
  name: SharePoint Ensure a List Item Exists
  slug: sharepoint-ensure-list-item-workflow
- description: Create, read, update, verify, and delete a list item as an end-to-end conformance run.
  name: SharePoint List Item Full Lifecycle
  slug: sharepoint-list-item-lifecycle-workflow
- description: Create a list only if it does not already exist, read it back, and seed an item.
  name: SharePoint Provision a List and Seed Its First Item
  slug: sharepoint-provision-list-workflow
- description: Run a search query, take the top hit's path, and fetch the document bytes.
  name: SharePoint Search for a Document and Download It
  slug: sharepoint-search-and-download-workflow
- description: Escalate from a cheap reachability probe to identity, site detail, and visible lists.
  name: SharePoint Verify Site Connection and Identity
  slug: sharepoint-site-connection-check-workflow
- description: Walk a site from its title down through lists, recent items, and library files.
  name: SharePoint Site Content Inventory
  slug: sharepoint-site-content-inventory-workflow
- description: Survey a library folder, upload a file with overwrite, then read the bytes back.
  name: SharePoint Upload a Document and Verify It
  slug: sharepoint-upload-document-workflow
artifact_total: 156
collections:
- collection_type: postman
  name: SharePoint REST Files API
  slug: postman-sharepoint-files-api
- collection_type: postman
  name: SharePoint REST Files Items API
  slug: postman-sharepoint-items-api
- collection_type: postman
  name: SharePoint REST Files Lists API
  slug: postman-sharepoint-lists-api
- collection_type: postman
  name: SharePoint REST Files Search API
  slug: postman-sharepoint-search-api
- collection_type: postman
  name: SharePoint REST Files Sites API
  slug: postman-sharepoint-sites-api
- collection_type: postman
  name: SharePoint REST Files User Profiles API
  slug: postman-sharepoint-user-profiles-api
- collection_type: open
  name: SharePoint REST Files API
  slug: open-sharepoint-files-api
- collection_type: open
  name: SharePoint REST Files Items API
  slug: open-sharepoint-items-api
- collection_type: open
  name: SharePoint REST Files Lists API
  slug: open-sharepoint-lists-api
- collection_type: open
  name: SharePoint REST Files Search API
  slug: open-sharepoint-search-api
- collection_type: open
  name: SharePoint REST Files Sites API
  slug: open-sharepoint-sites-api
- collection_type: open
  name: SharePoint REST Files User Profiles API
  slug: open-sharepoint-user-profiles-api
common:
- group: design
  href: https://artifacts.apis.io/sharepoint/rules/sharepoint-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/sharepoint-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/sharepoint/rules/sharepoint-rules.yml
  title: ''
  type: Spectral
  url: rules/sharepoint-rules.yml
- group: design
  href: https://artifacts.apis.io/sharepoint/rules/sharepoint-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/sharepoint-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/sharepoint/json-ld/sharepoint-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sharepoint-context.jsonld
- group: design
  href: https://artifacts.apis.io/sharepoint/vocabulary/sharepoint-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sharepoint-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sharepoint/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.microsoft.com/en-us/trust-center
- group: operate
  title: ''
  type: Deprecation
  url: https://learn.microsoft.com/en-us/graph/versioning-and-support#deprecation
- group: build
  href: https://artifacts.apis.io/sharepoint/mcp/sharepoint-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/sharepoint-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/sharepoint/hosts/sharepoint-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sharepoint-hosts.yml
- group: build
  href: https://artifacts.apis.io/sharepoint/integrations/sharepoint-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/sharepoint-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sharepoint/vendors/sharepoint-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sharepoint-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/adaptive-cards/sdk/rendering-cards/android/getting-started
- group: commercial
  href: https://artifacts.apis.io/sharepoint/plans/sharepoint-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sharepoint-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sharepoint/rate-limits/sharepoint-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sharepoint-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sharepoint/finops/sharepoint-finops.yml
  title: ''
  type: FinOps
  url: finops/sharepoint-finops.yml
- group: start
  title: ''
  type: Portal
  url: https://portal.azure.com/
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/sharepoint/dev/
- group: build
  title: ''
  type: SDKs
  url: https://learn.microsoft.com/en-us/sharepoint/dev/sp-add-ins/complete-basic-operations-using-sharepoint-rest-endpoints
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/en-us/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: company
  title: ''
  type: Blog
  url: https://techcommunity.microsoft.com/t5/s/gxcuf89792/rss/board?board.id=SPBlog
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/microsoft-sharepoint/overview
- group: agent
  href: https://artifacts.apis.io/sharepoint/agentic-access/sharepoint-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sharepoint-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sharepoint/authentication/sharepoint-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sharepoint-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sharepoint/scopes/sharepoint-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sharepoint-scopes.yml
- group: build
  href: https://artifacts.apis.io/sharepoint/packages/sharepoint-packages.yml
  title: ''
  type: Packages
  url: packages/sharepoint-packages.yml
- group: agent
  href: https://artifacts.apis.io/sharepoint/well-known/sharepoint-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sharepoint-well-known.yml
- group: auth
  href: https://artifacts.apis.io/sharepoint/well-known/sharepoint-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sharepoint-security.txt
- group: agent
  href: https://artifacts.apis.io/sharepoint/mcp/sharepoint-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sharepoint-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sharepoint/llms/sharepoint-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sharepoint-llms.txt
- group: other
  href: https://artifacts.apis.io/sharepoint/overlays/sharepoint-rest-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sharepoint-rest-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/sharepoint/conformance/sharepoint-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sharepoint-conformance.yml
- group: design
  href: https://artifacts.apis.io/sharepoint/errors/sharepoint-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sharepoint-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sharepoint/lifecycle/sharepoint-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sharepoint-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/sharepoint/security/sharepoint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sharepoint-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sharepoint/security/sharepoint-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sharepoint-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sharepoint/security/sharepoint-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sharepoint-trust-center.yml
- group: start
  href: https://artifacts.apis.io/sharepoint/sandbox/sharepoint-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sharepoint-sandbox.yml
- group: design
  href: https://artifacts.apis.io/sharepoint/conventions/sharepoint-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sharepoint-conventions.yml
- group: operate
  href: https://artifacts.apis.io/sharepoint/changelog/sharepoint-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sharepoint-changelog.yml
- group: build
  href: https://artifacts.apis.io/sharepoint/cli/sharepoint-cli.yml
  title: ''
  type: CLI
  url: cli/sharepoint-cli.yml
- group: design
  href: https://artifacts.apis.io/sharepoint/components/sharepoint-components.yml
  title: ''
  type: Components
  url: components/sharepoint-components.yml
- group: design
  href: https://artifacts.apis.io/sharepoint/data-model/sharepoint-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sharepoint-data-model.yml
- group: design
  href: https://artifacts.apis.io/sharepoint/arazzo/sharepoint-site-connection-check-workflow.yml
  title: Microsoft SharePoint Verify Site Connection and Identity
  type: Arazzo
  url: arazzo/sharepoint-site-connection-check-workflow.yml
- group: design
  href: https://artifacts.apis.io/sharepoint/arazzo/sharepoint-provision-list-workflow.yml
  title: Microsoft SharePoint Provision a List and Seed Its First Item
  type: Arazzo
  url: arazzo/sharepoint-provision-list-workflow.yml
- group: design
  href: https://artifacts.apis.io/sharepoint/arazzo/sharepoint-ensure-list-item-workflow.yml
  title: Microsoft SharePoint Ensure a List Item Exists
  type: Arazzo
  url: arazzo/sharepoint-ensure-list-item-workflow.yml
- group: design
  href: https://artifacts.apis.io/sharepoint/arazzo/sharepoint-list-item-lifecycle-workflow.yml
  title: Microsoft SharePoint List Item Full Lifecycle
  type: Arazzo
  url: arazzo/sharepoint-list-item-lifecycle-workflow.yml
- group: design
  href: https://artifacts.apis.io/sharepoint/arazzo/sharepoint-upload-document-workflow.yml
  title: Microsoft SharePoint Upload a Document and Verify It
  type: Arazzo
  url: arazzo/sharepoint-upload-document-workflow.yml
- group: design
  href: https://artifacts.apis.io/sharepoint/arazzo/sharepoint-search-and-download-workflow.yml
  title: Microsoft SharePoint Search for a Document and Download It
  type: Arazzo
  url: arazzo/sharepoint-search-and-download-workflow.yml
- group: design
  href: https://artifacts.apis.io/sharepoint/arazzo/sharepoint-site-content-inventory-workflow.yml
  title: Microsoft SharePoint Site Content Inventory
  type: Arazzo
  url: arazzo/sharepoint-site-content-inventory-workflow.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SharePoint
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sharepoint
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.microsoft.com/en-us/sharepoint
- group: build
  title: ''
  type: CodeExamples
  url: https://pnp.github.io/
- group: operate
  title: ''
  type: Community
  url: https://techcommunity.microsoft.com/t5/sharepoint/ct-p/SharePoint
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/en-us/sharepoint
- group: commercial
  title: ''
  type: Pricing
  url: https://www.microsoft.com/en-us/microsoft-365/sharepoint/compare-sharepoint-plans
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.microsoft/
- group: commercial
  href: https://artifacts.apis.io/sharepoint/terms/sharepoint-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sharepoint-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sharepoint/eligibility/sharepoint-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sharepoint-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sharepoint/ai-preferences/sharepoint-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sharepoint-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sharepoint/data-license/sharepoint-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sharepoint-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sharepoint/spfx-dev-skills
created: '2024'
description: Microsoft SharePoint is a web-based collaborative platform that integrates with Microsoft Office. It provides enterprise content management, document management, and collaboration capabilities.
examples:
- key_count: 1
  name: Microsoft SharePoint File Collection Example
  slug: sharepoint-file-collection-example
- key_count: 9
  name: Microsoft SharePoint File Example
  slug: sharepoint-file-example
- key_count: 1
  name: Microsoft SharePoint List Collection Example
  slug: sharepoint-list-collection-example
- key_count: 6
  name: Microsoft SharePoint List Create Request Example
  slug: sharepoint-list-create-request-example
- key_count: 9
  name: Microsoft SharePoint List Example
  slug: sharepoint-list-example
- key_count: 1
  name: Microsoft SharePoint List Item Collection Example
  slug: sharepoint-list-item-collection-example
- key_count: 2
  name: Microsoft SharePoint List Item Create Request Example
  slug: sharepoint-list-item-create-request-example
- key_count: 6
  name: Microsoft SharePoint List Item Example
  slug: sharepoint-list-item-example
- key_count: 1
  name: Microsoft SharePoint Search Result Example
  slug: sharepoint-search-result-example
- key_count: 7
  name: Microsoft SharePoint User Profile Example
  slug: sharepoint-user-profile-example
- key_count: 9
  name: Microsoft SharePoint Web Example
  slug: sharepoint-web-example
features:
- description: Create, read, update, and delete SharePoint sites and subsites.
  name: Sites and Webs
- description: Full CRUD operations on lists, document libraries, and list items.
  name: Lists and Libraries
- description: Upload, download, check in/out, and manage documents and file versions.
  name: Document Management
- description: Create folder hierarchies and manage files within document libraries.
  name: Folders and Files
- description: Manage site, list, and item-level permissions with role assignments.
  name: Permissions and Security
- description: Full-text search across sites, documents, and content using the Search REST API.
  name: Search
- description: Access user profile properties, people search, and organizational data.
  name: User Profiles
- description: Manage content types, site columns, and metadata schemas.
  name: Content Types
- description: Subscribe to change notifications for lists and libraries via webhooks.
  name: Webhooks
- description: Access SharePoint data through Microsoft Graph API for unified Microsoft 365 integration.
  name: Microsoft Graph Integration
- description: Combine multiple REST operations into a single batch request.
  name: Batch Requests
- description: Filter, select, expand, and order data using OData query operators.
  name: OData Query Support
finops:
- has_sources: true
  method: generated
  name: Microsoft SharePoint Finops
  primary_unit: ''
  service_category: Collaboration / Document Management SaaS
  slug: sharepoint-finops
  template: false
image: /assets/icons/sharepoint.png
integrations:
- description: Native integration with Teams, OneDrive, Outlook, and other Microsoft 365 apps.
  name: Microsoft 365
- description: Unified API access to SharePoint alongside all Microsoft 365 services.
  name: Microsoft Graph
- description: Power Apps, Power Automate, and Power BI integration for low-code solutions.
  name: Power Platform
- description: Azure AD for authentication, Azure Functions for serverless processing.
  name: Azure
- description: SharePoint powers file storage and document collaboration in Microsoft Teams.
  name: Teams
json_schemas:
- name: Base collection pagination and count responses
  property_count: 2
  slug: sharepoint-base-collection-pagination-count-response
- name: Base delta function response
  property_count: 2
  slug: sharepoint-base-delta-function-response
- name: FileCollection
  property_count: 1
  slug: sharepoint-file-collection
- name: File
  property_count: 9
  slug: sharepoint-file
- name: GenericObject
  property_count: 0
  slug: sharepoint-generic-object
- name: ListCollection
  property_count: 1
  slug: sharepoint-list-collection
- name: ListCreateRequest
  property_count: 6
  slug: sharepoint-list-create-request
- name: ListItemCollection
  property_count: 1
  slug: sharepoint-list-item-collection
- name: ListItemCreateRequest
  property_count: 2
  slug: sharepoint-list-item-create-request
- name: ListItem
  property_count: 6
  slug: sharepoint-list-item
- name: List
  property_count: 9
  slug: sharepoint-list
- name: microsoft.graph.baseItem
  property_count: 13
  slug: sharepoint-microsoft-graph-base-item
- name: microsoft.graph.baseSitePage
  property_count: 16
  slug: sharepoint-microsoft-graph-base-site-page
- name: microsoft.graph.browserSite
  property_count: 14
  slug: sharepoint-microsoft-graph-browser-site
- name: microsoft.graph.columnDefinition
  property_count: 34
  slug: sharepoint-microsoft-graph-column-definition
- name: microsoft.graph.columnLink
  property_count: 3
  slug: sharepoint-microsoft-graph-column-link
- name: microsoft.graph.contentType
  property_count: 21
  slug: sharepoint-microsoft-graph-content-type
- name: CopyNotebookModel
  property_count: 16
  slug: sharepoint-microsoft-graph-copy-notebook-model
- name: microsoft.graph.driveItem
  property_count: 46
  slug: sharepoint-microsoft-graph-drive-item
- name: driveRecipient
  property_count: 4
  slug: sharepoint-microsoft-graph-drive-recipient
- name: microsoft.graph.drive
  property_count: 24
  slug: sharepoint-microsoft-graph-drive
- name: microsoft.graph.horizontalSection
  property_count: 5
  slug: sharepoint-microsoft-graph-horizontal-section
- name: microsoft.graph.itemActivity
  property_count: 6
  slug: sharepoint-microsoft-graph-item-activity
- name: microsoft.graph.itemActivityStat
  property_count: 12
  slug: sharepoint-microsoft-graph-item-activity-stat
- name: microsoft.graph.itemAnalytics
  property_count: 5
  slug: sharepoint-microsoft-graph-item-analytics
- name: itemReference
  property_count: 9
  slug: sharepoint-microsoft-graph-item-reference
- name: mailboxSettings
  property_count: 10
  slug: sharepoint-microsoft-graph-mailbox-settings
- name: microsoft.graph.notebook
  property_count: 16
  slug: sharepoint-microsoft-graph-notebook
- name: microsoft.graph.onenotePage
  property_count: 15
  slug: sharepoint-microsoft-graph-onenote-page
- name: microsoft.graph.onenote
  property_count: 8
  slug: sharepoint-microsoft-graph-onenote
- name: microsoft.graph.onenoteSection
  property_count: 14
  slug: sharepoint-microsoft-graph-onenote-section
- name: microsoft.graph.permission
  property_count: 13
  slug: sharepoint-microsoft-graph-permission
- name: microsoft.graph.richLongRunningOperation
  property_count: 11
  slug: sharepoint-microsoft-graph-rich-long-running-operation
- name: microsoft.graph.sectionGroup
  property_count: 14
  slug: sharepoint-microsoft-graph-section-group
- name: microsoft.graph.sitePage
  property_count: 24
  slug: sharepoint-microsoft-graph-site-page
- name: microsoft.graph.site
  property_count: 34
  slug: sharepoint-microsoft-graph-site
- name: microsoft.graph.subscription
  property_count: 19
  slug: sharepoint-microsoft-graph-subscription
- name: microsoft.graph.termStore.group
  property_count: 8
  slug: sharepoint-microsoft-graph-term-store-group
- name: microsoft.graph.termStore.relation
  property_count: 6
  slug: sharepoint-microsoft-graph-term-store-relation
- name: microsoft.graph.termStore.set
  property_count: 10
  slug: sharepoint-microsoft-graph-term-store-set
- name: microsoft.graph.termStore.store
  property_count: 6
  slug: sharepoint-microsoft-graph-term-store-store
- name: microsoft.graph.termStore.term
  property_count: 10
  slug: sharepoint-microsoft-graph-term-store-term
- name: microsoft.graph.user
  property_count: 139
  slug: sharepoint-microsoft-graph-user
- name: webPartPosition
  property_count: 5
  slug: sharepoint-microsoft-graph-web-part-position
- name: SearchResult
  property_count: 1
  slug: sharepoint-search-result
- name: UserProfile
  property_count: 7
  slug: sharepoint-user-profile
- name: Web
  property_count: 9
  slug: sharepoint-web
json_structures:
- name: Microsoft SharePoint File Collection Structure
  property_count: 1
  slug: sharepoint-file-collection-structure
- name: Microsoft SharePoint File Structure
  property_count: 9
  slug: sharepoint-file-structure
- name: Microsoft SharePoint List Collection Structure
  property_count: 1
  slug: sharepoint-list-collection-structure
- name: Microsoft SharePoint List Create Request Structure
  property_count: 6
  slug: sharepoint-list-create-request-structure
- name: Microsoft SharePoint List Item Collection Structure
  property_count: 1
  slug: sharepoint-list-item-collection-structure
- name: Microsoft SharePoint List Item Create Request Structure
  property_count: 2
  slug: sharepoint-list-item-create-request-structure
- name: Microsoft SharePoint List Item Structure
  property_count: 6
  slug: sharepoint-list-item-structure
- name: Microsoft SharePoint List Structure
  property_count: 9
  slug: sharepoint-list-structure
- name: Microsoft SharePoint Search Result Structure
  property_count: 1
  slug: sharepoint-search-result-structure
- name: Microsoft SharePoint User Profile Structure
  property_count: 7
  slug: sharepoint-user-profile-structure
- name: Microsoft SharePoint Web Structure
  property_count: 9
  slug: sharepoint-web-structure
jsonld:
- class_count: 11
  name: Sharepoint Context
  property_count: 35
  slug: sharepoint-context
layout: provider
mcp_servers:
- description: Remote MCP server at agent365.svc.cloud.microsoft over HTTP requiring OAuth; 35 tools listed.
  name: Work IQ SharePoint
  slug: work-iq-sharepoint
modified: '2026-11-05'
name: Microsoft SharePoint
nav: Providers
network: true
overview: 'Microsoft SharePoint publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Admin.edge API, Groups.group.Functions API, Groups.site API, and 20 more. Tagged areas include Collaboration, Document Management, Enterprise Content Management, Intranet, and Microsoft.


  The Microsoft SharePoint catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Microsoft SharePoint''s developer surface includes getting-started guide, developer portal, documentation, engineering blog, authentication, sandbox, changelog, and 60 more developer resources.'
plans:
- name: Microsoft SharePoint Plans Pricing
  plan_count: 5
  slug: sharepoint-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 27
  name: Microsoft SharePoint Rate Limits
  slug: sharepoint-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Microsoft SharePoint — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: sharepoint-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Microsoft SharePoint API Rules
  rule_count: 45
  severity_counts:
    error: 35
    hint: 0
    info: 3
    warn: 7
  slug: sharepoint-rules
- authorship: generated
  effective_rule_count: 60
  extends:
  - spectral:oas
  name: Microsoft SharePoint API Rules
  rule_count: 19
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 5
  slug: sharepoint-spectral-rules
scopes:
- name: Microsoft SharePoint Scopes
  scope_count: 5
  slug: sharepoint-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: strong
  composite: 63.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.71
  coverage:
    artifact_dirs: 50
    catalog_earned: 62.0
    catalog_earned_first_party: 0.0
    catalog_gap: 53.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 67.7
    developer_ergonomics: 85.0
    discoverability: 53.3
    operational_transparency: 50.0
  previous_composite: 63.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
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
    score: 0.0
screenshot: https://apis.io/screenshots/sharepoint/sharepoint-2026-06-20T193748.png
security:
- kind: authentication
  name: Microsoft SharePoint Authentication
  slug: sharepoint-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Microsoft SharePoint Domain Security
  slug: sharepoint-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Microsoft SharePoint Vulnerability Disclosure
  slug: sharepoint-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Microsoft SharePoint Trust Center
  slug: sharepoint-trust-center
  summary_line: SOC 1 Type 2, SOC 2 Type 2, SOC 3, ISO 27001, ISO 27017, ISO 27018, ISO 27701, ISO 22301, ISO 9001, FedRAMP High, HIPAA / HITECH, HITRUST CSF, PCI DSS, GDPR, CSA STAR
skill_count: 3
skills:
- name: sharepoint-manage-list-items
  slug: sharepoint-manage-list-items
  url: https://artifacts.apis.io/sharepoint/skills/sharepoint-manage-list-items.md
- name: sharepoint-search-content
  slug: sharepoint-search-content
  url: https://artifacts.apis.io/sharepoint/skills/sharepoint-search-content.md
- name: sharepoint-upload-and-download-files
  slug: sharepoint-upload-and-download-files
  url: https://artifacts.apis.io/sharepoint/skills/sharepoint-upload-and-download-files.md
slug: sharepoint
solutions:
- description: Cloud-hosted SharePoint as part of Microsoft 365 with REST and Graph APIs.
  name: SharePoint Online
- description: On-premises SharePoint with REST, CSOM, and server-side object model.
  name: SharePoint Server
- description: Modern client-side development framework for building web parts and extensions.
  name: SharePoint Framework (SPFx)
tags:
- Collaboration
- Document Management
- Enterprise Content Management
- Intranet
- Microsoft
use_cases:
- description: Automate document upload, metadata tagging, and approval workflows.
  name: Document Automation
- description: Programmatically manage site pages, news posts, and navigation.
  name: Intranet Content Management
- description: Sync SharePoint list data with external databases and applications.
  name: Data Integration
- description: Migrate content between SharePoint sites or from file shares to SharePoint.
  name: Migration
- description: Build SPFx web parts and extensions with SharePoint Framework.
  name: Custom Applications
- description: Manage retention policies, sensitivity labels, and audit logs.
  name: Compliance and Governance
- description: Build custom search experiences with facets, refiners, and result types.
  name: Search Integration
- description: Trigger and manage automated workflows based on SharePoint events.
  name: Power Automate Flows
website: https://www.microsoft.com/
---
