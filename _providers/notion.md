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
    agent_skills: verified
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
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 65.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Notion Agentic Access
  operation_count: 19
  slug: notion-agentic-access
  summary_line: 19 operations · 8 acting
api_count: 2
apis:
- baseURL: https://api.notion.com
  baseurl_source: spec
  description: Blocks are the fundamental units of content in Notion. Every page is composed of blocks, which can be paragraphs, headings, images, tables, lists, and many other types. Blocks can have children, formi
  name: Notion Blocks API
  phrasing_intents:
  - id: retrieveBlock
    intent: Get a block of content
    question: How do I read the text of a single block in a page?
  - id: updateBlock
    intent: Update a block's content
    question: How do I edit the text inside a paragraph block?
  - id: deleteBlock
    intent: Archive a block
    question: How do I trash a block in Notion programmatically?
  - id: retrieveBlockChildren
    intent: List the children of a block
    question: How do I read the content of a page by its ID?
  - id: appendBlockChildren
    intent: Add blocks to a page or container
    question: How do I add new text or headings to a page?
  phrasing_ops: 5
  slug: notion-blocks-api
- baseURL: https://api.notion.com
  baseurl_source: spec
  description: Comments allow integrations to read and create comments on pages and blocks within Notion. Comments support rich text content and are associated with discussion threads.
  name: Notion Comments API
  phrasing_intents:
  - id: listComments
    intent: List unresolved comments on a block
    question: What unresolved comments are left on a page?
  - id: createComment
    intent: Comment on a page or discussion thread
    question: How do I reply to a discussion thread on a page?
  phrasing_ops: 2
  slug: notion-comments-api
- baseURL: https://api.notion.com
  baseurl_source: spec
  description: Databases are collections of Notion pages organized with a shared schema of properties. Each database defines columns (properties) that all its pages share. Databases support filtering, sorting, and q
  name: Notion Databases API
  phrasing_intents:
  - id: createDatabase
    intent: Create a database
    question: How do I create a new database in a workspace?
  - id: retrieveDatabase
    intent: Get a database's schema and metadata
    question: What properties and metadata does a database have?
  - id: updateDatabase
    intent: Update a database's title, properties or icon
    question: How do I rename a database or change its icon?
  - id: queryDatabase
    intent: Query a database
    question: How do I filter and sort the pages in a database?
  phrasing_ops: 4
  slug: notion-databases-api
- baseURL: https://api.notion.com
  baseurl_source: spec
  description: Pages represent documents in Notion workspaces. They can exist as standalone pages or as entries within a database. Pages contain properties (metadata) and content composed of blocks. Use these endpoi
  name: Notion Pages API
  phrasing_intents:
  - id: createPage
    intent: Create a page under a parent
    question: How do I create a new page inside a database or folder?
  - id: retrievePage
    intent: Get a page's properties
    question: How do I read the properties of a page without its content?
  - id: updatePage
    intent: Update a page's properties or archive it
    question: How do I change the properties of an existing page?
  - id: retrievePageProperty
    intent: Get one property item from a page
    question: How do I read a single item from a paginated page property?
  phrasing_ops: 4
  slug: notion-pages-api
- baseURL: https://api.notion.com
  baseurl_source: spec
  description: Search allows querying across all pages and databases that the integration has access to. Results can be filtered by object type and sorted by relevance or last edited time.
  name: Notion Search API
  phrasing_intents:
  - id: search
    intent: Search pages and databases by title
    question: How do I find a page by its title?
  phrasing_ops: 1
  slug: notion-search-api
- baseURL: https://api.notion.com
  baseurl_source: spec
  description: 'Users represent people or bots in a Notion workspace. Person users are human members of the workspace, while bot users represent API integrations. Use these endpoints to list users, retrieve specific '
  name: Notion Users API
  phrasing_intents:
  - id: listUsers
    intent: List workspace users
    question: Who are the people and bots in my Notion workspace?
  - id: retrieveUser
    intent: Get a user's details
    question: How do I look up one person or bot's name and avatar?
  - id: retrieveBotUser
    intent: Get the bot user behind my API token
    question: Which bot user owns the API token I'm using?
  phrasing_ops: 3
  slug: notion-users-api
- baseURL: https://api.notion.com
  baseurl_source: declared
  description: Skill and plugin directory endpoints
  name: Notion Agent Skills API
  slug: notion-agent-skills-api
- baseURL: https://api.notion.com
  baseurl_source: declared
  description: Agent endpoints
  name: Notion Agents API
  slug: notion-agents-api
- baseURL: https://api.notion.com
  baseurl_source: declared
  description: Async task endpoints
  name: Notion Async tasks API
  slug: notion-async-tasks-api
- baseURL: https://api.notion.com
  baseurl_source: declared
  description: The Comment webhooks API from Notion, for comment webhooks.
  name: Notion Comment webhooks API
  slug: notion-comment-webhooks-api
- baseURL: https://api.notion.com
  baseurl_source: declared
  description: Custom block definition endpoints
  name: Notion Custom block definitions API
  slug: notion-custom-block-definitions-api
- baseURL: https://api.notion.com
  baseurl_source: declared
  description: Custom emoji endpoints
  name: Notion Custom emojis API
  slug: notion-custom-emojis-api
- baseURL: https://api.notion.com
  baseurl_source: declared
  description: The Data source webhooks API from Notion, for data source webhooks.
  name: Notion Data source webhooks API
  slug: notion-data-source-webhooks-api
- baseURL: https://api.notion.com
  baseurl_source: declared
  description: Data source endpoints
  name: Notion Data sources API
  slug: notion-data-sources-api
- baseURL: https://api.notion.com
  baseurl_source: declared
  description: The Database webhooks API from Notion, for database webhooks.
  name: Notion Database webhooks API
  slug: notion-database-webhooks-api
- baseURL: https://api.notion.com
  baseurl_source: declared
  description: The File upload webhooks API from Notion, for file upload webhooks.
  name: Notion File upload webhooks API
  slug: notion-file-upload-webhooks-api
- baseURL: https://api.notion.com
  baseurl_source: declared
  description: File upload endpoints
  name: Notion File uploads API
  slug: notion-file-uploads-api
- baseURL: https://api.notion.com
  baseurl_source: declared
  description: Meeting notes endpoints
  name: Notion Meeting notes API
  slug: notion-meeting-notes-api
- baseURL: https://api.notion.com
  baseurl_source: declared
  description: OAuth endpoints (basic authentication)
  name: Notion OAuth API
  slug: notion-oauth-api
- baseURL: https://api.notion.com
  baseurl_source: declared
  description: The Page webhooks API from Notion, for page webhooks.
  name: Notion Page webhooks API
  slug: notion-page-webhooks-api
- baseURL: https://api.notion.com
  baseurl_source: declared
  description: Session endpoints
  name: Notion Sessions API
  slug: notion-sessions-api
- baseURL: https://api.notion.com
  baseurl_source: declared
  description: The View webhooks API from Notion, for view webhooks.
  name: Notion View webhooks API
  slug: notion-view-webhooks-api
- baseURL: https://api.notion.com
  baseurl_source: declared
  description: View endpoints
  name: Notion Views API
  slug: notion-views-api
arazzos:
- description: List a page's blocks, update the first block's text, then optionally archive it based on a flag.
  name: Notion Edit and Optionally Delete a Page Block
  slug: notion-block-edit-cleanup-workflow
- description: List a page's unresolved comments, then reply into the existing discussion or start a new one.
  name: Notion Reply to an Existing Comment Thread
  slug: notion-comment-thread-reply-workflow
- description: Stand up a new Notion database under a page, add a first entry, then fill that entry with content blocks.
  name: Notion Create a Database, Seed a Page, and Add Content
  slug: notion-create-database-page-content-workflow
- description: Create a standalone page with content blocks, then retrieve that page's block children.
  name: Notion Create a Page and Read Back Its Content
  slug: notion-create-page-read-children-workflow
- description: Discover a database by title, read its schema, then add a new page row whose properties conform to it.
  name: Notion Sync a Row into a Database Data Source
  slug: notion-data-source-sync-workflow
- description: Read a database schema, query its first record, then pull that record's page content blocks.
  name: Notion Export a Database Record with Its Content
  slug: notion-database-record-export-workflow
- description: Retrieve a database, add a property to its schema, then query it back to confirm the change.
  name: Notion Evolve a Database Schema and Re-Query
  slug: notion-database-schema-evolution-workflow
- description: Retrieve a page, then fetch one named property item from it in full (including paginated values).
  name: Notion Audit a Single Page Property
  slug: notion-page-property-audit-workflow
- description: Query a database with a filter, retrieve the first matching page, then update its properties.
  name: Notion Query a Database and Update a Matched Page
  slug: notion-query-update-page-properties-workflow
- description: Search the workspace by title for a page, then leave a comment on the first matching page.
  name: Notion Search for a Page and Comment on It
  slug: notion-search-page-comment-workflow
- description: Identify the integration bot, list workspace users, then retrieve the first user in detail.
  name: Notion Resolve a Workspace User Directory
  slug: notion-user-directory-resolve-workflow
artifact_total: 121
asyncapis:
- description: AsyncAPI 2.6 description of the Notion webhooks surface. Notion delivers workspace events (page, database, data source, and comment changes) to a subscriber-hosted HTTPS endpoint via signed POST reque
  name: Notion Webhooks
  slug: notion-webhooks-asyncapi
- description: ''
  name: Notion Webhooks
  slug: notion-webhooks
collections:
- collection_type: postman
  name: Notion API
  slug: postman-notion
- collection_type: open
  name: Notion Blocks API
  slug: open-notion-blocks-api
- collection_type: open
  name: Notion Blocks Comments API
  slug: open-notion-comments-api
- collection_type: open
  name: Notion Blocks Databases API
  slug: open-notion-databases-api
- collection_type: open
  name: Notion Blocks Pages API
  slug: open-notion-pages-api
- collection_type: open
  name: Notion Blocks Search API
  slug: open-notion-search-api
- collection_type: open
  name: Notion Blocks Users API
  slug: open-notion-users-api
- collection_type: open
  name: Notion API
  slug: open-notion
common:
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/makenotion/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/makenotion/claude-code-notion-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/makenotion/cursor-notion-plugin
- group: operate
  href: https://artifacts.apis.io/notion/rate-limits/notion-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/notion-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/notion/rules/notion-rules.yml
  title: ''
  type: Spectral
  url: rules/notion-rules.yml
- group: design
  href: https://artifacts.apis.io/notion/rules/notion-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/notion-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/notion/rules/notion-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/notion-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/notion/vocabulary/notion-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/notion-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/notion/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/notion/asyncapi/notion-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/notion-webhooks.yml
- group: design
  href: https://artifacts.apis.io/notion/asyncapi/notion-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/notion-webhooks-asyncapi.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.notion.com/
- group: operate
  href: https://artifacts.apis.io/notion/lifecycle/notion-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/notion-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/notion/errors/notion-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/notion-problem-types.yml
- group: other
  href: https://artifacts.apis.io/notion/a2a/notion-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/notion-a2a.yml
- group: other
  href: https://artifacts.apis.io/notion/hosts/notion-hosts.yml
  title: ''
  type: Hosts
  url: hosts/notion-hosts.yml
- group: build
  href: https://artifacts.apis.io/notion/integrations/notion-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/notion-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/notion/vendors/notion-vendors.yml
  title: ''
  type: Vendors
  url: vendors/notion-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.notion.com/login
- group: docs
  title: ''
  type: APIReference
  url: https://developers.notion.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/notion/plans/notion-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/notion-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/notion/finops/notion-finops.yml
  title: ''
  type: FinOps
  url: finops/notion-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.notion.com/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/makenotion/notion-sdk-js/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/makenotion/notion-sdk-js/releases
- group: commercial
  title: MIT
  type: License
  url: https://github.com/makenotion/notion-sdk-js/blob/main/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/notion/overview
- group: build
  href: https://artifacts.apis.io/notion/packages/notion-packages.yml
  title: ''
  type: Packages
  url: packages/notion-packages.yml
- group: agent
  href: https://artifacts.apis.io/notion/mcp/notion-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/notion-mcp.yml
- group: agent
  href: https://artifacts.apis.io/notion/llms/notion-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/notion-llms.txt
- group: agent
  href: https://artifacts.apis.io/notion/well-known/notion-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/notion-well-known.yml
- group: auth
  href: https://artifacts.apis.io/notion/well-known/notion-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/notion-security.txt
- group: other
  href: https://artifacts.apis.io/notion/overlays/notion-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/notion-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/notion/conformance/notion-conformance.yml
  title: ''
  type: Conformance
  url: conformance/notion-conformance.yml
- group: design
  href: https://artifacts.apis.io/notion/errors/notion-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/notion-error-codes.yml
- group: design
  href: https://artifacts.apis.io/notion/lifecycle/notion-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/notion-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/notion/conventions/notion-conventions.yml
  title: ''
  type: Conventions
  url: conventions/notion-conventions.yml
- group: operate
  href: https://artifacts.apis.io/notion/changelog/notion-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/notion-changelog.yml
- group: build
  href: https://artifacts.apis.io/notion/cli/notion-cli.yml
  title: ''
  type: CLI
  url: cli/notion-cli.yml
- group: design
  href: https://artifacts.apis.io/notion/data-model/notion-data-model.yml
  title: ''
  type: DataModel
  url: data-model/notion-data-model.yml
- group: agent
  href: https://artifacts.apis.io/notion/agentic-access/notion-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/notion-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/notion/security/notion-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/notion-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/notion/security/notion-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/notion-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/notion/security/notion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/notion-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/notion/authentication/notion-authentication.yml
  title: ''
  type: Authentication
  url: authentication/notion-authentication.yml
- group: design
  href: https://artifacts.apis.io/notion/arazzo/notion-block-edit-cleanup-workflow.yml
  title: Notion Edit and Optionally Delete a Page Block
  type: Arazzo
  url: arazzo/notion-block-edit-cleanup-workflow.yml
- group: design
  href: https://artifacts.apis.io/notion/arazzo/notion-comment-thread-reply-workflow.yml
  title: Notion Reply to an Existing Comment Thread
  type: Arazzo
  url: arazzo/notion-comment-thread-reply-workflow.yml
- group: design
  href: https://artifacts.apis.io/notion/arazzo/notion-create-database-page-content-workflow.yml
  title: Notion Create a Database, Seed a Page, and Add Content
  type: Arazzo
  url: arazzo/notion-create-database-page-content-workflow.yml
- group: design
  href: https://artifacts.apis.io/notion/arazzo/notion-create-page-read-children-workflow.yml
  title: Notion Create a Page and Read Back Its Content
  type: Arazzo
  url: arazzo/notion-create-page-read-children-workflow.yml
- group: design
  href: https://artifacts.apis.io/notion/arazzo/notion-data-source-sync-workflow.yml
  title: Notion Sync a Row into a Database Data Source
  type: Arazzo
  url: arazzo/notion-data-source-sync-workflow.yml
- group: design
  href: https://artifacts.apis.io/notion/arazzo/notion-database-record-export-workflow.yml
  title: Notion Export a Database Record with Its Content
  type: Arazzo
  url: arazzo/notion-database-record-export-workflow.yml
- group: design
  href: https://artifacts.apis.io/notion/arazzo/notion-database-schema-evolution-workflow.yml
  title: Notion Evolve a Database Schema and Re-Query
  type: Arazzo
  url: arazzo/notion-database-schema-evolution-workflow.yml
- group: design
  href: https://artifacts.apis.io/notion/arazzo/notion-page-property-audit-workflow.yml
  title: Notion Audit a Single Page Property
  type: Arazzo
  url: arazzo/notion-page-property-audit-workflow.yml
- group: design
  href: https://artifacts.apis.io/notion/arazzo/notion-query-update-page-properties-workflow.yml
  title: Notion Query a Database and Update a Matched Page
  type: Arazzo
  url: arazzo/notion-query-update-page-properties-workflow.yml
- group: design
  href: https://artifacts.apis.io/notion/arazzo/notion-search-page-comment-workflow.yml
  title: Notion Search for a Page and Comment on It
  type: Arazzo
  url: arazzo/notion-search-page-comment-workflow.yml
- group: design
  href: https://artifacts.apis.io/notion/arazzo/notion-user-directory-resolve-workflow.yml
  title: Notion Resolve a Workspace User Directory
  type: Arazzo
  url: arazzo/notion-user-directory-resolve-workflow.yml
- group: docs
  title: Notion API Overview
  type: Guide
  url: https://developers.notion.com/docs/getting-started
- group: docs
  title: Introduction
  type: Documentation
  url: https://developers.notion.com/reference/intro
- group: company
  title: Tools & Craft  Notion Blog
  type: Blog
  url: https://www.notion.com/blog
- group: build
  title: Examples
  type: Examples
  url: https://developers.notion.com/page/examples
- group: operate
  title: Changelog
  type: ChangeLog
  url: https://developers.notion.com/page/changelog
- group: design
  title: Versioning
  type: Versioning
  url: https://developers.notion.com/reference/versioning
- group: design
  title: Status codes
  type: ErrorCodes
  url: https://developers.notion.com/reference/status-codes
- group: operate
  title: Request limits
  type: RateLimits
  url: https://developers.notion.com/reference/request-limits
- group: design
  title: Webhooks
  type: Webhooks
  url: https://developers.notion.com/reference/webhooks
- group: other
  title: PostmanWorkspace
  type: ''
  url: https://www.postman.com/notionhq/notion-s-api-workspace/overview
- group: auth
  title: Authentication
  type: Authentication
  url: https://developers.notion.com/reference/authentication
- group: auth
  title: Authorization
  type: Authorization
  url: https://developers.notion.com/docs/authorization
- group: operate
  title: Frequently Asked Questions
  type: FAQ
  url: https://developers.notion.com/page/frequently-asked-questions
- group: docs
  title: Notion MCP
  type: Guide
  url: https://developers.notion.com/docs/mcp
- group: start
  title: Build Your First Integration
  type: GettingStarted
  url: https://developers.notion.com/docs/create-a-notion-integration
- group: docs
  title: Publishing to Integration Gallery
  type: Guide
  url: https://developers.notion.com/docs/publishing-integrations-to-notions-integration-gallery
- group: docs
  title: Integration Capabilities
  type: Documentation
  url: https://developers.notion.com/reference/capabilities
- group: operate
  title: Changes by Version
  type: ChangeLog
  url: https://developers.notion.com/reference/changes-by-version
- group: docs
  title: OpenAPI Specification
  type: OpenAPI
  url: https://developers.notion.com/openapi.json
- group: commercial
  title: Developer Terms
  type: TermsOfService
  url: https://www.notion.so/Developer-Terms-ba4131408d0844e08330da2cbb225c20
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://www.notion.so/terms
- group: auth
  title: Security
  type: Security
  url: https://www.notion.com/security
- group: auth
  title: Security and Privacy Practices
  type: Security
  url: https://www.notion.com/help/security-and-privacy
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://privacycenter.notion.so/policies
- group: commercial
  title: Pricing
  type: Pricing
  url: https://www.notion.com/pricing
- group: operate
  title: Status
  type: StatusPage
  url: https://status.notion.so/
- group: build
  title: Integrations Gallery
  type: IntegrationGallery
  url: https://www.notion.com/integrations
- group: start
  title: My Integrations
  type: Portal
  url: https://www.notion.so/my-integrations
- group: build
  title: Notion JavaScript SDK
  type: SDKs
  url: https://github.com/makenotion/notion-sdk-js
- group: build
  title: Notion JavaScript SDK (npm)
  type: SDKs
  url: https://www.npmjs.com/package/@notionhq/client
- group: build
  title: Notion MCP Server
  type: GitHubRepo
  url: https://github.com/makenotion/notion-mcp-server
- group: build
  title: GitHub Organization
  type: GitHubOrg
  url: https://github.com/makenotion
- group: company
  title: Technology Partner Program
  type: Partners
  url: https://www.notion.com/lp/technology-partner-program
- group: operate
  title: Help Center
  type: Support
  url: https://www.notion.com/help
- group: operate
  title: Community
  type: Community
  url: https://www.notion.com/community
- group: other
  title: '@NotionAPI'
  type: X
  url: https://x.com/NotionAPI
- group: other
  title: '@NotionHQ'
  type: X
  url: https://x.com/NotionHQ
- group: operate
  title: Stack Overflow
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/notion-api
- group: docs
  title: Working with Databases
  type: Guide
  url: https://developers.notion.com/docs/working-with-databases
- group: docs
  title: Working with Page Content
  type: Guide
  url: https://developers.notion.com/docs/working-with-page-content
- group: docs
  title: Working with Comments
  type: Guide
  url: https://developers.notion.com/docs/working-with-comments
- group: docs
  title: Working with Files and Media
  type: Guide
  url: https://developers.notion.com/docs/working-with-files-and-media
- group: docs
  title: Search Optimizations and Limitations
  type: Documentation
  url: https://developers.notion.com/reference/search-optimizations-and-limitations
- group: docs
  title: Link Previews
  type: Guide
  url: https://developers.notion.com/guides/link-previews/link-previews
- group: docs
  title: SCIM Provisioning
  type: Documentation
  url: https://www.notion.com/help/provision-users-and-groups-with-scim
- group: docs
  title: Upgrade Guide for Version 2025-09-03
  type: Guide
  url: https://developers.notion.com/docs/upgrade-guide-2025-09-03
- group: docs
  title: Database Object Reference
  type: Documentation
  url: https://developers.notion.com/reference/database
- group: docs
  title: Data Source Object Reference
  type: Documentation
  url: https://developers.notion.com/reference/data-source
- group: docs
  title: Page Object Reference
  type: Documentation
  url: https://developers.notion.com/reference/page
- group: docs
  title: Block Object Reference
  type: Documentation
  url: https://developers.notion.com/reference/block
- group: docs
  title: User Object Reference
  type: Documentation
  url: https://developers.notion.com/reference/user
- group: docs
  title: Comment Object Reference
  type: Documentation
  url: https://developers.notion.com/reference/comment-object
- group: docs
  title: Rich Text Object Reference
  type: Documentation
  url: https://developers.notion.com/reference/rich-text
- group: docs
  title: File Object Reference
  type: Documentation
  url: https://developers.notion.com/reference/file-object
- group: docs
  title: File Upload Object Reference
  type: Documentation
  url: https://developers.notion.com/reference/file-upload
- group: docs
  title: Emoji Object Reference
  type: Documentation
  url: https://developers.notion.com/reference/emoji-object
- group: docs
  title: Parent Object Reference
  type: Documentation
  url: https://developers.notion.com/reference/parent-object
- group: docs
  title: Page Properties Reference
  type: Documentation
  url: https://developers.notion.com/reference/page-property-values
- group: docs
  title: Page Property Items Reference
  type: Documentation
  url: https://developers.notion.com/reference/property-item-object
- group: docs
  title: Data Source Properties Reference
  type: Documentation
  url: https://developers.notion.com/reference/property-object
- group: docs
  title: Update Database Properties Reference
  type: Documentation
  url: https://developers.notion.com/reference/update-property-schema-object
- group: docs
  title: Update Data Source Properties Reference
  type: Documentation
  url: https://developers.notion.com/reference/update-data-source-properties
- group: docs
  title: Filter Database Entries Reference
  type: Documentation
  url: https://developers.notion.com/reference/post-database-query-filter
- group: docs
  title: Sort Database Entries Reference
  type: Documentation
  url: https://developers.notion.com/reference/post-database-query-sort
- group: docs
  title: Filter Data Source Entries Reference
  type: Documentation
  url: https://developers.notion.com/reference/filter-data-source-entries
- group: docs
  title: Sort Data Source Entries Reference
  type: Documentation
  url: https://developers.notion.com/reference/sort-data-source-entries
- group: docs
  title: Comment Attachment Reference
  type: Documentation
  url: https://developers.notion.com/reference/comment-attachment
- group: docs
  title: Comment Display Name Reference
  type: Documentation
  url: https://developers.notion.com/reference/comment-display-name
- group: docs
  title: Unfurl Attribute (Link Previews) Reference
  type: Documentation
  url: https://developers.notion.com/reference/unfurl-attribute-object
- group: docs
  title: Create a Token
  type: Documentation
  url: https://developers.notion.com/reference/create-a-token
- group: docs
  title: Introspect a Token
  type: Documentation
  url: https://developers.notion.com/reference/introspect-token
- group: docs
  title: Refresh a Token
  type: Documentation
  url: https://developers.notion.com/reference/refresh-a-token
- group: docs
  title: Revoke a Token
  type: Documentation
  url: https://developers.notion.com/reference/revoke-token
- group: design
  title: Webhooks Event Types and Delivery
  type: Webhooks
  url: https://developers.notion.com/reference/webhooks-events-delivery
- group: docs
  title: LLMs Documentation Index
  type: Documentation
  url: https://developers.notion.com/llms.txt
- group: operate
  title: Product Releases
  type: ChangeLog
  url: https://www.notion.com/releases
- group: company
  title: LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/notionhq
- group: other
  title: Reddit
  type: Reddit
  url: https://www.reddit.com/r/Notion/
- group: build
  title: Notion Python SDK (Community)
  type: SDKs
  url: https://github.com/ramnes/notion-sdk-py
- group: other
  href: https://artifacts.apis.io/notion/privacy/notion-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/notion-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/notion/compliance/notion-compliance.yml
  title: ''
  type: Attestations
  url: compliance/notion-compliance.yml
created: '2025-01-08'
description: Notion is an all-in-one workspace that combines notes, tasks, wikis, and databases. The Notion API allows developers to integrate Notion with other tools and build custom applications on top of Notion's platform.
features:
- Free plan with trial AI, basic forms/sites, 7-day page history
- Plus at $10/member/mo with unlimited file uploads and 30-day history
- Business at $20/member/mo with Notion Agent, SAML SSO, AI Meeting Notes
- Enterprise with SCIM, audit log, zero-retention with LLM providers
- REST API for pages, databases, blocks, users, comments, search
- 'Rate limit: ~3 req/sec average per integration'
- Webhooks for page and database changes
- Notion AI integrated across editor and search
- Notion Calendar and Notion Mail
- Database queries with filters, sorts, and rollups
- Custom forms and public sites
- Up to 1,000 blocks per request
- OAuth 2.0 for public integrations; internal integration tokens
- Synced blocks for multi-page content reuse
- Comments and mentions across pages
- Page version history (7/30/90 days/unlimited by tier)
finops:
- has_sources: true
  method: derived
  name: Notion Finops
  primary_unit: member / month
  service_category: ''
  slug: notion-finops
  template: false
image: https://www.notion.so/images/meta/default.png
json_schemas:
- name: Notion Block
  property_count: 43
  slug: notion-block
- name: Comment
  property_count: 8
  slug: notion-comment
- name: createViewRequest
  property_count: 12
  slug: notion-create-view-request
- name: customBlockDefinitionObjectResponse
  property_count: 9
  slug: notion-custom-block-definition-object-response
- name: customEmojiResponse
  property_count: 3
  slug: notion-custom-emoji-response
- name: dataSourceObjectResponse
  property_count: 19
  slug: notion-data-source-object-response
- name: dataSourceViewObjectResponse
  property_count: 16
  slug: notion-data-source-view-object-response
- name: Notion Database
  property_count: 18
  slug: notion-database
- name: Emoji
  property_count: 2
  slug: notion-emoji
- name: emptyObject
  property_count: 0
  slug: notion-empty-object
- name: Error
  property_count: 5
  slug: notion-error
- name: ExternalFile
  property_count: 2
  slug: notion-externalfile
- name: File
  property_count: 5
  slug: notion-file
- name: fileUploadObjectResponse
  property_count: 15
  slug: notion-file-upload-object-response
- name: idRequest
  property_count: 0
  slug: notion-id-request
- name: idResponse
  property_count: 0
  slug: notion-id-response
- name: meetingNotesPropertyFilter
  property_count: 2
  slug: notion-meeting-notes-property-filter
- name: pageIconResponse
  property_count: 0
  slug: notion-page-icon-response
- name: Page Or Data Source
  property_count: 7
  slug: notion-page-or-data-source-list-response
- name: Notion Page
  property_count: 15
  slug: notion-page
- name: PaginatedList
  property_count: 6
  slug: notion-paginatedlist
- name: Parent
  property_count: 5
  slug: notion-parent
- name: partialDataSourceObjectResponse
  property_count: 3
  slug: notion-partial-data-source-object-response
- name: partialDataSourceViewObjectResponse
  property_count: 4
  slug: notion-partial-data-source-view-object-response
- name: partialUserObjectResponse
  property_count: 2
  slug: notion-partial-user-object-response
- name: PartialUser
  property_count: 2
  slug: notion-partialuser
- name: propertyConfigurationRequest
  property_count: 1
  slug: notion-property-configuration-request
- name: PropertySchema
  property_count: 3
  slug: notion-propertyschema
- name: publicApiAsyncTaskStatusResultJsonValue
  property_count: 0
  slug: notion-public-api-async-task-status-result-json-value
- name: requestStatusResponse
  property_count: 2
  slug: notion-request-status-response
- name: richTextItemResponse
  property_count: 3
  slug: notion-rich-text-item-response
- name: RichText
  property_count: 7
  slug: notion-richtext
- name: sessionAgentIdFilter
  property_count: 2
  slug: notion-session-agent-id-filter
- name: sessionIdFilter
  property_count: 2
  slug: notion-session-id-filter
- name: sessionNestedFilter
  property_count: 0
  slug: notion-session-nested-filter
- name: sessionStatusFilter
  property_count: 2
  slug: notion-session-status-filter
- name: sessionTimestampFilter
  property_count: 2
  slug: notion-session-timestamp-filter
- name: updateViewRequest
  property_count: 5
  slug: notion-update-view-request
- name: User
  property_count: 7
  slug: notion-user
- name: viewFilterRequest
  property_count: 0
  slug: notion-view-filter-request
- name: viewQueryResponse
  property_count: 9
  slug: notion-view-query-response
- name: viewSortRequest
  property_count: 0
  slug: notion-view-sort-request
json_structures:
- name: Notion Structure
  property_count: 0
  slug: notion-structure
jsonld:
- class_count: 0
  name: Notion Context
  property_count: 12
  slug: notion-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.notion.com; 18 tools listed.
  name: Notion MCP Server
  slug: notion
modified: '2026-06-20'
name: Notion
nav: Providers
network: true
overview: 'Notion publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Blocks API, Comments API, Databases API, and 20 more. Tagged areas include Collaboration, Database, Ideas, Notes, and Productivity.


  The Notion catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Notion''s developer surface includes API reference, changelog, CLI, authentication, documentation, engineering blog, code examples, and 130 more developer resources.'
plans:
- name: Notion Plans Pricing
  plan_count: 6
  slug: notion-plans-pricing
- name: Notion Price Estimates
  plan_count: 0
  slug: notion-price-estimates
random_paper: 23
rate_limits:
- limit_count: 3
  name: Notion Rate Limits
  slug: notion-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Notion — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 5
  slug: notion-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Notion — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: notion-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Notion API Rules
  rule_count: 51
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 6
  slug: notion-rules
score:
  band: exemplar
  composite: 78.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    - against: base
      contribution: -1.16
      facet: open_source
      score: 61.7
      weight: 0.1
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 73.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 78.76
  coverage:
    artifact_dirs: 52
    catalog_earned: 76.0
    catalog_earned_first_party: 12.0
    catalog_gap: 39.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 89.4
    contract_governance: 45.5
    contract_quality: 72.4
    developer_ergonomics: 84.3
    discoverability: 66.7
    operational_transparency: 64.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  open_source:
    applies: true
    score: 61.7
  previous_composite: 78.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/notion/notion-2026-06-20T190428.png
security:
- kind: authentication
  name: Notion Authentication
  slug: notion-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Notion Domain Security
  slug: notion-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Notion Vulnerability Disclosure
  slug: notion-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Notion Trust Center
  slug: notion-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 4
skills:
- name: notion-comments-create-and-list
  slug: notion-comments-create-and-list
  url: https://artifacts.apis.io/notion/skills/notion-comments-create-and-list.md
- name: notion-create-retrieve-update-page
  slug: notion-create-retrieve-update-page
  url: https://artifacts.apis.io/notion/skills/notion-create-retrieve-update-page.md
- name: notion-create-view-and-query
  slug: notion-create-view-and-query
  url: https://artifacts.apis.io/notion/skills/notion-create-view-and-query.md
- name: notion-databases-create-and-query
  slug: notion-databases-create-and-query
  url: https://artifacts.apis.io/notion/skills/notion-databases-create-and-query.md
slug: notion
tags:
- Collaboration
- Database
- Ideas
- Notes
- Productivity
- Project
- T1
- Task
- Wiki
- Workspace
- Knowledge Management
website: https://www.notion.com/
---
