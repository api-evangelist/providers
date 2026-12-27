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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: platform
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 35.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: ReadMe Agentic Access
  operation_count: 44
  slug: readme-agentic-access
  summary_line: 44 operations · 25 acting
api_count: 2
apis:
- description: ReadMe operates a hosted Model Context Protocol (MCP) server that lets AI tools (Claude, Cursor, IDEs, CI pipelines) search, read, and update ReadMe documentation through natural language. ReadMe also
  name: ReadMe MCP Server
  slug: mcp-server
- description: ReadMe's Personalized Docs Webhook is the outbound, customer-hosted webhook the developer hub calls at user sign-in to look up a reader's account data. ReadMe POSTs a JSON body containing the user's e
  name: ReadMe Personalized Docs Webhook
  slug: personalized-docs-webhook
- baseURL: https://metrics.readme.io/v1
  baseurl_source: contract
  description: Page view, quality, and search analytics
  name: ReadMe Analytics API
  phrasing_intents:
  - id: getQuality
    intent: Get page quality scores
    question: How well are my documentation pages doing in Docs Audit?
  - id: getPageviews
    intent: Get page view statistics
    question: Which documentation pages get the most views?
  - id: getSearch
    intent: Get search analytics
    question: How are developers searching through my docs?
  phrasing_ops: 3
  slug: readme-analytics-api
- baseURL: https://api.readme.com/v2
  baseurl_source: declared
  description: Manage ReadMe API keys
  name: ReadMe API Keys API
  phrasing_intents:
  - id: getApikeys
    intent: List API keys
    question: Which API keys have been issued for my ReadMe account?
  - id: postApikeys
    intent: Create an API key
    question: How do I generate a new API key for my ReadMe account?
  - id: deleteApikeysById
    intent: Delete an API key
    question: How do I revoke an API key that was leaked?
  phrasing_ops: 3
  slug: readme-api-keys-api
- baseURL: https://api.readme.com/v2
  baseurl_source: declared
  description: Manage versions and branches
  name: ReadMe Branches API
  phrasing_intents:
  - id: getBranches
    intent: List documentation branches
    question: What branches exist in my ReadMe site?
  - id: postBranches
    intent: Create a documentation branch
    question: How do I create a new version branch for my docs?
  - id: getBranchesByBranch
    intent: Get a documentation branch
    question: How do I look up one branch by its name?
  - id: putBranchesByBranch
    intent: Update a documentation branch
    question: How do I rename or change a documentation branch?
  - id: deleteBranchesByBranch
    intent: Delete a documentation branch
    question: How do I delete an old documentation branch?
  phrasing_ops: 5
  slug: readme-branches-api
- baseURL: https://api.readme.com/v2
  baseurl_source: declared
  description: Manage sidebar groupings
  name: ReadMe Categories API
  phrasing_intents:
  - id: getBranchesByBranchCategories
    intent: List a branch's categories
    question: What categories are in my documentation branch?
  - id: postBranchesByBranchCategories
    intent: Create a category in a branch
    question: How do I add a new category to my documentation?
  - id: getBranchesByBranchCategoriesBySlug
    intent: Get one category in a branch
    question: How do I read a single category by its slug?
  - id: putBranchesByBranchCategoriesBySlug
    intent: Update a category in a branch
    question: How do I rename or retitle a category?
  - id: deleteBranchesByBranchCategoriesBySlug
    intent: Delete a category from a branch
    question: How do I remove a category from my documentation?
  phrasing_ops: 5
  slug: readme-categories-api
- baseURL: https://api.readme.com/v2
  baseurl_source: declared
  description: Manage changelog posts
  name: ReadMe Changelog API
  phrasing_intents:
  - id: getBranchesByBranchChangelogs
    intent: List changelog posts for a branch
    question: What release notes have been published for a version branch?
  - id: postBranchesByBranchChangelogs
    intent: Publish a changelog post
    question: How do I publish a new release note for a branch?
  - id: getBranchesByBranchChangelogsBySlug
    intent: Get a changelog post
    question: What does a specific changelog post say?
  - id: putBranchesByBranchChangelogsBySlug
    intent: Update a changelog post
    question: How do I edit an existing changelog post?
  - id: deleteBranchesByBranchChangelogsBySlug
    intent: Delete a changelog post
    question: How do I remove a release note from a branch?
  phrasing_ops: 5
  slug: readme-changelog-api
- baseURL: https://api.readme.com/v2
  baseurl_source: declared
  description: Manage custom documentation pages
  name: ReadMe Custom Pages API
  phrasing_intents:
  - id: getBranchesByBranchCustomPages
    intent: List custom pages in a branch
    question: What custom pages are published in a branch?
  - id: postBranchesByBranchCustomPages
    intent: Create a custom page
    question: How do I add a custom page to my docs?
  - id: getBranchesByBranchCustomPagesBySlug
    intent: Get a custom page
    question: How do I read the content of one custom page?
  - id: putBranchesByBranchCustomPagesBySlug
    intent: Update a custom page
    question: How do I edit an existing custom page?
  - id: deleteBranchesByBranchCustomPagesBySlug
    intent: Delete a custom page
    question: How do I remove a custom page from my docs?
  phrasing_ops: 5
  slug: readme-custom-pages-api
- baseURL: https://api.readme.com/v2
  baseurl_source: declared
  description: Manage knowledge base guide pages
  name: ReadMe Guides API
  phrasing_intents:
  - id: getBranchesByBranchGuides
    intent: List the guides in a branch
    question: What guides are published in a particular version of my hub?
  - id: postBranchesByBranchGuides
    intent: Create a guide page
    question: How do I add a new guide to my developer hub?
  - id: getBranchesByBranchGuidesBySlug
    intent: Get a guide page
    question: How do I fetch one guide page by its slug?
  - id: putBranchesByBranchGuidesBySlug
    intent: Update a guide page
    question: How do I edit an existing guide page?
  - id: deleteBranchesByBranchGuidesBySlug
    intent: Delete a guide page
    question: How do I remove a guide from my hub?
  phrasing_ops: 5
  slug: readme-guides-api
- baseURL: https://api.readme.com/v2
  baseurl_source: declared
  description: Upload and manage images
  name: ReadMe Images API
  phrasing_intents:
  - id: postImages
    intent: Upload an image to the hub
    question: How do I upload an image so it can be used in my API reference pages?
  phrasing_ops: 1
  slug: readme-images-api
- baseURL: https://metrics.readme.io/v1
  baseurl_source: contract
  description: Send API request metrics from server-side SDKs
  name: ReadMe Metrics API
  phrasing_intents:
  - id: postRequest
    intent: Submit API request logs for analysis
    question: How do I send my API request and response logs to ReadMe for analysis?
  phrasing_ops: 1
  slug: readme-metrics-api
- baseURL: https://api.readme.com/v2
  baseurl_source: declared
  description: Manage interactive recipe content
  name: ReadMe Recipes API
  phrasing_intents:
  - id: getRecipes
    intent: List recipe examples
    question: What example recipes are available for my API?
  - id: postRecipes
    intent: Create a recipe example
    question: How do I add a new example recipe to my hub?
  - id: getRecipesBySlug
    intent: Get a recipe example
    question: How do I read one example recipe by slug?
  - id: putRecipesBySlug
    intent: Update a recipe example
    question: Can I edit an existing example recipe?
  - id: deleteRecipesBySlug
    intent: Delete a recipe example
    question: How do I remove an example recipe?
  phrasing_ops: 5
  slug: readme-recipes-api
- baseURL: https://api.readme.com/v2
  baseurl_source: declared
  description: Search knowledge base content
  name: ReadMe Search API
  phrasing_intents:
  - id: getSearch
    intent: Search the knowledge base
    question: How do I search my developer hub's knowledge base for a term?
  phrasing_ops: 1
  slug: readme-search-api
- baseURL: https://api.readme.com/v2
  baseurl_source: declared
  description: Manage API definitions and reference pages
  name: ReadMe APIs API
  phrasing_intents:
  - id: getBranchesByBranchApis
    intent: List API definitions on a branch
    question: Which API definitions exist on a ReadMe branch?
  - id: postBranchesByBranchApis
    intent: Upload an API definition
    question: How do I upload a new API definition to a ReadMe branch?
  - id: getBranchesByBranchApisById
    intent: Get an API definition
    question: What are the details of one API definition on a branch?
  - id: putBranchesByBranchApisById
    intent: Update an API definition
    question: How do I change an existing API definition on a branch?
  - id: deleteBranchesByBranchApisById
    intent: Delete an API definition
    question: How do I remove an API definition from a branch?
  phrasing_ops: 5
  slug: readme-apis-api
arazzos:
- description: Create a branch (version), add a category, and seed it with a first guide.
  name: ReadMe Stand Up A New Version With Starter Docs
  slug: readme-create-branch-with-guide-workflow
- description: Create a sidebar category and immediately add a guide page to it.
  name: ReadMe Create A Category With A Guide
  slug: readme-create-category-with-guide-workflow
- description: Create a changelog post on a branch and read it back by slug.
  name: ReadMe Publish A Changelog Post
  slug: readme-publish-changelog-post-workflow
- description: Create a custom page on a branch and read it back by slug.
  name: ReadMe Publish A Custom Page
  slug: readme-publish-custom-page-workflow
- description: Create an interactive recipe and read it back by slug.
  name: ReadMe Publish A Recipe
  slug: readme-publish-recipe-workflow
- description: Create a branch, upload its API definition, and post a launch changelog.
  name: ReadMe Cut A Version And Announce It
  slug: readme-release-version-workflow
- description: Send API request logs to Metrics, then retrieve page quality scores.
  name: ReadMe Submit Metrics And Audit Quality
  slug: readme-submit-metrics-and-audit-workflow
- description: Upload an OpenAPI definition to a branch and read the created definition back.
  name: ReadMe Upload An API Definition And Verify
  slug: readme-upload-api-definition-workflow
- description: Find a category by slug and update it if it exists, otherwise create it.
  name: ReadMe Upsert A Category
  slug: readme-upsert-category-workflow
- description: Find a changelog post by slug and update it if it exists, otherwise create it.
  name: ReadMe Upsert A Changelog Post
  slug: readme-upsert-changelog-post-workflow
- description: Find a custom page by slug and update it if it exists, otherwise create it.
  name: ReadMe Upsert A Custom Page
  slug: readme-upsert-custom-page-workflow
- description: Find a guide by slug and update it if it exists, otherwise create it.
  name: ReadMe Upsert A Guide Page
  slug: readme-upsert-guide-workflow
artifact_total: 68
asyncapis:
- description: AsyncAPI 2.6 description of ReadMe's Personalized Docs Webhook surface. The Personalized Docs Webhook is the integration that lets ReadMe inject a logged-in end user's account data into a project's ho
  name: ReadMe Personalized Docs Webhook
  slug: readme-personalized-docs-webhook-asyncapi
collections:
- collection_type: open
  name: ReadMe Developer Metrics Analytics API
  slug: open-readme-analytics-api
- collection_type: open
  name: ReadMe Developer Metrics Analytics API Keys API
  slug: open-readme-api-keys-api
- collection_type: open
  name: ReadMe Developer Metrics Analytics APIs API
  slug: open-readme-apis-api
- collection_type: open
  name: ReadMe Developer Metrics Analytics Branches API
  slug: open-readme-branches-api
- collection_type: open
  name: ReadMe Developer Metrics Analytics Categories API
  slug: open-readme-categories-api
- collection_type: open
  name: ReadMe Developer Metrics Analytics Changelog API
  slug: open-readme-changelog-api
- collection_type: open
  name: ReadMe Developer Metrics Analytics Custom Pages API
  slug: open-readme-custom-pages-api
- collection_type: open
  name: ReadMe Developer Metrics API
  slug: open-readme-developer-metrics
- collection_type: open
  name: ReadMe Developer Metrics Analytics Guides API
  slug: open-readme-guides-api
- collection_type: open
  name: ReadMe Developer Metrics Analytics Images API
  slug: open-readme-images-api
- collection_type: open
  name: ReadMe Developer Analytics Metrics API
  slug: open-readme-metrics-api
- collection_type: open
  name: ReadMe Developer Metrics Analytics Recipes API
  slug: open-readme-recipes-api
- collection_type: open
  name: ReadMe Developer Metrics Analytics Search API
  slug: open-readme-search-api
- collection_type: open
  name: ReadMe API
  slug: open-readme
common:
- group: agent
  href: https://artifacts.apis.io/readme/mcp/readme-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/readme-mcp.yml
- group: auth
  href: https://artifacts.apis.io/readme/well-known/readme-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/readme-security.txt
- group: build
  href: https://artifacts.apis.io/readme/integrations/readme-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/readme-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/readme/capabilities/readme-capability-edges.yml
  title: ReadMe Business Capability Map
  type: CapabilityMap
  url: capabilities/readme-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/readme/rules/readme-rules.yml
  title: ''
  type: Spectral
  url: rules/readme-rules.yml
- group: design
  href: https://artifacts.apis.io/readme/rules/readme-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/readme-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/readme/rules/readme-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/readme-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/readme/json-ld/readme-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/readme-context.jsonld
- group: agent
  href: https://artifacts.apis.io/readme/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/readme/asyncapi/readme-personalized-docs-webhook-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/readme-personalized-docs-webhook-asyncapi.yml
- group: docs
  href: https://artifacts.apis.io/readme/asyncapi/readme-personalized-docs-webhook-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/readme-personalized-docs-webhook-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/readme/data-model/readme-data-model.yml
  title: ''
  type: DataModel
  url: data-model/readme-data-model.yml
- group: build
  href: https://artifacts.apis.io/readme/cli/readme-cli.yml
  title: ''
  type: CLI
  url: cli/readme-cli.yml
- group: design
  href: https://artifacts.apis.io/readme/conventions/readme-conventions.yml
  title: ''
  type: Conventions
  url: conventions/readme-conventions.yml
- group: design
  href: https://artifacts.apis.io/readme/errors/readme-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/readme-problem-types.yml
- group: design
  href: https://artifacts.apis.io/readme/conformance/readme-conformance.yml
  title: ''
  type: Conformance
  url: conformance/readme-conformance.yml
- group: agent
  href: https://artifacts.apis.io/readme/llms/readme-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/readme-llms.txt
- group: agent
  href: https://artifacts.apis.io/readme/well-known/readme-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/readme-well-known.yml
- group: other
  href: https://artifacts.apis.io/readme/hosts/readme-hosts.yml
  title: ''
  type: Hosts
  url: hosts/readme-hosts.yml
- group: other
  href: https://artifacts.apis.io/readme/vendors/readme-vendors.yml
  title: ''
  type: Vendors
  url: vendors/readme-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.readme.com/
- group: operate
  title: ''
  type: Support
  url: https://readme.com/help-center
- group: other
  href: https://artifacts.apis.io/readme/vendor-facets/readme-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/readme-vendor-facets.yml
- group: company
  title: ''
  type: Website
  url: https://www.readme.com/
- group: agent
  href: https://artifacts.apis.io/readme/agentic-access/readme-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/readme-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/readme/security/readme-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/readme-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/readme/authentication/readme-authentication.yml
  title: ''
  type: Authentication
  url: authentication/readme-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/readme/overview
- group: design
  href: https://artifacts.apis.io/readme/arazzo/readme-create-branch-with-guide-workflow.yml
  title: ReadMe Stand Up A New Version With Starter Docs
  type: Arazzo
  url: arazzo/readme-create-branch-with-guide-workflow.yml
- group: design
  href: https://artifacts.apis.io/readme/arazzo/readme-create-category-with-guide-workflow.yml
  title: ReadMe Create A Category With A Guide
  type: Arazzo
  url: arazzo/readme-create-category-with-guide-workflow.yml
- group: design
  href: https://artifacts.apis.io/readme/arazzo/readme-publish-changelog-post-workflow.yml
  title: ReadMe Publish A Changelog Post
  type: Arazzo
  url: arazzo/readme-publish-changelog-post-workflow.yml
- group: design
  href: https://artifacts.apis.io/readme/arazzo/readme-publish-custom-page-workflow.yml
  title: ReadMe Publish A Custom Page
  type: Arazzo
  url: arazzo/readme-publish-custom-page-workflow.yml
- group: design
  href: https://artifacts.apis.io/readme/arazzo/readme-publish-recipe-workflow.yml
  title: ReadMe Publish A Recipe
  type: Arazzo
  url: arazzo/readme-publish-recipe-workflow.yml
- group: design
  href: https://artifacts.apis.io/readme/arazzo/readme-release-version-workflow.yml
  title: ReadMe Cut A Version And Announce It
  type: Arazzo
  url: arazzo/readme-release-version-workflow.yml
- group: design
  href: https://artifacts.apis.io/readme/arazzo/readme-submit-metrics-and-audit-workflow.yml
  title: ReadMe Submit Metrics And Audit Quality
  type: Arazzo
  url: arazzo/readme-submit-metrics-and-audit-workflow.yml
- group: design
  href: https://artifacts.apis.io/readme/arazzo/readme-upload-api-definition-workflow.yml
  title: ReadMe Upload An API Definition And Verify
  type: Arazzo
  url: arazzo/readme-upload-api-definition-workflow.yml
- group: design
  href: https://artifacts.apis.io/readme/arazzo/readme-upsert-category-workflow.yml
  title: ReadMe Upsert A Category
  type: Arazzo
  url: arazzo/readme-upsert-category-workflow.yml
- group: design
  href: https://artifacts.apis.io/readme/arazzo/readme-upsert-changelog-post-workflow.yml
  title: ReadMe Upsert A Changelog Post
  type: Arazzo
  url: arazzo/readme-upsert-changelog-post-workflow.yml
- group: design
  href: https://artifacts.apis.io/readme/arazzo/readme-upsert-custom-page-workflow.yml
  title: ReadMe Upsert A Custom Page
  type: Arazzo
  url: arazzo/readme-upsert-custom-page-workflow.yml
- group: design
  href: https://artifacts.apis.io/readme/arazzo/readme-upsert-guide-workflow.yml
  title: ReadMe Upsert A Guide Page
  type: Arazzo
  url: arazzo/readme-upsert-guide-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://readme.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.readme.com/main/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.readme.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.readme.com/main/reference/intro-to-the-readme-api
- group: commercial
  title: ''
  type: Pricing
  url: https://readme.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://dash.readme.com/signup
- group: start
  title: ''
  type: Login
  url: https://dash.readme.com/login
- group: company
  title: ''
  type: Blog
  url: https://readme.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.readme.com/main/changelog
- group: company
  title: ''
  type: About
  url: https://readme.com/about
- group: operate
  title: ''
  type: StatusPage
  url: https://www.readmestatus.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://readme.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://readme.com/privacy
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/readmeio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/readme
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.readme.com/llms.txt
- group: build
  title: ''
  type: CLI
  url: https://github.com/readmeio/rdme
- group: build
  title: ''
  type: SDKs
  url: https://github.com/readmeio/metrics-sdks
- group: build
  title: ''
  type: Tools
  url: https://github.com/readmeio/oas
- group: build
  title: ''
  type: Tools
  url: https://github.com/readmeio/api
- group: build
  title: ''
  type: Tools
  url: https://github.com/readmeio/markdown
- group: build
  title: ''
  type: GitHubAction
  url: https://github.com/readmeio/rdme
- group: other
  title: ''
  type: Marketplace
  url: https://github.com/readmeio/marketplace
- group: commercial
  href: https://artifacts.apis.io/readme/plans/readme-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/readme-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/readme/rate-limits/readme-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/readme-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/readme/finops/readme-finops.yml
  title: ''
  type: FinOps
  url: finops/readme-finops.yml
- group: design
  href: https://artifacts.apis.io/readme/vocabulary/readme-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/readme-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/readme/json-ld/readme-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/readme-context.jsonld
- group: design
  href: https://artifacts.apis.io/readme/rules/readme-rules.yml
  title: ''
  type: SpectralRules
  url: rules/readme-rules.yml
- group: commercial
  href: https://artifacts.apis.io/readme/terms/readme-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/readme-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/readme/privacy/readme-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/readme-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/readme/compliance/readme-compliance.yml
  title: ''
  type: Attestations
  url: compliance/readme-compliance.yml
- group: other
  href: https://artifacts.apis.io/readme/eligibility/readme-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/readme-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/readme/data-license/readme-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/readme-data-license.yml
created: '2025-01-08'
description: ReadMe is a developer hub platform that helps companies design, document, and operate their APIs. The platform combines hosted API reference (OpenAPI-driven), guides and changelog, bi-directional Git sync (GitHub and GitLab), interactive API explorer, Try-It console, Developer Dashboard with real-time API logs, and a deep layer of AI tooling — including the ReadMe Agent for multi-page editing, Inline AI rewrites, the AI Linter for style-guide enforcement, Docs Audit, GitHub AI Writer for PR-triggered doc updates, Ask AI for end users, and Model Context Protocol (MCP) servers for both ReadMe itself and each customer project so AI tools can search, read, update docs, and call APIs.
examples:
- key_count: 2
  name: ReadMe Create Changelog Example
  slug: readme-create-changelog-example
- key_count: 2
  name: ReadMe Create Guide Example
  slug: readme-create-guide-example
- key_count: 2
  name: ReadMe List Apis Example
  slug: readme-list-apis-example
- key_count: 2
  name: ReadMe Metrics Request Example
  slug: readme-metrics-request-example
- key_count: 2
  name: ReadMe Search Example
  slug: readme-search-example
finops:
- has_sources: true
  method: derived
  name: ReadMe Finops
  primary_unit: add-on
  service_category: ''
  slug: readme-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/readme.png
json_schemas:
- name: ReadMe API Definition
  property_count: 9
  slug: readme-api-definition
- name: ReadMe Branch
  property_count: 8
  slug: readme-branch
- name: ReadMe Changelog Post
  property_count: 8
  slug: readme-changelog
- name: ReadMe Guide
  property_count: 11
  slug: readme-guide
- name: ReadMe Metrics Request Log
  property_count: 6
  slug: readme-metrics-request
json_structures:
- name: ReadMe Developer Hub Structure
  property_count: 0
  slug: readme-developer-hub-structure
jsonld:
- class_count: 35
  name: Readme Context
  property_count: 0
  slug: readme-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.readme.com over HTTP; 11 tools listed.
  name: ReadMe MCP Server
  slug: readme
modified: '2026-05-30'
name: ReadMe
nav: Providers
network: true
overview: 'ReadMe publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Personalized Docs Webhook, Analytics API, API Keys API, and 11 more. Tagged areas include Documentation, Developer Hub, API Reference, Portal, and Analytics.


  The ReadMe catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  ReadMe''s developer surface includes CLI, support, authentication, developer portal, getting-started guide, documentation, API reference, and 67 more developer resources.'
plans:
- name: ReadMe Plans Pricing
  plan_count: 5
  slug: readme-plans-pricing
- name: ReadMe Price Estimates
  plan_count: 0
  slug: readme-price-estimates
random_paper: 22
rate_limits:
- limit_count: 2
  name: ReadMe Rate Limits
  slug: readme-rate-limits
rules:
- authorship: generated
  effective_rule_count: 30
  extends:
  - spectral:asyncapi
  name: ReadMe — asyncapi rules
  rule_count: 3
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 1
  slug: readme-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: ReadMe — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: readme-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: ReadMe API Rules
  rule_count: 9
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 4
  slug: readme-rules
score:
  band: exemplar
  composite: 69.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 68.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.71
  coverage:
    artifact_dirs: 48
    catalog_earned: 71.4
    catalog_earned_first_party: 12.0
    catalog_gap: 43.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 31.8
    contract_quality: 65.1
    developer_ergonomics: 75.0
    discoverability: 76.7
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 69.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/readme/readme-2026-06-20T192737.png
security:
- kind: authentication
  name: ReadMe Authentication
  slug: readme-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: ReadMe Domain Security
  slug: readme-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: readme-branch-create-and-retrieve
  slug: readme-branch-create-and-retrieve
  url: https://artifacts.apis.io/readme/skills/readme-branch-create-and-retrieve.md
- name: readme-custom-pages-crud
  slug: readme-custom-pages-crud
  url: https://artifacts.apis.io/readme/skills/readme-custom-pages-crud.md
- name: readme-guide-crud
  slug: readme-guide-crud
  url: https://artifacts.apis.io/readme/skills/readme-guide-crud.md
- name: readme-manage-recipe
  slug: readme-manage-recipe
  url: https://artifacts.apis.io/readme/skills/readme-manage-recipe.md
slug: readme
tags:
- Documentation
- Developer Hub
- API Reference
- Portal
- Analytics
- Artificial Intelligence
- MCP
- Bi-Directional Sync
- API Documentation
- Developer Portal
- OpenAPI
website: https://www.readme.com/
---
