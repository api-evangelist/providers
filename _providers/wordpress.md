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
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: WordPress Agentic Access
  operation_count: 24
  slug: wordpress-agentic-access
  summary_line: 24 operations · 6 acting
api_count: 17
apis:
- description: WP-CLI is the command-line interface for WordPress. It provides commands for managing WordPress installations, plugins, themes, users, content, and more without using a web browser. WP-CLI is widely u
  name: WP-CLI
  slug: wp-cli
- description: The Block Editor API (Gutenberg) enables developers to create custom blocks, block patterns, block templates, and editor plugins for the WordPress Block Editor. It includes JavaScript and PHP APIs for
  name: WordPress Block Editor API
  slug: block-editor-api
- description: WordPress AI API provides a provider-agnostic interface for integrating generative AI capabilities into WordPress plugins and themes. It supports multiple AI providers (OpenAI, Google, Anthropic) thro
  name: WordPress AI API
  slug: ai-api
- baseURL: https://{site}/wp-json
  baseurl_source: declared
  description: Query registered block types
  name: WordPress Block Types API
  phrasing_intents:
  - id: listBlockTypes
    intent: List registered block types
    question: Which block types are registered on my site?
  phrasing_ops: 1
  slug: wordpress-block-types-api
- baseURL: https://{site}/wp-json
  baseurl_source: declared
  description: Manage reusable blocks
  name: WordPress Blocks API
  phrasing_intents:
  - id: listBlocks
    intent: List reusable blocks
    question: Which reusable blocks have I saved for blocks?
  phrasing_ops: 1
  slug: wordpress-blocks-api
- baseURL: https://{site}/wp-json
  baseurl_source: declared
  description: Manage post categories
  name: WordPress Categories API
  phrasing_intents:
  - id: listCategories
    intent: List post categories
    question: What categories exist on my WordPress site?
  - id: createCategory
    intent: Create a post category
    question: How do I create a new category for my posts?
  phrasing_ops: 2
  slug: wordpress-categories-api
- baseURL: https://{site}/wp-json
  baseurl_source: declared
  description: Manage WordPress comments
  name: WordPress Comments API
  phrasing_intents:
  - id: listComments
    intent: List comments on a post
    question: How do I get the comments on a WordPress post?
  - id: createComment
    intent: Post a comment on a post
    question: How do I post a comment on a WordPress post?
  phrasing_ops: 2
  slug: wordpress-comments-api
- baseURL: https://{site}/wp-json
  baseurl_source: declared
  description: Manage WordPress media library
  name: WordPress Media API
  phrasing_intents:
  - id: listMedia
    intent: List media items
    question: How do I list all images and files in the media library?
  - id: getMedia
    intent: Get a media item
    question: How do I fetch one image or file from the media library by ID?
  phrasing_ops: 2
  slug: wordpress-media-api
- baseURL: https://{site}/wp-json
  baseurl_source: declared
  description: Manage WordPress pages
  name: WordPress Pages API
  phrasing_intents:
  - id: listPages
    intent: List pages on the site
    question: Which pages are published on my WordPress site?
  - id: createPage
    intent: Create a new page
    question: How do I create a new page through the REST API?
  - id: getPage
    intent: Get a single page
    question: What is the content of one specific page?
  phrasing_ops: 3
  slug: wordpress-pages-api
- baseURL: https://{site}/wp-json
  baseurl_source: declared
  description: Manage WordPress plugins
  name: WordPress Plugins API
  phrasing_intents:
  - id: listPlugins
    intent: List installed plugins
    question: Which plugins are installed on my WordPress site?
  phrasing_ops: 1
  slug: wordpress-plugins-api
- baseURL: https://{site}/wp-json
  baseurl_source: declared
  description: Query registered post types
  name: WordPress Post Types API
  phrasing_intents:
  - id: listPostTypes
    intent: List registered post types
    question: Which post types are registered on my WordPress site?
  phrasing_ops: 1
  slug: wordpress-post-types-api
- baseURL: https://{site}/wp-json
  baseurl_source: declared
  description: Manage WordPress posts
  name: WordPress Posts API
  phrasing_intents:
  - id: listPosts
    intent: List posts on the site
    question: How do I list all the posts on my WordPress site?
  - id: createPost
    intent: Create a new post
    question: How do I create a new blog post through the REST API?
  - id: getPost
    intent: Get a single post
    question: How do I fetch one post by its ID?
  - id: updatePost
    intent: Update an existing post
    question: How do I edit an existing post's title or content?
  - id: deletePost
    intent: Delete a post
    question: How do I delete a post from my site?
  phrasing_ops: 5
  slug: wordpress-posts-api
- baseURL: https://{site}/wp-json
  baseurl_source: declared
  description: Search across WordPress content
  name: WordPress Search API
  phrasing_intents:
  - id: searchContent
    intent: Search posts, pages and other content
    question: How do I find posts and pages by keyword?
  phrasing_ops: 1
  slug: wordpress-search-api
- baseURL: https://{site}/wp-json
  baseurl_source: declared
  description: Manage site settings
  name: WordPress Settings API
  phrasing_intents:
  - id: getSettings
    intent: Get registered site settings
    question: What site settings are registered on my WordPress site?
  phrasing_ops: 1
  slug: wordpress-settings-api
- baseURL: https://{site}/wp-json
  baseurl_source: declared
  description: Manage post tags
  name: WordPress Tags API
  phrasing_intents:
  - id: listTags
    intent: List post tags
    question: What tags are used on my WordPress site?
  phrasing_ops: 1
  slug: wordpress-tags-api
- baseURL: https://{site}/wp-json
  baseurl_source: declared
  description: Manage WordPress themes
  name: WordPress Themes API
  phrasing_intents:
  - id: listThemes
    intent: List installed themes
    question: Which themes are installed on my site?
  phrasing_ops: 1
  slug: wordpress-themes-api
- baseURL: https://{site}/wp-json
  baseurl_source: declared
  description: Manage WordPress users
  name: WordPress Users API
  phrasing_intents:
  - id: listUsers
    intent: List users on the site
    question: How do I get the site's user accounts?
  - id: getUser
    intent: Get a user by ID
    question: How do I look up one user's profile by ID?
  phrasing_ops: 2
  slug: wordpress-users-api
arazzos:
- description: Resolve a user by role, confirm them, and publish a post under their byline.
  name: WordPress Assign Post to Author
  slug: wordpress-assign-post-to-author-workflow
- description: Find an image in the media library and publish a post that features it.
  name: WordPress Attach Featured Media to Post
  slug: wordpress-attach-featured-media-to-post-workflow
- description: Create a category, publish a post into it, then read the post back.
  name: WordPress Categorize and Publish Post
  slug: wordpress-categorize-and-publish-post-workflow
- description: Search for a post, post a comment on it, then list comments to confirm.
  name: WordPress Comment on Found Post
  slug: wordpress-comment-on-found-post-workflow
- description: Find a parent page by title and create a child page nested beneath it.
  name: WordPress Create Subpage Under Parent
  slug: wordpress-create-subpage-under-parent-workflow
- description: Create a draft post, revise it, then flip it to published.
  name: WordPress Draft Then Publish Post
  slug: wordpress-draft-then-publish-post-workflow
- description: Find a tag by name and apply it to an existing post.
  name: WordPress Tag an Existing Post
  slug: wordpress-tag-an-existing-post-workflow
- description: Find a published post by search and revert it to draft.
  name: WordPress Unpublish Post to Draft
  slug: wordpress-unpublish-post-to-draft-workflow
artifact_total: 145
collections:
- collection_type: postman
  name: WordPress REST API
  slug: postman-wordpress-rest-api
- collection_type: open
  name: WordPress REST Block Types API
  slug: open-wordpress-block-types-api
- collection_type: open
  name: WordPress REST Block Types Blocks API
  slug: open-wordpress-blocks-api
- collection_type: open
  name: WordPress REST Block Types Categories API
  slug: open-wordpress-categories-api
- collection_type: open
  name: WordPress REST Block Types Comments API
  slug: open-wordpress-comments-api
- collection_type: open
  name: WordPress REST Block Types Media API
  slug: open-wordpress-media-api
- collection_type: open
  name: WordPress REST Block Types Pages API
  slug: open-wordpress-pages-api
- collection_type: open
  name: WordPress REST Block Types Plugins API
  slug: open-wordpress-plugins-api
- collection_type: open
  name: WordPress REST Block Types Post Types API
  slug: open-wordpress-post-types-api
- collection_type: open
  name: WordPress REST Block Types Posts API
  slug: open-wordpress-posts-api
- collection_type: open
  name: WordPress REST API
  slug: open-wordpress-rest-api
- collection_type: open
  name: WordPress REST Block Types Search API
  slug: open-wordpress-search-api
- collection_type: open
  name: WordPress REST Block Types Settings API
  slug: open-wordpress-settings-api
- collection_type: open
  name: WordPress REST Block Types Tags API
  slug: open-wordpress-tags-api
- collection_type: open
  name: WordPress REST Block Types Themes API
  slug: open-wordpress-themes-api
- collection_type: open
  name: WordPress REST Block Types Users API
  slug: open-wordpress-users-api
common:
- group: other
  href: https://artifacts.apis.io/wordpress/capabilities/wordpress-capability-edges.yml
  title: WordPress Business Capability Map
  type: CapabilityMap
  url: capabilities/wordpress-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/wordpress/plans/wordpress-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wordpress-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wordpress/rate-limits/wordpress-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wordpress-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wordpress/finops/wordpress-finops.yml
  title: ''
  type: FinOps
  url: finops/wordpress-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.wordpress.org/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/wp-cli/wp-cli/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/wp-cli/wp-cli/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/wp-cli/wp-cli/blob/main/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/wp-cli/wp-cli/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/wordpress/agentic-access/wordpress-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wordpress-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wordpress/security/wordpress-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wordpress-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wordpress/security/wordpress-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wordpress-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wordpress/authentication/wordpress-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wordpress-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/wordpress/overview
- group: design
  href: https://artifacts.apis.io/wordpress/arazzo/wordpress-assign-post-to-author-workflow.yml
  title: WordPress Assign Post to Author
  type: Arazzo
  url: arazzo/wordpress-assign-post-to-author-workflow.yml
- group: design
  href: https://artifacts.apis.io/wordpress/arazzo/wordpress-attach-featured-media-to-post-workflow.yml
  title: WordPress Attach Featured Media to Post
  type: Arazzo
  url: arazzo/wordpress-attach-featured-media-to-post-workflow.yml
- group: design
  href: https://artifacts.apis.io/wordpress/arazzo/wordpress-categorize-and-publish-post-workflow.yml
  title: WordPress Categorize and Publish Post
  type: Arazzo
  url: arazzo/wordpress-categorize-and-publish-post-workflow.yml
- group: design
  href: https://artifacts.apis.io/wordpress/arazzo/wordpress-comment-on-found-post-workflow.yml
  title: WordPress Comment on Found Post
  type: Arazzo
  url: arazzo/wordpress-comment-on-found-post-workflow.yml
- group: design
  href: https://artifacts.apis.io/wordpress/arazzo/wordpress-create-subpage-under-parent-workflow.yml
  title: WordPress Create Subpage Under Parent
  type: Arazzo
  url: arazzo/wordpress-create-subpage-under-parent-workflow.yml
- group: design
  href: https://artifacts.apis.io/wordpress/arazzo/wordpress-draft-then-publish-post-workflow.yml
  title: WordPress Draft Then Publish Post
  type: Arazzo
  url: arazzo/wordpress-draft-then-publish-post-workflow.yml
- group: design
  href: https://artifacts.apis.io/wordpress/arazzo/wordpress-tag-an-existing-post-workflow.yml
  title: WordPress Tag an Existing Post
  type: Arazzo
  url: arazzo/wordpress-tag-an-existing-post-workflow.yml
- group: design
  href: https://artifacts.apis.io/wordpress/arazzo/wordpress-unpublish-post-to-draft-workflow.yml
  title: WordPress Unpublish Post to Draft
  type: Arazzo
  url: arazzo/wordpress-unpublish-post-to-draft-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://developer.wordpress.org/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/WordPress
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/WordPress/wordpress-develop
- group: docs
  title: ''
  type: Documentation
  url: https://developer.wordpress.org/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.wordpress.org/rest-api/using-the-rest-api/
- group: company
  title: ''
  type: Blog
  url: https://developer.wordpress.org/news/
- group: operate
  title: ''
  type: ChangeLog
  url: https://wordpress.org/documentation/article/wordpress-versions/
- group: operate
  title: ''
  type: Support
  url: https://wordpress.org/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.incsub.com/status/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wordpress.org/about/license/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://automattic.com/privacy/
- group: auth
  title: ''
  type: Security
  url: https://wordpress.org/about/security/
- group: learn
  title: ''
  type: Training
  url: https://learn.wordpress.org/
- group: operate
  title: ''
  type: Support
  url: https://wordpress.org/support/forums/
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/wordpress
- group: build
  title: PHP Toolkit
  type: SDKs
  url: https://github.com/WordPress/php-toolkit
- group: design
  href: https://artifacts.apis.io/wordpress/rules/wordpress-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/wordpress-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/wordpress/vocabulary/wordpress-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wordpress-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wordpress/json-ld/wordpress-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wordpress-context.jsonld
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/WordPress/mcp-adapter
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/WordPress/agent-skills
- group: other
  href: https://artifacts.apis.io/wordpress/privacy/wordpress-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wordpress-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/wordpress/data-license/wordpress-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wordpress-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/wordpress/core-contributor-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/wordpress/gutenberg
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/wordpress/openstation
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/wordpress/wp-bench
created: '2025'
description: WordPress is an open-source content management system (CMS) that powers a significant portion of websites on the internet. Its REST API enables applications to interact with WordPress sites by sending and receiving data as JSON, allowing developers to build decoupled frontends, mobile apps, and integrations in any language. The extensive plugin and theme ecosystem, block editor, and AI capabilities make it accessible for building everything from personal blogs to complex enterprise websites.
examples:
- key_count: 5
  name: WordPress Block Example
  slug: wordpress-block-example
- key_count: 6
  name: WordPress Block Type Example
  slug: wordpress-block-type-example
- key_count: 10
  name: WordPress Comment Example
  slug: wordpress-comment-example
- key_count: 5
  name: WordPress Comment Input Example
  slug: wordpress-comment-input-example
- key_count: 10
  name: WordPress Media Item Example
  slug: wordpress-media-item-example
- key_count: 12
  name: WordPress Page Example
  slug: wordpress-page-example
- key_count: 5
  name: WordPress Page Input Example
  slug: wordpress-page-input-example
- key_count: 8
  name: WordPress Plugin Example
  slug: wordpress-plugin-example
- key_count: 20
  name: WordPress Post Example
  slug: wordpress-post-example
- key_count: 8
  name: WordPress Post Input Example
  slug: wordpress-post-input-example
- key_count: 7
  name: WordPress Post Type Example
  slug: wordpress-post-type-example
- key_count: 2
  name: WordPress Rendered Content Example
  slug: wordpress-rendered-content-example
- key_count: 5
  name: WordPress Search Result Example
  slug: wordpress-search-result-example
- key_count: 12
  name: WordPress Settings Example
  slug: wordpress-settings-example
- key_count: 8
  name: WordPress Term Example
  slug: wordpress-term-example
- key_count: 4
  name: WordPress Term Input Example
  slug: wordpress-term-input-example
- key_count: 9
  name: WordPress Theme Example
  slug: wordpress-theme-example
- key_count: 7
  name: WordPress User Example
  slug: wordpress-user-example
features:
- description: JSON-based REST API for interacting with WordPress content including posts, pages, media, users, and custom post types
  name: REST API
- description: Gutenberg block editor with JavaScript and PHP APIs for creating custom blocks and extending the editing experience
  name: Block Editor
- description: Built-in authentication mechanism for third-party applications using per-application passwords with granular scoping
  name: Application Passwords
- description: Command-line interface for managing WordPress installations, automating tasks, and running deployments
  name: WP-CLI
- description: Hooks and filters system for extending WordPress functionality through plugins without modifying core code
  name: Plugin API
- description: WordPress Multisite enables running a network of sites from a single WordPress installation with shared users and plugins
  name: Multisite
- description: Run WordPress in the browser via WebAssembly PHP for development, testing, and demonstrations
  name: WordPress Playground
- description: Provider-agnostic PHP AI client SDK and MCP adapter for integrating generative AI capabilities into WordPress
  name: AI Integration
finops:
- has_sources: false
  method: generated
  name: WordPress Finops
  primary_unit: request
  service_category: API
  slug: wordpress-finops
  template: true
graphqls:
- description: WordPress supports a full-featured GraphQL API through the [WPGraphQL plugin](https://www.wpgraphql.com/), an open-source WordPress plugin that provides an extendable GraphQL schema and API for any Wo
  name: WordPress GraphQL API
  slug: wordpress-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wordpress.png
integrations:
- description: E-commerce plugin with its own REST API that extends WordPress for online stores
  name: WooCommerce
- description: WordPress.com connectivity plugin providing security, performance, and marketing tools
  name: Jetpack
- description: Custom field framework for extending WordPress content models with structured data
  name: Advanced Custom Fields
- description: Visual page builder with REST API extensions for custom integrations
  name: Elementor
- description: AI provider integration via WordPress AI API for content generation and assistance
  name: OpenAI
- description: AI provider integration via WordPress AI API using Claude models
  name: Anthropic
- description: AI provider integration via WordPress AI API for Gemini models
  name: Google AI
json_schemas:
- name: Block
  property_count: 5
  slug: wordpress-block
- name: BlockType
  property_count: 6
  slug: wordpress-block-type
- name: CommentInput
  property_count: 5
  slug: wordpress-comment-input
- name: Comment
  property_count: 10
  slug: wordpress-comment
- name: MediaItem
  property_count: 10
  slug: wordpress-media-item
- name: PageInput
  property_count: 5
  slug: wordpress-page-input
- name: Page
  property_count: 12
  slug: wordpress-page
- name: Plugin
  property_count: 8
  slug: wordpress-plugin
- name: PostInput
  property_count: 8
  slug: wordpress-post-input
- name: Post
  property_count: 20
  slug: wordpress-post
- name: PostType
  property_count: 7
  slug: wordpress-post-type
- name: RenderedContent
  property_count: 2
  slug: wordpress-rendered-content
- name: SearchResult
  property_count: 5
  slug: wordpress-search-result
- name: Settings
  property_count: 12
  slug: wordpress-settings
- name: TermInput
  property_count: 4
  slug: wordpress-term-input
- name: Term
  property_count: 8
  slug: wordpress-term
- name: Theme
  property_count: 9
  slug: wordpress-theme
- name: User
  property_count: 7
  slug: wordpress-user
json_structures:
- name: WordPress Block Structure
  property_count: 5
  slug: wordpress-block-structure
- name: WordPress Block Type Structure
  property_count: 6
  slug: wordpress-block-type-structure
- name: WordPress Comment Input Structure
  property_count: 5
  slug: wordpress-comment-input-structure
- name: WordPress Comment Structure
  property_count: 10
  slug: wordpress-comment-structure
- name: WordPress Media Item Structure
  property_count: 10
  slug: wordpress-media-item-structure
- name: WordPress Page Input Structure
  property_count: 5
  slug: wordpress-page-input-structure
- name: WordPress Page Structure
  property_count: 12
  slug: wordpress-page-structure
- name: WordPress Plugin Structure
  property_count: 8
  slug: wordpress-plugin-structure
- name: WordPress Post Input Structure
  property_count: 8
  slug: wordpress-post-input-structure
- name: WordPress Post Structure
  property_count: 20
  slug: wordpress-post-structure
- name: WordPress Post Type Structure
  property_count: 7
  slug: wordpress-post-type-structure
- name: WordPress Rendered Content Structure
  property_count: 2
  slug: wordpress-rendered-content-structure
- name: WordPress Search Result Structure
  property_count: 5
  slug: wordpress-search-result-structure
- name: WordPress Settings Structure
  property_count: 12
  slug: wordpress-settings-structure
- name: WordPress Term Input Structure
  property_count: 4
  slug: wordpress-term-input-structure
- name: WordPress Term Structure
  property_count: 8
  slug: wordpress-term-structure
- name: WordPress Theme Structure
  property_count: 9
  slug: wordpress-theme-structure
- name: WordPress User Structure
  property_count: 7
  slug: wordpress-user-structure
jsonld:
- class_count: 18
  name: Wordpress Context
  property_count: 62
  slug: wordpress-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-19'
name: WordPress
nav: Providers
network: true
overview: 'WordPress is listed with 17 APIs on the [APIs.io](https://apis.io/) network, including Block Types API, Blocks API, Categories API, and 14 more. Tagged areas include CMS, Content Management, Open Source, and WordPress.


  The WordPress catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  WordPress'' developer surface includes authentication, developer portal, documentation, getting-started guide, engineering blog, changelog, support, and 42 more developer resources.'
plans:
- name: WordPress Plans Pricing
  plan_count: 3
  slug: wordpress-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 5
  name: WordPress Rate Limits
  slug: wordpress-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: WordPress — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: wordpress-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: WordPress API Rules
  rule_count: 46
  severity_counts:
    error: 10
    hint: 0
    info: 13
    warn: 23
  slug: wordpress-spectral-rules
score:
  band: developing
  composite: 46.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: base
      contribution: 0.55
      facet: open_source
      score: 50.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.89
  coverage:
    artifact_dirs: 32
    catalog_earned: 65.0
    catalog_earned_first_party: 0.0
    catalog_gap: 50.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 27.3
    contract_quality: 42.4
    developer_ergonomics: 70.2
    discoverability: 60.0
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 50.0
  previous_composite: 46.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 15
      marker_coverage: 100.0
      total: 15
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wordpress/wordpress-2026-06-20T201546.png
security:
- kind: authentication
  name: WordPress Authentication
  slug: wordpress-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: WordPress Domain Security
  slug: wordpress-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: WordPress Vulnerability Disclosure
  slug: wordpress-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 17
skills:
- name: blueprint
  slug: blueprint
- name: wordpress-router
  slug: wordpress-router
- name: wp-abilities-api
  slug: wp-abilities-api
- name: wp-abilities-audit
  slug: wp-abilities-audit
- name: wp-abilities-verify
  slug: wp-abilities-verify
- name: wp-block-development
  slug: wp-block-development
- name: wp-block-themes
  slug: wp-block-themes
- name: wp-interactivity-api
  slug: wp-interactivity-api
- name: wp-performance
  slug: wp-performance
- name: wp-phpstan
  slug: wp-phpstan
- name: wp-playground
  slug: wp-playground
- name: wp-plugin-development
  slug: wp-plugin-development
- name: wp-plugin-directory-guidelines
  slug: wp-plugin-directory-guidelines
- name: wp-project-triage
  slug: wp-project-triage
- name: wp-rest-api
  slug: wp-rest-api
- name: wp-wpcli-and-ops
  slug: wp-wpcli-and-ops
- name: wpds
  slug: wpds
slug: wordpress
tags:
- CMS
- Content Management
- Open Source
- WordPress
use_cases:
- description: Use WordPress as a headless CMS with the REST API to deliver content to any frontend framework like Next.js, Nuxt, or React
  name: Headless CMS
- description: Build iOS and Android apps that read and write WordPress content using the REST API
  name: Mobile Applications
- description: Automate content creation, publishing, and management using WP-CLI in CI/CD pipelines
  name: Content Automation
- description: Create custom Gutenberg blocks for unique editorial experiences and complex page layouts
  name: Custom Block Development
- description: Connect WordPress to external services like CRMs, analytics platforms, and e-commerce systems via the REST API
  name: Third-Party Integrations
- description: Enhance WordPress with AI content generation, writing assistance, and intelligent recommendations
  name: AI-Powered Content
website: https://www.wordpress.org/
---
