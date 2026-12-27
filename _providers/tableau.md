---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 0
  name: Tableau Agentic Access
  operation_count: 70
  slug: tableau-agentic-access
  summary_line: 70 operations · 32 acting
api_count: 1
apis:
- description: GraphQL-based API for querying metadata about Tableau content, data sources, and lineage information.
  name: Tableau Metadata API
  slug: tableau-metadata-api
- description: API for creating, reading, and updating Hyper files, which are the data files that power Tableau extracts.
  name: Tableau Hyper API
  slug: tableau-hyper-api
- description: JavaScript API for embedding Tableau visualizations in web applications with advanced interaction capabilities.
  name: Tableau Embedding API
  slug: tableau-embedding-api
- description: Python library for programmatically updating Tableau workbook and data source files.
  name: Tableau Document API
  slug: tableau-document-api
- description: Python library that wraps the Tableau REST API for easier programmatic access.
  name: Tableau Server Client (Python)
  slug: tableau-server-client-python
- description: The Tableau Extensions API allows developers to create dashboard extensions and viz extensions that users can interact with directly in Tableau, enabling integration with other applications and custom
  name: Tableau Extensions API
  slug: tableau-extensions-api
- description: The Tableau Web Data Connector (WDC) provides an SDK for building connectors to any data accessible over HTTP, allowing users to bring external data into Tableau for analysis and visualization.
  name: Tableau Web Data Connector
  slug: tableau-web-data-connector
- description: SDK for developing custom Tableau connectors using ODBC or JDBC drivers, including documentation, example files, a test harness, and a packaging tool for distribution.
  name: Tableau Connector SDK
  slug: tableau-connector-sdk
- description: The Analytics Extensions API allows integration of external analytics engines such as Python, R, MATLAB, and data science platforms with Tableau calculations for advanced analytics.
  name: Tableau Analytics Extensions API
  slug: tableau-analytics-extensions-api
- description: Tableau Webhooks enable event-driven automation by sending HTTP POST notifications to specified URLs when events occur on Tableau Server or Tableau Cloud.
  name: Tableau Webhooks
  slug: tableau-webhooks
- description: The VizQL Data Service provides a programmatic HTTP interface to query published data sources outside of Tableau visualizations, enabling headless data access from any application.
  name: Tableau VizQL Data Service
  slug: tableau-vizql-data-service
- description: The Tableau Pulse API enables programmatic creation, management, and querying of Tableau Pulse metrics and subscriptions, as well as embedding Pulse insights into web applications.
  name: Tableau Pulse API
  slug: tableau-pulse-api
- baseURL: https://[server]/api/[api-version]
  baseurl_source: declared
  description: Sign in and sign out of Tableau Server or Tableau Cloud. You must sign in to obtain an authentication token before calling other methods.
  name: Tableau Authentication API
  phrasing_intents:
  - id: signIn
    intent: Sign in to a site
    question: How do I get an authentication token for a site on Tableau Server?
  - id: signOut
    intent: Sign out of the current session
    question: How do I invalidate my current authentication token?
  - id: switchSite
    intent: Switch to another site on the same server
    question: How do I switch to a different site without logging in again?
  phrasing_ops: 3
  slug: tableau-authentication-api
- baseURL: https://[server]/api/[api-version]
  baseurl_source: declared
  description: Publish, query, update, delete, and download data sources. Data sources define the connection to data and can be shared across multiple workbooks.
  name: Tableau Data Sources API
  phrasing_intents:
  - id: queryDataSources
    intent: List published data sources on a site
    question: Which published data sources live on my Tableau site?
  - id: queryDataSource
    intent: Get a published data source
    question: What are the details of one published data source?
  - id: updateDataSource
    intent: Change a data source's owner, project or certification
    question: How do I reassign a published data source to a different owner or project?
  - id: deleteDataSource
    intent: Delete a published data source
    question: How do I delete a published data source from a site?
  - id: downloadDataSource
    intent: Download a published data source as a .tdsx file
    question: How do I download a published data source to my computer?
  - id: queryDataSourceConnections
    intent: List a data source's data connections
    question: Which databases or files does a published data source connect to?
  - id: getDataSourceRevisions
    intent: List a data source's revisions
    question: What revisions exist for a published data source?
  - id: queryDataSourceTags
    intent: List tags on a data source
    question: Which tags are applied to a published data source?
  phrasing_ops: 11
  slug: tableau-data-sources-api
- baseURL: https://[server]/api/[api-version]
  baseurl_source: declared
  description: Add and remove content items from a user's list of favorites, including workbooks, views, data sources, projects, and flows.
  name: Tableau Favorites API
  phrasing_intents:
  - id: getFavorites
    intent: List a user's favorites
    question: Which workbooks, views and data sources has a user starred?
  - id: addFavorites
    intent: Add items to a user's favorites
    question: How do I star a workbook or view for a user?
  phrasing_ops: 2
  slug: tableau-favorites-api
- baseURL: https://[server]/api/[api-version]
  baseurl_source: declared
  description: Create, update, delete, and query groups. Groups are collections of users that simplify permission management.
  name: Tableau Groups API
  phrasing_intents:
  - id: queryGroups
    intent: List groups on a site
    question: Which groups exist on my Tableau site?
  - id: createGroup
    intent: Create a group on a site
    question: How do I create a new group for site members?
  - id: updateGroup
    intent: Rename or reconfigure a group
    question: Can I rename an existing group?
  - id: deleteGroup
    intent: Delete a group from a site
    question: How do I remove a group from my site?
  - id: getGroupMembers
    intent: List users in a group
    question: Who are the members of a particular group?
  - id: addUserToGroup
    intent: Add a user to a group
    question: How do I add a user to a group?
  - id: removeUserFromGroup
    intent: Remove a user from a group
    question: How do I take a user out of a group?
  phrasing_ops: 7
  slug: tableau-groups-api
- baseURL: https://[server]/api/[api-version]
  baseurl_source: declared
  description: Query and cancel background jobs on a site, including extract refreshes, subscriptions, and flow runs.
  name: Tableau Jobs API
  phrasing_intents:
  - id: queryJobs
    intent: List active background jobs on a site
    question: Which background jobs are still running on my site?
  - id: queryJob
    intent: Get status of one background job
    question: Has a particular background job finished?
  - id: cancelJob
    intent: Cancel a background job
    question: Can I stop a long-running background job?
  phrasing_ops: 3
  slug: tableau-jobs-api
- baseURL: https://[server]/api/[api-version]
  baseurl_source: declared
  description: Query and set permissions on content items including workbooks, data sources, projects, views, and flows.
  name: Tableau Permissions API
  phrasing_intents:
  - id: queryWorkbookPermissions
    intent: List a workbook's permissions
    question: Who has access to a particular workbook?
  - id: addWorkbookPermissions
    intent: Set permissions on a workbook
    question: How do I give a user or group access to a workbook?
  - id: queryDataSourcePermissions
    intent: List a data source's permissions
    question: Who has access to a data source?
  - id: addDataSourcePermissions
    intent: Set permissions on a data source
    question: How do I give a user or group access to a data source?
  - id: queryDefaultWorkbookPermissions
    intent: Get a project's default workbook permissions
    question: What permissions do new workbooks in a project get by default?
  phrasing_ops: 5
  slug: tableau-permissions-api
- baseURL: https://[server]/api/[api-version]
  baseurl_source: declared
  description: Create, update, delete, and query projects. Projects are containers for organizing workbooks, data sources, and other content on a site.
  name: Tableau Projects API
  phrasing_intents:
  - id: queryProjects
    intent: List projects on a site
    question: What projects exist on my site?
  - id: createProject
    intent: Create a project on a site
    question: How do I create a new project on a site?
  - id: updateProject
    intent: Rename or reorganize a project
    question: Can I rename a project or change its description?
  - id: deleteProject
    intent: Delete a project and its contents
    question: What happens to the workbooks and data sources inside a project when I delete it?
  - id: queryDefaultWorkbookPermissions
    intent: Get default workbook permissions for a project
    question: What default permissions apply to workbooks in a project?
  phrasing_ops: 5
  slug: tableau-projects-api
- baseURL: https://[server]/api/[api-version]
  baseurl_source: declared
  description: Create, update, delete, and query schedules for extract refreshes and subscriptions on Tableau Server.
  name: Tableau Schedules API
  phrasing_intents:
  - id: querySchedules
    intent: List extract refresh and subscription schedules
    question: Which extract refresh and subscription schedules exist on my server?
  phrasing_ops: 1
  slug: tableau-schedules-api
- baseURL: https://[server]/api/[api-version]
  baseurl_source: declared
  description: Manage sites on Tableau Server. A site is a collection of users, groups, projects, workbooks, data sources, and other resources.
  name: Tableau Sites API
  phrasing_intents:
  - id: querySites
    intent: List sites on the server
    question: Which sites exist on my Tableau Server?
  - id: createSite
    intent: Create a site
    question: How do I create a new site on Tableau Server?
  - id: querySite
    intent: Get a site's details
    question: What are the settings of a specific site?
  - id: updateSite
    intent: Update a site's settings
    question: How do I rename a site or change its URL namespace?
  - id: deleteSite
    intent: Delete a site
    question: What happens to content when I delete a site?
  phrasing_ops: 5
  slug: tableau-sites-api
- baseURL: https://[server]/api/[api-version]
  baseurl_source: declared
  description: Create, update, delete, and query subscriptions. Subscriptions deliver snapshots of views to users on a schedule.
  name: Tableau Subscriptions API
  phrasing_intents:
  - id: querySubscriptions
    intent: List subscriptions on a site
    question: Which email subscriptions are set up on my Tableau site?
  - id: createSubscription
    intent: Subscribe a user to a view or workbook
    question: How do I email a workbook or view to a user on a schedule?
  - id: querySubscription
    intent: Get a subscription
    question: What schedule and recipient does a specific subscription use?
  - id: updateSubscription
    intent: Change a subscription's schedule or content
    question: How do I change the schedule of an existing subscription?
  - id: deleteSubscription
    intent: Delete a subscription
    question: How do I stop a scheduled subscription?
  phrasing_ops: 5
  slug: tableau-subscriptions-api
- baseURL: https://[server]/api/[api-version]
  baseurl_source: declared
  description: Add, update, remove, and query users on a site. Users are individuals who can sign in to Tableau Server or Tableau Cloud.
  name: Tableau Users API
  phrasing_intents:
  - id: getUsers
    intent: List users on a site
    question: Who are the users on my Tableau site?
  - id: addUserToSite
    intent: Add an existing user to a site
    question: How do I add a user who already exists to a site?
  - id: queryUser
    intent: Get a user on a site
    question: What are the details of a user on my site?
  - id: updateUser
    intent: Update a user on a site
    question: How do I change a user's name or email on a site?
  - id: removeUserFromSite
    intent: Remove a user from a site
    question: How do I remove a user from a site?
  - id: queryWorkbooksForUser
    intent: List workbooks a user owns or can view
    question: Which workbooks does a particular user own or have read access to?
  - id: getGroupMembers
    intent: List members of a group
    question: Who are the members of a group on my site?
  - id: addUserToGroup
    intent: Add a user to a group
    question: How do I add a user to a group?
  phrasing_ops: 9
  slug: tableau-users-api
- baseURL: https://[server]/api/[api-version]
  baseurl_source: declared
  description: Query views and download view images or data. Views are the individual sheets, dashboards, or stories within a workbook.
  name: Tableau Views API
  phrasing_intents:
  - id: queryViewsForWorkbook
    intent: List views in a workbook
    question: Which worksheets are in a particular workbook?
  - id: queryViewsForSite
    intent: List views across a site
    question: What views exist across my whole site?
  - id: queryViewById
    intent: Get a view's details
    question: Who owns a specific view and which project is it in?
  - id: queryViewImage
    intent: Render a view as a PNG image
    question: Can I get a PNG screenshot of a view at a given resolution?
  - id: queryViewData
    intent: Extract the data behind a view
    question: How do I download the underlying data a Tableau view is built on?
  - id: queryViewPDF
    intent: Render a view as a PDF
    question: Can I print a view as a PDF?
  - id: queryViewPreviewImage
    intent: Get a view's thumbnail
    question: What does a view's thumbnail look like?
  - id: getRecommendationsForViews
    intent: Get views recommended for a user
    question: Which views does Tableau recommend for a user based on their history?
  phrasing_ops: 8
  slug: tableau-views-api
- baseURL: https://[server]/api/[api-version]
  baseurl_source: declared
  description: Publish, query, update, delete, and download workbooks. Workbooks contain one or more views (sheets, dashboards, or stories) and can connect to one or more data sources.
  name: Tableau Workbooks API
  phrasing_intents:
  - id: queryWorkbooksForSite
    intent: List workbooks on a site
    question: Which workbooks exist on my Tableau site?
  - id: queryWorkbook
    intent: Get a workbook's details
    question: What views and tags does a particular workbook have?
  - id: updateWorkbook
    intent: Change a workbook's owner or project
    question: How do I move a workbook to a different project?
  - id: deleteWorkbook
    intent: Delete a workbook and its views
    question: What happens to a workbook's views when I delete it?
  - id: queryWorkbookConnections
    intent: List a workbook's data connections
    question: Which data sources does a workbook connect to?
  - id: downloadWorkbook
    intent: Download a workbook as .twb or .twbx
    question: How do I download a workbook to edit it locally?
  - id: queryWorkbookPreviewImage
    intent: Get a workbook's thumbnail
    question: Can I get a thumbnail image of a workbook?
  - id: queryViewsForWorkbook
    intent: List the views in a workbook
    question: What views are in a workbook?
  phrasing_ops: 16
  slug: tableau-workbooks-api
artifact_total: 378
collections:
- collection_type: postman
  name: Tableau REST Authentication API
  slug: postman-tableau-authentication-api
- collection_type: postman
  name: Tableau REST Authentication Data Sources API
  slug: postman-tableau-data-sources-api
- collection_type: postman
  name: Tableau REST Authentication Favorites API
  slug: postman-tableau-favorites-api
- collection_type: postman
  name: Tableau REST Authentication Groups API
  slug: postman-tableau-groups-api
- collection_type: postman
  name: Tableau REST Authentication Jobs API
  slug: postman-tableau-jobs-api
- collection_type: postman
  name: Tableau REST Authentication Permissions API
  slug: postman-tableau-permissions-api
- collection_type: postman
  name: Tableau REST Authentication Projects API
  slug: postman-tableau-projects-api
- collection_type: postman
  name: Tableau REST Authentication Schedules API
  slug: postman-tableau-schedules-api
- collection_type: postman
  name: Tableau REST Authentication Sites API
  slug: postman-tableau-sites-api
- collection_type: postman
  name: Tableau REST Authentication Subscriptions API
  slug: postman-tableau-subscriptions-api
- collection_type: postman
  name: Tableau REST Authentication Users API
  slug: postman-tableau-users-api
- collection_type: postman
  name: Tableau REST Authentication Views API
  slug: postman-tableau-views-api
- collection_type: postman
  name: Tableau REST Authentication Workbooks API
  slug: postman-tableau-workbooks-api
- collection_type: open
  name: Tableau REST Authentication API
  slug: open-tableau-authentication-api
- collection_type: open
  name: Tableau REST Authentication Data Sources API
  slug: open-tableau-data-sources-api
- collection_type: open
  name: Tableau REST Authentication Favorites API
  slug: open-tableau-favorites-api
- collection_type: open
  name: Tableau REST Authentication Groups API
  slug: open-tableau-groups-api
- collection_type: open
  name: Tableau REST Authentication Jobs API
  slug: open-tableau-jobs-api
- collection_type: open
  name: Tableau REST Authentication Permissions API
  slug: open-tableau-permissions-api
- collection_type: open
  name: Tableau REST Authentication Projects API
  slug: open-tableau-projects-api
- collection_type: open
  name: Tableau REST API
  slug: open-tableau-rest-api
- collection_type: open
  name: Tableau REST Authentication Schedules API
  slug: open-tableau-schedules-api
- collection_type: open
  name: Tableau REST Authentication Sites API
  slug: open-tableau-sites-api
- collection_type: open
  name: Tableau REST Authentication Subscriptions API
  slug: open-tableau-subscriptions-api
- collection_type: open
  name: Tableau REST Authentication Users API
  slug: open-tableau-users-api
- collection_type: open
  name: Tableau REST Authentication Views API
  slug: open-tableau-views-api
- collection_type: open
  name: Tableau REST Authentication Workbooks API
  slug: open-tableau-workbooks-api
common:
- group: design
  href: https://artifacts.apis.io/tableau/rules/tableau-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/tableau-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/tableau/rules/tableau-rules.yml
  title: ''
  type: Spectral
  url: rules/tableau-rules.yml
- group: design
  href: https://artifacts.apis.io/tableau/rules/tableau-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/tableau-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/tableau/json-ld/tableau-rest-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tableau-rest-context.jsonld
- group: design
  href: https://artifacts.apis.io/tableau/vocabulary/tableau-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tableau-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tableau/data-model/tableau-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tableau-data-model.yml
- group: design
  href: https://artifacts.apis.io/tableau/conventions/tableau-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tableau-conventions.yml
- group: design
  href: https://artifacts.apis.io/tableau/lifecycle/tableau-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tableau-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tableau/errors/tableau-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/tableau-error-codes.yml
- group: design
  href: https://artifacts.apis.io/tableau/errors/tableau-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tableau-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tableau/conformance/tableau-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tableau-conformance.yml
- group: other
  href: https://artifacts.apis.io/tableau/overlays/tableau-authentication-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tableau-authentication-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/tableau/llms/tableau-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tableau-llms.txt
- group: agent
  href: https://artifacts.apis.io/tableau/well-known/tableau-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tableau-well-known.yml
- group: build
  href: https://artifacts.apis.io/tableau/integrations/tableau-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/tableau-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/tableau/packages/tableau-packages.yml
  title: ''
  type: Packages
  url: packages/tableau-packages.yml
- group: commercial
  href: https://artifacts.apis.io/tableau/plans/tableau-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tableau-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tableau/rate-limits/tableau-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tableau-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tableau/finops/tableau-finops.yml
  title: ''
  type: FinOps
  url: finops/tableau-finops.yml
- group: company
  title: ''
  type: Website
  url: https://tableau.com
- group: other
  title: Salesforce
  type: ParentCompany
  url: https://apis.io/providers/salesforce/
- group: other
  href: https://artifacts.apis.io/tableau/capabilities/tableau-capability-edges.yml
  title: Tableau Business Capability Map
  type: CapabilityMap
  url: capabilities/tableau-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/tableau/document-api-python/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/tableau/document-api-python/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/tableau/document-api-python/blob/master/contributing.md
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/tableau/overview
- group: agent
  href: https://artifacts.apis.io/tableau/agentic-access/tableau-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tableau-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tableau/security/tableau-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tableau-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tableau/authentication/tableau-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tableau-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tableau-software
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.tableau.com/developer
- group: company
  title: ''
  type: Blog
  url: https://www.tableau.com/blog/developers
- group: operate
  title: ''
  type: Support
  url: https://www.tableau.com/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tableau
- group: operate
  title: ''
  type: StatusPage
  url: https://trust.tableau.com/
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://help.tableau.com/current/tableau/en-us/whatsnew_all.htm
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tableau.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tableau.com/privacy
- group: start
  title: ''
  type: Signup
  url: https://www.tableau.com/products/trial
- group: start
  title: ''
  type: Login
  url: https://www.tableau.com/tableau-login-hub
- group: docs
  title: ''
  type: Documentation
  url: https://help.tableau.com/
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/tableau
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Tableau
- group: learn
  title: ''
  type: Training
  url: https://www.tableau.com/developer/learning
- group: design
  href: https://artifacts.apis.io/tableau/rules/tableau-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/tableau-spectral-rules.yml
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/tableau/tableau-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tableau/tableau-ai-utilities
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tableau/tableau-plugin
created: '2024'
description: Tableau is a visual analytics platform transforming the way we use data to solve problems—empowering people and organizations to make the most of their data.
examples:
- key_count: 6
  name: Tableau Adddatasourcepermissions Example
  slug: tableau-adddatasourcepermissions-example
- key_count: 6
  name: Tableau Addfavorites Example
  slug: tableau-addfavorites-example
- key_count: 6
  name: Tableau Addtagstodatasource Example
  slug: tableau-addtagstodatasource-example
- key_count: 6
  name: Tableau Addtagstoworkbook Example
  slug: tableau-addtagstoworkbook-example
- key_count: 6
  name: Tableau Addusertogroup Example
  slug: tableau-addusertogroup-example
- key_count: 6
  name: Tableau Addusertosite Example
  slug: tableau-addusertosite-example
- key_count: 6
  name: Tableau Addworkbookpermissions Example
  slug: tableau-addworkbookpermissions-example
- key_count: 6
  name: Tableau Creategroup Example
  slug: tableau-creategroup-example
- key_count: 6
  name: Tableau Createproject Example
  slug: tableau-createproject-example
- key_count: 6
  name: Tableau Createsite Example
  slug: tableau-createsite-example
- key_count: 6
  name: Tableau Createsubscription Example
  slug: tableau-createsubscription-example
- key_count: 6
  name: Tableau Downloaddatasource Example
  slug: tableau-downloaddatasource-example
- key_count: 6
  name: Tableau Downloadworkbook Example
  slug: tableau-downloadworkbook-example
- key_count: 6
  name: Tableau Getdatasourcerevisions Example
  slug: tableau-getdatasourcerevisions-example
- key_count: 6
  name: Tableau Getfavorites Example
  slug: tableau-getfavorites-example
- key_count: 6
  name: Tableau Getgroupmembers Example
  slug: tableau-getgroupmembers-example
- key_count: 6
  name: Tableau Getrecommendationsforviews Example
  slug: tableau-getrecommendationsforviews-example
- key_count: 6
  name: Tableau Getusers Example
  slug: tableau-getusers-example
- key_count: 6
  name: Tableau Getworkbookrevisions Example
  slug: tableau-getworkbookrevisions-example
- key_count: 6
  name: Tableau Publishworkbook Example
  slug: tableau-publishworkbook-example
- key_count: 6
  name: Tableau Querydatasource Example
  slug: tableau-querydatasource-example
- key_count: 6
  name: Tableau Querydatasourceconnections Example
  slug: tableau-querydatasourceconnections-example
- key_count: 6
  name: Tableau Querydatasourcepermissions Example
  slug: tableau-querydatasourcepermissions-example
- key_count: 6
  name: Tableau Querydatasources Example
  slug: tableau-querydatasources-example
- key_count: 6
  name: Tableau Querydatasourcetags Example
  slug: tableau-querydatasourcetags-example
- key_count: 6
  name: Tableau Querydefaultworkbookpermissions Example
  slug: tableau-querydefaultworkbookpermissions-example
- key_count: 6
  name: Tableau Querygroups Example
  slug: tableau-querygroups-example
- key_count: 6
  name: Tableau Queryjob Example
  slug: tableau-queryjob-example
- key_count: 6
  name: Tableau Queryjobs Example
  slug: tableau-queryjobs-example
- key_count: 6
  name: Tableau Queryprojects Example
  slug: tableau-queryprojects-example
- key_count: 6
  name: Tableau Queryschedules Example
  slug: tableau-queryschedules-example
- key_count: 6
  name: Tableau Querysite Example
  slug: tableau-querysite-example
- key_count: 6
  name: Tableau Querysites Example
  slug: tableau-querysites-example
- key_count: 6
  name: Tableau Querysubscription Example
  slug: tableau-querysubscription-example
- key_count: 6
  name: Tableau Querysubscriptions Example
  slug: tableau-querysubscriptions-example
- key_count: 6
  name: Tableau Queryuser Example
  slug: tableau-queryuser-example
- key_count: 6
  name: Tableau Queryviewbyid Example
  slug: tableau-queryviewbyid-example
- key_count: 6
  name: Tableau Queryviewdata Example
  slug: tableau-queryviewdata-example
- key_count: 6
  name: Tableau Queryviewimage Example
  slug: tableau-queryviewimage-example
- key_count: 6
  name: Tableau Queryviewpdf Example
  slug: tableau-queryviewpdf-example
- key_count: 6
  name: Tableau Queryviewpreviewimage Example
  slug: tableau-queryviewpreviewimage-example
- key_count: 6
  name: Tableau Queryviewsforsite Example
  slug: tableau-queryviewsforsite-example
- key_count: 6
  name: Tableau Queryviewsforworkbook Example
  slug: tableau-queryviewsforworkbook-example
- key_count: 6
  name: Tableau Queryworkbook Example
  slug: tableau-queryworkbook-example
- key_count: 6
  name: Tableau Queryworkbookconnections Example
  slug: tableau-queryworkbookconnections-example
- key_count: 6
  name: Tableau Queryworkbookpermissions Example
  slug: tableau-queryworkbookpermissions-example
- key_count: 6
  name: Tableau Queryworkbookpreviewimage Example
  slug: tableau-queryworkbookpreviewimage-example
- key_count: 6
  name: Tableau Queryworkbooksforsite Example
  slug: tableau-queryworkbooksforsite-example
- key_count: 6
  name: Tableau Queryworkbooksforuser Example
  slug: tableau-queryworkbooksforuser-example
- key_count: 6
  name: Tableau Queryworkbooktags Example
  slug: tableau-queryworkbooktags-example
- key_count: 1
  name: Tableau Rest Add Favorite Request Example
  slug: tableau-rest-add-favorite-request-example
- key_count: 0
  name: Tableau Rest Add Permissions Request Example
  slug: tableau-rest-add-permissions-request-example
- key_count: 1
  name: Tableau Rest Add User Request Example
  slug: tableau-rest-add-user-request-example
- key_count: 6
  name: Tableau Rest Connection Example
  slug: tableau-rest-connection-example
- key_count: 1
  name: Tableau Rest Connection List Response Example
  slug: tableau-rest-connection-list-response-example
- key_count: 1
  name: Tableau Rest Create Group Request Example
  slug: tableau-rest-create-group-request-example
- key_count: 1
  name: Tableau Rest Create Project Request Example
  slug: tableau-rest-create-project-request-example
- key_count: 1
  name: Tableau Rest Create Site Request Example
  slug: tableau-rest-create-site-request-example
- key_count: 1
  name: Tableau Rest Create Subscription Request Example
  slug: tableau-rest-create-subscription-request-example
- key_count: 15
  name: Tableau Rest Data Source Example
  slug: tableau-rest-data-source-example
- key_count: 1
  name: Tableau Rest Data Source List Response Example
  slug: tableau-rest-data-source-list-response-example
- key_count: 0
  name: Tableau Rest Data Source Response Example
  slug: tableau-rest-data-source-response-example
- key_count: 1
  name: Tableau Rest Error Response Example
  slug: tableau-rest-error-response-example
- key_count: 1
  name: Tableau Rest Favorites Response Example
  slug: tableau-rest-favorites-response-example
- key_count: 6
  name: Tableau Rest Group Example
  slug: tableau-rest-group-example
- key_count: 1
  name: Tableau Rest Group List Response Example
  slug: tableau-rest-group-list-response-example
- key_count: 0
  name: Tableau Rest Group Response Example
  slug: tableau-rest-group-response-example
- key_count: 13
  name: Tableau Rest Job Example
  slug: tableau-rest-job-example
- key_count: 1
  name: Tableau Rest Job List Response Example
  slug: tableau-rest-job-list-response-example
- key_count: 0
  name: Tableau Rest Job Response Example
  slug: tableau-rest-job-response-example
- key_count: 3
  name: Tableau Rest Pagination Example
  slug: tableau-rest-pagination-example
- key_count: 1
  name: Tableau Rest Permission Example
  slug: tableau-rest-permission-example
- key_count: 1
  name: Tableau Rest Permission List Response Example
  slug: tableau-rest-permission-list-response-example
- key_count: 9
  name: Tableau Rest Project Example
  slug: tableau-rest-project-example
- key_count: 1
  name: Tableau Rest Project List Response Example
  slug: tableau-rest-project-list-response-example
- key_count: 0
  name: Tableau Rest Project Response Example
  slug: tableau-rest-project-response-example
- key_count: 1
  name: Tableau Rest Publish Workbook Request Example
  slug: tableau-rest-publish-workbook-request-example
- key_count: 6
  name: Tableau Rest Revision Example
  slug: tableau-rest-revision-example
- key_count: 1
  name: Tableau Rest Revision List Response Example
  slug: tableau-rest-revision-list-response-example
- key_count: 11
  name: Tableau Rest Schedule Example
  slug: tableau-rest-schedule-example
- key_count: 1
  name: Tableau Rest Schedule List Response Example
  slug: tableau-rest-schedule-list-response-example
- key_count: 1
  name: Tableau Rest Sign In Request Example
  slug: tableau-rest-sign-in-request-example
- key_count: 1
  name: Tableau Rest Sign In Response Example
  slug: tableau-rest-sign-in-response-example
- key_count: 13
  name: Tableau Rest Site Example
  slug: tableau-rest-site-example
- key_count: 1
  name: Tableau Rest Site List Response Example
  slug: tableau-rest-site-list-response-example
- key_count: 0
  name: Tableau Rest Site Response Example
  slug: tableau-rest-site-response-example
- key_count: 11
  name: Tableau Rest Subscription Example
  slug: tableau-rest-subscription-example
- key_count: 1
  name: Tableau Rest Subscription List Response Example
  slug: tableau-rest-subscription-list-response-example
- key_count: 0
  name: Tableau Rest Subscription Response Example
  slug: tableau-rest-subscription-response-example
- key_count: 1
  name: Tableau Rest Tag Example
  slug: tableau-rest-tag-example
- key_count: 1
  name: Tableau Rest Tag List Request Example
  slug: tableau-rest-tag-list-request-example
- key_count: 1
  name: Tableau Rest Tag List Response Example
  slug: tableau-rest-tag-list-response-example
- key_count: 1
  name: Tableau Rest Update Data Source Request Example
  slug: tableau-rest-update-data-source-request-example
- key_count: 1
  name: Tableau Rest Update Group Request Example
  slug: tableau-rest-update-group-request-example
- key_count: 1
  name: Tableau Rest Update Project Request Example
  slug: tableau-rest-update-project-request-example
- key_count: 1
  name: Tableau Rest Update Site Request Example
  slug: tableau-rest-update-site-request-example
- key_count: 1
  name: Tableau Rest Update Subscription Request Example
  slug: tableau-rest-update-subscription-request-example
- key_count: 1
  name: Tableau Rest Update User Request Example
  slug: tableau-rest-update-user-request-example
- key_count: 1
  name: Tableau Rest Update Workbook Request Example
  slug: tableau-rest-update-workbook-request-example
- key_count: 10
  name: Tableau Rest User Example
  slug: tableau-rest-user-example
- key_count: 1
  name: Tableau Rest User List Response Example
  slug: tableau-rest-user-list-response-example
- key_count: 0
  name: Tableau Rest User Response Example
  slug: tableau-rest-user-response-example
- key_count: 12
  name: Tableau Rest View Example
  slug: tableau-rest-view-example
- key_count: 1
  name: Tableau Rest View List Response Example
  slug: tableau-rest-view-list-response-example
- key_count: 0
  name: Tableau Rest View Response Example
  slug: tableau-rest-view-response-example
- key_count: 16
  name: Tableau Rest Workbook Example
  slug: tableau-rest-workbook-example
- key_count: 1
  name: Tableau Rest Workbook List Response Example
  slug: tableau-rest-workbook-list-response-example
- key_count: 0
  name: Tableau Rest Workbook Response Example
  slug: tableau-rest-workbook-response-example
- key_count: 6
  name: Tableau Signin Example
  slug: tableau-signin-example
- key_count: 6
  name: Tableau Switchsite Example
  slug: tableau-switchsite-example
- key_count: 6
  name: Tableau Updatedatasource Example
  slug: tableau-updatedatasource-example
- key_count: 6
  name: Tableau Updategroup Example
  slug: tableau-updategroup-example
- key_count: 6
  name: Tableau Updateproject Example
  slug: tableau-updateproject-example
- key_count: 6
  name: Tableau Updatesite Example
  slug: tableau-updatesite-example
- key_count: 6
  name: Tableau Updatesubscription Example
  slug: tableau-updatesubscription-example
- key_count: 6
  name: Tableau Updateuser Example
  slug: tableau-updateuser-example
- key_count: 6
  name: Tableau Updateworkbook Example
  slug: tableau-updateworkbook-example
features:
- description: Publish, query, update, delete, and download data sources that define connections to data shared across workbooks.
  name: Data Source Management
- description: Publish, query, update, delete, and download workbooks containing views, dashboards, and stories.
  name: Workbook Management
- description: Create, configure, and manage Tableau Server and Cloud sites with full lifecycle control.
  name: Site Administration
- description: Add, update, and remove users and groups with role-based access control for content permissions.
  name: User and Group Management
- description: Query and set granular permissions on workbooks, data sources, projects, views, and flows.
  name: Permission Management
- description: Create and manage schedules for extract refreshes and subscriptions for automated content delivery.
  name: Schedule and Subscription Management
- description: Embed Tableau visualizations in web applications with interactive filtering and full API control.
  name: Embedded Analytics
- description: Query metadata about content, data sources, and data lineage using the GraphQL-based Metadata API.
  name: Metadata and Lineage
- description: Build custom connectors using ODBC or JDBC drivers to bring any data source into Tableau.
  name: Custom Connectors
- description: Enable event-driven automation with HTTP POST notifications when events occur on Tableau Server or Cloud.
  name: Webhooks
finops:
- has_sources: true
  method: generated
  name: Tableau Finops
  primary_unit: seat-month
  service_category: Analytics & Business Intelligence
  slug: tableau-finops
  template: false
graphqls:
- description: The Tableau Metadata API is a GraphQL-based API introduced in Tableau 2019.3 that enables querying of metadata about Tableau Server and Tableau Cloud content, data assets, and data lineage. It provide
  name: Tableau GraphQL API
  slug: tableau-graphql
image: https://www.tableau.com/sites/default/files/tableau_logo_800.png
integrations:
- description: Native integration with Salesforce CRM for unified analytics across sales, service, and marketing data.
  name: Salesforce
- description: Share Tableau visualizations and receive metric alerts directly in Slack channels.
  name: Slack
- description: Extend Tableau calculations with Python and R scripts through the Analytics Extensions API.
  name: Python and R
- description: Optimized connector for Snowflake data warehouse with live query and extract support.
  name: Snowflake
- description: Connect to Google BigQuery for large-scale data analytics and visualization.
  name: Google BigQuery
json_schemas:
- name: AddFavoriteRequest
  property_count: 1
  slug: tableau-addfavoriterequest
- name: AddPermissionsRequest
  property_count: 1
  slug: tableau-addpermissionsrequest
- name: AddUserRequest
  property_count: 1
  slug: tableau-adduserrequest
- name: Connection
  property_count: 6
  slug: tableau-connection
- name: ConnectionListResponse
  property_count: 1
  slug: tableau-connectionlistresponse
- name: CreateGroupRequest
  property_count: 1
  slug: tableau-creategrouprequest
- name: CreateProjectRequest
  property_count: 1
  slug: tableau-createprojectrequest
- name: CreateSiteRequest
  property_count: 1
  slug: tableau-createsiterequest
- name: CreateSubscriptionRequest
  property_count: 1
  slug: tableau-createsubscriptionrequest
- name: DataSource
  property_count: 15
  slug: tableau-datasource
- name: DataSourceListResponse
  property_count: 2
  slug: tableau-datasourcelistresponse
- name: DataSourceResponse
  property_count: 1
  slug: tableau-datasourceresponse
- name: ErrorResponse
  property_count: 1
  slug: tableau-errorresponse
- name: FavoritesResponse
  property_count: 1
  slug: tableau-favoritesresponse
- name: Group
  property_count: 6
  slug: tableau-group
- name: GroupListResponse
  property_count: 2
  slug: tableau-grouplistresponse
- name: GroupResponse
  property_count: 1
  slug: tableau-groupresponse
- name: Job
  property_count: 13
  slug: tableau-job
- name: JobListResponse
  property_count: 2
  slug: tableau-joblistresponse
- name: JobResponse
  property_count: 1
  slug: tableau-jobresponse
- name: Pagination
  property_count: 3
  slug: tableau-pagination
- name: Permission
  property_count: 1
  slug: tableau-permission
- name: PermissionListResponse
  property_count: 2
  slug: tableau-permissionlistresponse
- name: Project
  property_count: 9
  slug: tableau-project
- name: ProjectListResponse
  property_count: 2
  slug: tableau-projectlistresponse
- name: ProjectResponse
  property_count: 1
  slug: tableau-projectresponse
- name: PublishWorkbookRequest
  property_count: 1
  slug: tableau-publishworkbookrequest
- name: AddFavoriteRequest
  property_count: 1
  slug: tableau-rest-add-favorite-request
- name: AddPermissionsRequest
  property_count: 0
  slug: tableau-rest-add-permissions-request
- name: AddUserRequest
  property_count: 1
  slug: tableau-rest-add-user-request
- name: ConnectionListResponse
  property_count: 1
  slug: tableau-rest-connection-list-response
- name: Connection
  property_count: 6
  slug: tableau-rest-connection
- name: CreateGroupRequest
  property_count: 1
  slug: tableau-rest-create-group-request
- name: CreateProjectRequest
  property_count: 1
  slug: tableau-rest-create-project-request
- name: CreateSiteRequest
  property_count: 1
  slug: tableau-rest-create-site-request
- name: CreateSubscriptionRequest
  property_count: 1
  slug: tableau-rest-create-subscription-request
- name: DataSourceListResponse
  property_count: 1
  slug: tableau-rest-data-source-list-response
- name: DataSourceResponse
  property_count: 0
  slug: tableau-rest-data-source-response
- name: DataSource
  property_count: 15
  slug: tableau-rest-data-source
- name: ErrorResponse
  property_count: 1
  slug: tableau-rest-error-response
- name: FavoritesResponse
  property_count: 1
  slug: tableau-rest-favorites-response
- name: GroupListResponse
  property_count: 1
  slug: tableau-rest-group-list-response
- name: GroupResponse
  property_count: 0
  slug: tableau-rest-group-response
- name: Group
  property_count: 6
  slug: tableau-rest-group
- name: JobListResponse
  property_count: 1
  slug: tableau-rest-job-list-response
- name: JobResponse
  property_count: 0
  slug: tableau-rest-job-response
- name: Job
  property_count: 13
  slug: tableau-rest-job
- name: Pagination
  property_count: 3
  slug: tableau-rest-pagination
- name: PermissionListResponse
  property_count: 1
  slug: tableau-rest-permission-list-response
- name: Permission
  property_count: 1
  slug: tableau-rest-permission
- name: ProjectListResponse
  property_count: 1
  slug: tableau-rest-project-list-response
- name: ProjectResponse
  property_count: 0
  slug: tableau-rest-project-response
- name: Project
  property_count: 9
  slug: tableau-rest-project
- name: PublishWorkbookRequest
  property_count: 1
  slug: tableau-rest-publish-workbook-request
- name: RevisionListResponse
  property_count: 1
  slug: tableau-rest-revision-list-response
- name: Revision
  property_count: 6
  slug: tableau-rest-revision
- name: ScheduleListResponse
  property_count: 1
  slug: tableau-rest-schedule-list-response
- name: Schedule
  property_count: 11
  slug: tableau-rest-schedule
- name: SignInRequest
  property_count: 1
  slug: tableau-rest-sign-in-request
- name: SignInResponse
  property_count: 1
  slug: tableau-rest-sign-in-response
- name: SiteListResponse
  property_count: 1
  slug: tableau-rest-site-list-response
- name: SiteResponse
  property_count: 0
  slug: tableau-rest-site-response
- name: Site
  property_count: 13
  slug: tableau-rest-site
- name: SubscriptionListResponse
  property_count: 1
  slug: tableau-rest-subscription-list-response
- name: SubscriptionResponse
  property_count: 0
  slug: tableau-rest-subscription-response
- name: Subscription
  property_count: 11
  slug: tableau-rest-subscription
- name: TagListRequest
  property_count: 1
  slug: tableau-rest-tag-list-request
- name: TagListResponse
  property_count: 1
  slug: tableau-rest-tag-list-response
- name: Tag
  property_count: 1
  slug: tableau-rest-tag
- name: UpdateDataSourceRequest
  property_count: 1
  slug: tableau-rest-update-data-source-request
- name: UpdateGroupRequest
  property_count: 1
  slug: tableau-rest-update-group-request
- name: UpdateProjectRequest
  property_count: 1
  slug: tableau-rest-update-project-request
- name: UpdateSiteRequest
  property_count: 1
  slug: tableau-rest-update-site-request
- name: UpdateSubscriptionRequest
  property_count: 1
  slug: tableau-rest-update-subscription-request
- name: UpdateUserRequest
  property_count: 1
  slug: tableau-rest-update-user-request
- name: UpdateWorkbookRequest
  property_count: 1
  slug: tableau-rest-update-workbook-request
- name: UserListResponse
  property_count: 1
  slug: tableau-rest-user-list-response
- name: UserResponse
  property_count: 0
  slug: tableau-rest-user-response
- name: User
  property_count: 10
  slug: tableau-rest-user
- name: ViewListResponse
  property_count: 1
  slug: tableau-rest-view-list-response
- name: ViewResponse
  property_count: 0
  slug: tableau-rest-view-response
- name: View
  property_count: 12
  slug: tableau-rest-view
- name: WorkbookListResponse
  property_count: 1
  slug: tableau-rest-workbook-list-response
- name: WorkbookResponse
  property_count: 0
  slug: tableau-rest-workbook-response
- name: Workbook
  property_count: 16
  slug: tableau-rest-workbook
- name: Revision
  property_count: 6
  slug: tableau-revision
- name: RevisionListResponse
  property_count: 2
  slug: tableau-revisionlistresponse
- name: Schedule
  property_count: 11
  slug: tableau-schedule
- name: ScheduleListResponse
  property_count: 2
  slug: tableau-schedulelistresponse
- name: SignInRequest
  property_count: 1
  slug: tableau-signinrequest
- name: SignInResponse
  property_count: 1
  slug: tableau-signinresponse
- name: Site
  property_count: 13
  slug: tableau-site
- name: SiteListResponse
  property_count: 2
  slug: tableau-sitelistresponse
- name: SiteResponse
  property_count: 1
  slug: tableau-siteresponse
- name: Subscription
  property_count: 11
  slug: tableau-subscription
- name: SubscriptionListResponse
  property_count: 2
  slug: tableau-subscriptionlistresponse
- name: SubscriptionResponse
  property_count: 1
  slug: tableau-subscriptionresponse
- name: Tag
  property_count: 1
  slug: tableau-tag
- name: TagListRequest
  property_count: 1
  slug: tableau-taglistrequest
- name: TagListResponse
  property_count: 1
  slug: tableau-taglistresponse
- name: UpdateDataSourceRequest
  property_count: 1
  slug: tableau-updatedatasourcerequest
- name: UpdateGroupRequest
  property_count: 1
  slug: tableau-updategrouprequest
- name: UpdateProjectRequest
  property_count: 1
  slug: tableau-updateprojectrequest
- name: UpdateSiteRequest
  property_count: 1
  slug: tableau-updatesiterequest
- name: UpdateSubscriptionRequest
  property_count: 1
  slug: tableau-updatesubscriptionrequest
- name: UpdateUserRequest
  property_count: 1
  slug: tableau-updateuserrequest
- name: UpdateWorkbookRequest
  property_count: 1
  slug: tableau-updateworkbookrequest
- name: User
  property_count: 10
  slug: tableau-user
- name: UserListResponse
  property_count: 2
  slug: tableau-userlistresponse
- name: UserResponse
  property_count: 1
  slug: tableau-userresponse
- name: View
  property_count: 12
  slug: tableau-view
- name: ViewListResponse
  property_count: 2
  slug: tableau-viewlistresponse
- name: ViewResponse
  property_count: 1
  slug: tableau-viewresponse
- name: Tableau Workbook
  property_count: 18
  slug: tableau-workbook
- name: WorkbookListResponse
  property_count: 2
  slug: tableau-workbooklistresponse
- name: WorkbookResponse
  property_count: 1
  slug: tableau-workbookresponse
json_structures:
- name: Tableau Rest Add Favorite Request Structure
  property_count: 1
  slug: tableau-rest-add-favorite-request-structure
- name: Tableau Rest Add Permissions Request Structure
  property_count: 0
  slug: tableau-rest-add-permissions-request-structure
- name: Tableau Rest Add User Request Structure
  property_count: 1
  slug: tableau-rest-add-user-request-structure
- name: Tableau Rest Connection List Response Structure
  property_count: 1
  slug: tableau-rest-connection-list-response-structure
- name: Tableau Rest Connection Structure
  property_count: 6
  slug: tableau-rest-connection-structure
- name: Tableau Rest Create Group Request Structure
  property_count: 1
  slug: tableau-rest-create-group-request-structure
- name: Tableau Rest Create Project Request Structure
  property_count: 1
  slug: tableau-rest-create-project-request-structure
- name: Tableau Rest Create Site Request Structure
  property_count: 1
  slug: tableau-rest-create-site-request-structure
- name: Tableau Rest Create Subscription Request Structure
  property_count: 1
  slug: tableau-rest-create-subscription-request-structure
- name: Tableau Rest Data Source List Response Structure
  property_count: 1
  slug: tableau-rest-data-source-list-response-structure
- name: Tableau Rest Data Source Response Structure
  property_count: 0
  slug: tableau-rest-data-source-response-structure
- name: Tableau Rest Data Source Structure
  property_count: 15
  slug: tableau-rest-data-source-structure
- name: Tableau Rest Error Response Structure
  property_count: 1
  slug: tableau-rest-error-response-structure
- name: Tableau Rest Favorites Response Structure
  property_count: 1
  slug: tableau-rest-favorites-response-structure
- name: Tableau Rest Group List Response Structure
  property_count: 1
  slug: tableau-rest-group-list-response-structure
- name: Tableau Rest Group Response Structure
  property_count: 0
  slug: tableau-rest-group-response-structure
- name: Tableau Rest Group Structure
  property_count: 6
  slug: tableau-rest-group-structure
- name: Tableau Rest Job List Response Structure
  property_count: 1
  slug: tableau-rest-job-list-response-structure
- name: Tableau Rest Job Response Structure
  property_count: 0
  slug: tableau-rest-job-response-structure
- name: Tableau Rest Job Structure
  property_count: 13
  slug: tableau-rest-job-structure
- name: Tableau Rest Pagination Structure
  property_count: 3
  slug: tableau-rest-pagination-structure
- name: Tableau Rest Permission List Response Structure
  property_count: 1
  slug: tableau-rest-permission-list-response-structure
- name: Tableau Rest Permission Structure
  property_count: 1
  slug: tableau-rest-permission-structure
- name: Tableau Rest Project List Response Structure
  property_count: 1
  slug: tableau-rest-project-list-response-structure
- name: Tableau Rest Project Response Structure
  property_count: 0
  slug: tableau-rest-project-response-structure
- name: Tableau Rest Project Structure
  property_count: 9
  slug: tableau-rest-project-structure
- name: Tableau Rest Publish Workbook Request Structure
  property_count: 1
  slug: tableau-rest-publish-workbook-request-structure
- name: Tableau Rest Revision List Response Structure
  property_count: 1
  slug: tableau-rest-revision-list-response-structure
- name: Tableau Rest Revision Structure
  property_count: 6
  slug: tableau-rest-revision-structure
- name: Tableau Rest Schedule List Response Structure
  property_count: 1
  slug: tableau-rest-schedule-list-response-structure
- name: Tableau Rest Schedule Structure
  property_count: 11
  slug: tableau-rest-schedule-structure
- name: Tableau Rest Sign In Request Structure
  property_count: 1
  slug: tableau-rest-sign-in-request-structure
- name: Tableau Rest Sign In Response Structure
  property_count: 1
  slug: tableau-rest-sign-in-response-structure
- name: Tableau Rest Site List Response Structure
  property_count: 1
  slug: tableau-rest-site-list-response-structure
- name: Tableau Rest Site Response Structure
  property_count: 0
  slug: tableau-rest-site-response-structure
- name: Tableau Rest Site Structure
  property_count: 13
  slug: tableau-rest-site-structure
- name: Tableau Rest Subscription List Response Structure
  property_count: 1
  slug: tableau-rest-subscription-list-response-structure
- name: Tableau Rest Subscription Response Structure
  property_count: 0
  slug: tableau-rest-subscription-response-structure
- name: Tableau Rest Subscription Structure
  property_count: 11
  slug: tableau-rest-subscription-structure
- name: Tableau Rest Tag List Request Structure
  property_count: 1
  slug: tableau-rest-tag-list-request-structure
- name: Tableau Rest Tag List Response Structure
  property_count: 1
  slug: tableau-rest-tag-list-response-structure
- name: Tableau Rest Tag Structure
  property_count: 1
  slug: tableau-rest-tag-structure
- name: Tableau Rest Update Data Source Request Structure
  property_count: 1
  slug: tableau-rest-update-data-source-request-structure
- name: Tableau Rest Update Group Request Structure
  property_count: 1
  slug: tableau-rest-update-group-request-structure
- name: Tableau Rest Update Project Request Structure
  property_count: 1
  slug: tableau-rest-update-project-request-structure
- name: Tableau Rest Update Site Request Structure
  property_count: 1
  slug: tableau-rest-update-site-request-structure
- name: Tableau Rest Update Subscription Request Structure
  property_count: 1
  slug: tableau-rest-update-subscription-request-structure
- name: Tableau Rest Update User Request Structure
  property_count: 1
  slug: tableau-rest-update-user-request-structure
- name: Tableau Rest Update Workbook Request Structure
  property_count: 1
  slug: tableau-rest-update-workbook-request-structure
- name: Tableau Rest User List Response Structure
  property_count: 1
  slug: tableau-rest-user-list-response-structure
- name: Tableau Rest User Response Structure
  property_count: 0
  slug: tableau-rest-user-response-structure
- name: Tableau Rest User Structure
  property_count: 10
  slug: tableau-rest-user-structure
- name: Tableau Rest View List Response Structure
  property_count: 1
  slug: tableau-rest-view-list-response-structure
- name: Tableau Rest View Response Structure
  property_count: 0
  slug: tableau-rest-view-response-structure
- name: Tableau Rest View Structure
  property_count: 12
  slug: tableau-rest-view-structure
- name: Tableau Rest Workbook List Response Structure
  property_count: 1
  slug: tableau-rest-workbook-list-response-structure
- name: Tableau Rest Workbook Response Structure
  property_count: 0
  slug: tableau-rest-workbook-response-structure
- name: Tableau Rest Workbook Structure
  property_count: 16
  slug: tableau-rest-workbook-structure
- name: Tableau Structure
  property_count: 0
  slug: tableau-structure
jsonld:
- class_count: 0
  name: Tableau Context
  property_count: 14
  slug: tableau-context
- class_count: 0
  name: Tableau Rest Context
  property_count: 0
  slug: tableau-rest-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
- description: Remote MCP server at mcp.tableau.com over HTTP requiring OAuth.
  name: Tableau MCP Server
  slug: tableau
modified: '2026-09-16'
name: Tableau
nav: Providers
network: true
overview: 'Tableau publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Authentication API, Data Sources API, Favorites API, and 22 more. Tagged areas include Analytics, Business Intelligence, Dashboards, Data Visualization, and Tableau.


  The Tableau catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Tableau''s developer surface includes authentication, engineering blog, support, release notes, signup flow, documentation, Stack Overflow tag, and 41 more developer resources.'
plans:
- name: Tableau Plans Pricing
  plan_count: 4
  slug: tableau-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 6
  name: Tableau Rate Limits
  slug: tableau-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Tableau — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: tableau-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Tableau API Rules
  rule_count: 71
  severity_counts:
    error: 61
    hint: 0
    info: 2
    warn: 8
  slug: tableau-rules
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Tableau API Rules
  rule_count: 15
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 6
  slug: tableau-spectral-rules
score:
  band: strong
  composite: 56.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.95
  coverage:
    artifact_dirs: 39
    catalog_earned: 63.4
    catalog_earned_first_party: 0.0
    catalog_gap: 51.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 31.8
    contract_quality: 79.1
    developer_ergonomics: 70.2
    discoverability: 66.7
    operational_transparency: 26.2
  previous_composite: 56.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tableau/tableau-2026-06-20T194845.png
security:
- kind: authentication
  name: Tableau Authentication
  slug: tableau-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Tableau Domain Security
  slug: tableau-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tableau
tags:
- Analytics
- Business Intelligence
- Dashboards
- Data Visualization
- Tableau
use_cases:
- description: Automate the creation and distribution of business reports and dashboards across organizations.
  name: Enterprise Reporting
- description: Embed interactive visualizations and analytics directly into customer-facing applications.
  name: Embedded Analytics
- description: Track data lineage, manage permissions, and enforce data policies across the analytics platform.
  name: Data Governance
- description: Enable business users to explore data and create visualizations without IT involvement.
  name: Self-Service Analytics
- description: Programmatically migrate workbooks, data sources, and configurations between Tableau environments.
  name: Content Migration
website: https://tableau.com
---
