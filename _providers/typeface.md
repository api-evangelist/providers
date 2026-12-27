---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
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
    pagination_ratio: na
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
  score: 49.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 35
  human_in_the_loop: 0
  name: Typeface Agentic Access
  operation_count: 64
  slug: typeface-agentic-access
  summary_line: 64 operations · 35 acting
api_count: 4
apis:
- baseURL: https://api-us.typeface.ai
  baseurl_source: declared
  description: The Audiences API from Typeface — 3 operation(s) for audiences.
  name: Typeface Audiences API
  phrasing_intents:
  - id: queryAudienceCatalogsInAccount
    intent: List audience libraries in a team
    question: Which audience libraries exist in my team?
  - id: queryAudiencesInAccount
    intent: List audience segments in a catalog
    question: What audience segments are in a given audience catalog?
  - id: createAudienceInAccount
    intent: Create an audience segment
    question: How do I create a new audience segment in an audience catalog?
  - id: manageAudienceInAccount
    intent: Update an audience segment
    question: How do I change the age range or gender of an existing audience?
  - id: deleteAudienceInAccount
    intent: Delete an audience segment
    question: How do I delete an audience segment I no longer need?
  phrasing_ops: 5
  slug: typeface-audiences-api
- baseURL: https://api-us.typeface.ai
  baseurl_source: declared
  description: The Authentication API from Typeface — 3 operation(s) for authentication.
  name: Typeface Authentication API
  phrasing_intents:
  - id: postOauth2Token
    intent: Get an access token for the API
    question: How do I get an access token to call the Typeface AI APIs?
  - id: registerApplication
    intent: Register a new application
    question: How do I register a new application to use the API?
  - id: rotateApplicationSecret
    intent: Rotate an application's secret key
    question: How do I rotate an application's secret key?
  phrasing_ops: 3
  slug: typeface-authentication-api
- baseURL: https://api-us.typeface.ai
  baseurl_source: declared
  description: The Basic Services API from Typeface — 1 operation(s) for basic services.
  name: Typeface Basic Services API
  phrasing_intents:
  - id: getDocumentPdf
    intent: Get a document's content as a PDF
    question: How do I download a document as a PDF?
  phrasing_ops: 1
  slug: typeface-basic-services-api
- baseURL: https://api-us.typeface.ai
  baseurl_source: declared
  description: The Brand Kits API from Typeface — 6 operation(s) for brand kits.
  name: Typeface Brand Kits API
  phrasing_intents:
  - id: queryBrandsInAccount
    intent: List brand kits in a team
    question: Which brand kits exist in my team?
  - id: createBrandKitInAccount
    intent: Create a brand kit
    question: How do I create a new brand kit for my team?
  - id: deleteBrandKitInAccount
    intent: Delete a brand kit
    question: How do I delete a brand kit from my team?
  - id: getStyleinBrandkit
    intent: Get styles in a brand kit
    question: What image, text or logo styles exist in a brand kit?
  - id: createStyleinBrandkit
    intent: Add a style to a brand kit
    question: How do I add a text style to a brand kit?
  - id: uploadImageInBrandKitStyle
    intent: Upload an image into a brand kit style
    question: How do I add a logo image into an image-style brand kit?
  - id: trainBrandKitImagestyle
    intent: Train a brand kit image style
    question: How do I train a brand kit image style before using it?
  phrasing_ops: 7
  slug: typeface-brand-kits-api
- baseURL: https://api-us.typeface.ai
  baseurl_source: declared
  description: The Content Generation API from Typeface — 3 operation(s) for content generation.
  name: Typeface Content Generation API
  phrasing_intents:
  - id: postBatchServiceAccountsByAccountIdProjectsByProjectIdGenerate
    intent: Generate content for a project
    question: Can I send several templates into one project for content generation?
  - id: getBatchServiceAccountsByAccountIdProjectsByProjectIdBatchJobsByMonitorId
    intent: Check a batch generation job
    question: Has my batch generation job finished yet?
  - id: getReadOnlyDocument
    intent: Get generated content
    question: How do I read the text or image a generation produced?
  phrasing_ops: 3
  slug: typeface-content-generation-api
- baseURL: https://api-us.typeface.ai
  baseurl_source: declared
  description: The Content Service API from Typeface — 3 operation(s) for content service.
  name: Typeface Content Service API
  phrasing_intents:
  - id: getDocumentAssignees
    intent: List who a document is assigned to
    question: Who is assigned to review a particular document?
  - id: updateDocumentAssignees
    intent: Add or remove assignees on a document
    question: How do I assign a document to someone new?
  - id: addDocumentWorkflow
    intent: Attach a workflow to a document
    question: How do I put a content workflow on a document?
  - id: updateDocumentWorkflowStatusCopy
    intent: Change a document's workflow and status
    question: How do I move a document to a different workflow and status?
  - id: createDocument
    intent: Create a document with a workflow
    question: How do I create a new document and attach a workflow to it?
  phrasing_ops: 5
  slug: typeface-content-service-api
- baseURL: https://api-us.typeface.ai
  baseurl_source: declared
  description: The Digital Assets API from Typeface — 7 operation(s) for digital assets.
  name: Typeface Digital Assets API
  phrasing_intents:
  - id: queryAssetsInProject
    intent: List assets in a project
    question: What assets are in one of my projects?
  - id: createAssetInProject
    intent: Add an asset to a project
    question: How do I upload a file into a project?
  - id: getAssetInProject
    intent: Get an asset in a project
    question: What are the details of one asset in a project?
  - id: updateAssetInProject
    intent: Update an asset in a project
    question: How do I rename an asset already in a project?
  - id: deleteAssetInProject
    intent: Delete an asset from a project
    question: How do I remove an asset from a project?
  - id: getMetadataOfProjectAssets
    intent: Get metadata of a project asset
    question: What tags are on an asset in a project?
  - id: patchMetadataOfProjectAssets
    intent: Patch metadata of a project asset
    question: How do I add a tag to an asset in a project?
  - id: queryAssetsInAssetCatalog
    intent: List assets in an asset catalog
    question: What assets are in an asset catalog?
  phrasing_ops: 15
  slug: typeface-digital-assets-api
- baseURL: https://api-us.typeface.ai
  baseurl_source: declared
  description: The Discovery API from Typeface — 2 operation(s) for discovery.
  name: Typeface Discovery API
  phrasing_intents:
  - id: discoverIdentity
    intent: List teams the app can access
    question: Which teams does my app have access to?
  - id: queryAccountsInOrg
    intent: List teams in an organization
    question: What teams exist in my organization?
  phrasing_ops: 2
  slug: typeface-discovery-api
- baseURL: https://api-us.typeface.ai
  baseurl_source: declared
  description: The Feeds API from Typeface — 4 operation(s) for feeds.
  name: Typeface Feeds API
  phrasing_intents:
  - id: queryFeedItems
    intent: List feed items in a feed
    question: What items are in a feed for a project?
  - id: generateFeedItemsInFeed
    intent: Generate an item in a feed
    question: Can I generate a feed item on demand?
  - id: patchFeed
    intent: Update a feed
    question: Can I change a feed's settings?
  - id: getFeedItem
    intent: Get a feed item
    question: What is in a specific feed item?
  - id: discardFeedItem
    intent: Delete a feed item
    question: Can I delete a feed item?
  phrasing_ops: 5
  slug: typeface-feeds-api
- baseURL: https://api-us.typeface.ai
  baseurl_source: declared
  description: The Profile Service API from Typeface — 2 operation(s) for profile service.
  name: Typeface Profile Service API
  phrasing_intents:
  - id: getWorkflows
    intent: List workflows for an account
    question: What workflows are configured for my account?
  - id: getWorkflowsSteps
    intent: List the steps of a workflow
    question: What steps and statuses make up a workflow?
  phrasing_ops: 2
  slug: typeface-profile-service-api
- baseURL: https://api-us.typeface.ai
  baseurl_source: declared
  description: The Projects API from Typeface — 4 operation(s) for projects.
  name: Typeface Projects API
  phrasing_intents:
  - id: queryProjectsInAccount_1
    intent: List projects in a team
    question: Which projects exist in a team workspace?
  - id: createProjectInAccount
    intent: Create a project in a team
    question: How do I create a new project for a team?
  - id: getProjectInAccount
    intent: Get a project in a team
    question: What are the details of one project in a team?
  - id: updateProjectInAccount
    intent: Rename a project in a team
    question: Can I rename an existing project in a team workspace?
  - id: deleteProjectInAccount
    intent: Delete a project in a team
    question: How do I delete a project from a team workspace?
  - id: queryLayoutManifestsInProject
    intent: List layout manifests in a project
    question: Which layout manifests exist in a project?
  - id: getLayoutManifestsInProject
    intent: Get one layout manifest in a project
    question: What does a specific layout manifest in a project contain?
  phrasing_ops: 7
  slug: typeface-projects-api
- baseURL: https://api-us.typeface.ai
  baseurl_source: declared
  description: The Provisioning API from Typeface — 2 operation(s) for provisioning.
  name: Typeface Provisioning API
  phrasing_intents:
  - id: createAccount
    intent: Create a team account
    question: How do I create a new team account in Typeface?
  - id: deleteAccountById
    intent: Delete a team account
    question: How do I delete a team account?
  phrasing_ops: 2
  slug: typeface-provisioning-api
- baseURL: https://api-us.typeface.ai
  baseurl_source: declared
  description: The Provisioning Service API from Typeface — 1 operation(s) for provisioning service.
  name: Typeface Provisioning Service API
  phrasing_intents:
  - id: getUsers
    intent: List users on an account
    question: Which users are provisioned on a given account?
  phrasing_ops: 1
  slug: typeface-provisioning-service-api
- baseURL: https://api-us.typeface.ai
  baseurl_source: declared
  description: The Search Service API from Typeface — 1 operation(s) for search service.
  name: Typeface Search Service API
  phrasing_intents:
  - id: searchDocuments
    intent: Search documents in a project
    question: How do I find documents in a project assigned to a particular person?
  phrasing_ops: 1
  slug: typeface-search-service-api
- baseURL: https://api-us.typeface.ai
  baseurl_source: declared
  description: The Tag Library API from Typeface — 3 operation(s) for tag library.
  name: Typeface Tag Library API
  phrasing_intents:
  - id: createTags
    intent: Create tags in bulk
    question: How do I create several tags in one request?
  - id: searchTags
    intent: Search an account's tag taxonomy
    question: How do I find tags by name or display name?
  - id: getTag
    intent: Get a tag by ID
    question: What is the name, display name and status of a tag?
  - id: patchTag
    intent: Rename, deactivate or approve a tag
    question: Can I rename a tag or change its status?
  - id: deleteTag
    intent: Delete a tag and its children
    question: How do I delete a tag and everything under it?
  phrasing_ops: 5
  slug: typeface-tag-library-api
artifact_total: 46
asyncapis:
- description: ''
  name: Typeface Webhooks
  slug: typeface-webhooks
collections:
- collection_type: open
  name: Typeface Audiences API
  slug: open-typeface-audiences-api
- collection_type: open
  name: Typeface Audiences Authentication API
  slug: open-typeface-authentication-api
- collection_type: open
  name: Typeface Audiences Basic Services API
  slug: open-typeface-basic-services-api
- collection_type: open
  name: Typeface Audiences Brand Kits API
  slug: open-typeface-brand-kits-api
- collection_type: open
  name: Typeface Audiences Content Generation API
  slug: open-typeface-content-generation-api
- collection_type: open
  name: Typeface Audiences Content Service API
  slug: open-typeface-content-service-api
- collection_type: open
  name: Typeface Audiences Digital Assets API
  slug: open-typeface-digital-assets-api
- collection_type: open
  name: Typeface Audiences Discovery API
  slug: open-typeface-discovery-api
- collection_type: open
  name: Typeface Audiences Feeds API
  slug: open-typeface-feeds-api
- collection_type: open
  name: Typeface Audiences Profile Service API
  slug: open-typeface-profile-service-api
- collection_type: open
  name: Typeface Audiences Projects API
  slug: open-typeface-projects-api
- collection_type: open
  name: Typeface Audiences Provisioning API
  slug: open-typeface-provisioning-api
- collection_type: open
  name: Typeface Audiences Provisioning Service API
  slug: open-typeface-provisioning-service-api
- collection_type: open
  name: Typeface Audiences Search Service API
  slug: open-typeface-search-service-api
- collection_type: open
  name: Typeface Audiences Tag Library API
  slug: open-typeface-tag-library-api
common:
- group: other
  href: https://artifacts.apis.io/typeface/capabilities/typeface-capability-edges.yml
  title: Typeface Business Capability Map
  type: CapabilityMap
  url: capabilities/typeface-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/typeface/overlays/typeface-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/typeface-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.typeface.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.typeface.ai
- group: docs
  title: ''
  type: Documentation
  url: https://developers.typeface.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developers.typeface.ai/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.typeface.ai/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/typeface/authentication/typeface-authentication.yml
  title: ''
  type: Authentication
  url: authentication/typeface-authentication.yml
- group: auth
  href: https://artifacts.apis.io/typeface/scopes/typeface-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/typeface-scopes.yml
- group: agent
  href: https://artifacts.apis.io/typeface/mcp/typeface-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/typeface-mcp.yml
- group: build
  href: https://artifacts.apis.io/typeface/mcp/typeface-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/typeface-tool-crosswalk.yml
- group: operate
  href: https://artifacts.apis.io/typeface/rate-limits/typeface-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/typeface-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/typeface/plans/typeface-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/typeface-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/typeface/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/typeface/agentic-access/typeface-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/typeface-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/typeface/asyncapi/typeface-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/typeface-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/typeface/well-known/typeface-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/typeface-well-known.yml
- group: agent
  href: https://artifacts.apis.io/typeface/llms/typeface-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/typeface-llms.txt
- group: build
  href: https://artifacts.apis.io/typeface/packages/typeface-packages.yml
  title: ''
  type: Packages
  url: packages/typeface-packages.yml
- group: build
  href: https://artifacts.apis.io/typeface/packages/typeface-packages.yml
  title: ''
  type: SDKs
  url: packages/typeface-packages.yml
- group: design
  href: https://artifacts.apis.io/typeface/components/typeface-components.yml
  title: ''
  type: Components
  url: components/typeface-components.yml
- group: design
  href: https://artifacts.apis.io/typeface/conformance/typeface-conformance.yml
  title: ''
  type: Conformance
  url: conformance/typeface-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.typeface.ai
- group: auth
  href: https://artifacts.apis.io/typeface/security/typeface-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/typeface-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/typeface/security/typeface-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/typeface-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.typeface.ai/security-and-governance
- group: auth
  href: https://artifacts.apis.io/typeface/security/typeface-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/typeface-domain-security.yml
- group: design
  href: https://artifacts.apis.io/typeface/errors/typeface-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/typeface-problem-types.yml
- group: design
  href: https://artifacts.apis.io/typeface/lifecycle/typeface-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/typeface-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.typeface.ai
- group: design
  href: https://artifacts.apis.io/typeface/conventions/typeface-conventions.yml
  title: ''
  type: Conventions
  url: conventions/typeface-conventions.yml
- group: design
  href: https://artifacts.apis.io/typeface/data-model/typeface-data-model.yml
  title: ''
  type: DataModel
  url: data-model/typeface-data-model.yml
- group: company
  title: ''
  type: Blog
  url: https://www.typeface.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://support.typeface.ai
- group: start
  title: ''
  type: Login
  url: https://app.typeface.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.typeface.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.typeface.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/typeface/terms/typeface-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/typeface-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/typeface/privacy/typeface-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/typeface-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/typeface/compliance/typeface-compliance.yml
  title: ''
  type: Attestations
  url: compliance/typeface-compliance.yml
- group: other
  href: https://artifacts.apis.io/typeface/eligibility/typeface-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/typeface-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/typeface/ai-preferences/typeface-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/typeface-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/typeface/data-license/typeface-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/typeface-data-license.yml
created: '2026-07-17'
description: Typeface is an enterprise marketing AI platform that orchestrates AI agents, brand intelligence, and workflows to create personalized, on-brand campaigns at scale. Its developer platform exposes REST APIs (bearer JWT via application credentials) for identity discovery, teams, projects, brand kits, audiences, layouts, assets, tags, content workflows, document search, and asynchronous batch content generation, plus outbound/inbound webhooks, a hosted MCP server with OAuth 2.1, an A2A agent surface, SCIM 2.0 provisioning, and 30+ marketing-stack connectors.
finops:
- has_sources: true
  method: derived
  name: Typeface Finops
  primary_unit: ''
  service_category: ''
  slug: typeface-finops
  template: true
image: https://images.ctfassets.net/x690ow8339ug/g36Rl9hYe43Kx6buA0HBv/752c90259d7655c7accbb0ce0697a67e/Agentic-AI.png
layout: provider
mcp_servers:
- description: Remote MCP server at api-us.typeface.ai over HTTP; 23 tools listed.
  name: Typeface MCP Server
  slug: typeface
modified: '2026-08-13'
name: Typeface
nav: Providers
network: true
overview: 'Typeface publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Audiences API, Authentication API, Basic Services API, and 12 more. Tagged areas include Company, Artificial Intelligence, Content Generation, Marketing, and Agents.


  The Typeface catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Typeface''s developer surface includes documentation, API reference, getting-started guide, authentication, engineering blog, support, and 37 more developer resources.'
plans:
- name: Typeface Plans Pricing
  plan_count: 0
  slug: typeface-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 4
  name: Typeface Rate Limits
  slug: typeface-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Typeface API Rules
  rule_count: 50
  severity_counts:
    error: 36
    hint: 0
    info: 3
    warn: 11
  slug: typeface-rules
scopes:
- name: Typeface Scopes
  scope_count: 4
  slug: typeface-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: strong
  composite: 57.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.93
      facet: regulatory
      mean: 17.9
      score: 37.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.89
  coverage:
    artifact_dirs: 41
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 31.8
    contract_quality: 54.0
    developer_ergonomics: 59.9
    discoverability: 80.0
    operational_transparency: 59.5
  previous_composite: 57.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 37.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/typeface/typeface-2026-08-17T082511.png
security:
- kind: authentication
  name: Typeface Authentication
  slug: typeface-authentication
  summary_line: http-bearer/oauth2 · 3 schemes
- kind: domain-security
  name: Typeface Domain Security
  slug: typeface-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Typeface Vulnerability Disclosure
  slug: typeface-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Typeface Trust Center
  slug: typeface-trust-center
  summary_line: SOC 2 Type II, ISO 27001
skill_count: 4
skills:
- name: Run Typeface content approval workflows
  slug: typeface-document-workflow
  url: https://artifacts.apis.io/typeface/skills/typeface-document-workflow.md
- name: Generate on-brand content with Typeface
  slug: typeface-generate-content
  url: https://artifacts.apis.io/typeface/skills/typeface-generate-content.md
- name: Manage Typeface assets and tag taxonomy
  slug: typeface-manage-assets-and-tags
  url: https://artifacts.apis.io/typeface/skills/typeface-manage-assets-and-tags.md
- name: Manage Typeface brand kits and styles
  slug: typeface-manage-brand-kits
  url: https://artifacts.apis.io/typeface/skills/typeface-manage-brand-kits.md
slug: typeface
tags:
- Company
- Artificial Intelligence
- Content Generation
- Marketing
- Agents
- Generative AI
- Brand Management
- Enterprise
website: https://www.typeface.ai
---
