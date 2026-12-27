---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 278
  human_in_the_loop: 2
  name: OpenClips.AI Agentic Access
  operation_count: 455
  slug: openclips-ai-agentic-access
  summary_line: 455 operations · 278 acting · 2 human-in-the-loop
api_count: 2
apis:
- description: Hosted remote Model Context Protocol server that brings OpenClips video, image, audio and ad generation tools into ChatGPT, Claude, Cursor, Claude Code and Codex. Clients sign in through browser OAuth
  name: OpenClips Hosted MCP
  slug: openclips-hosted-mcp
- description: 'Zero-auth, read-only public MCP server over Streamable HTTP for searching OpenClips developer docs, listing live models, reading credit pricing and fetching per-model OpenAPI 3.1 schemas. GET returns '
  name: OpenClips Public Docs MCP
  slug: openclips-docs-mcp
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Agent Billing API from OpenClips.AI, for agent billing.
  name: OpenClips.AI Agent Billing API
  slug: openclips-ai-agent-billing-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Agent Lessons API from OpenClips.AI, for agent lessons.
  name: OpenClips.AI Agent Lessons API
  slug: openclips-ai-agent-lessons-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Agent Video Formats API from OpenClips.AI, for agent video formats.
  name: OpenClips.AI Agent Video Formats API
  slug: openclips-ai-agent-video-formats-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The AI Config API from OpenClips.AI, for ai config.
  name: OpenClips.AI AI Config API
  slug: openclips-ai-ai-config-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Assist API from OpenClips.AI, for assist.
  name: OpenClips.AI Assist API
  slug: openclips-ai-assist-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Avatars API from OpenClips.AI, for avatars.
  name: OpenClips.AI Avatars API
  slug: openclips-ai-avatars-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Brand Kits API from OpenClips.AI, for brand kits.
  name: OpenClips.AI Brand Kits API
  slug: openclips-ai-brand-kits-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Canvas API from OpenClips.AI, for canvas.
  name: OpenClips.AI Canvas API
  slug: openclips-ai-canvas-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Catalog API from OpenClips.AI, for catalog.
  name: OpenClips.AI Catalog API
  slug: openclips-ai-catalog-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Chat Messages API from OpenClips.AI, for chat messages.
  name: OpenClips.AI Chat Messages API
  slug: openclips-ai-chat-messages-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Chat Sessions API from OpenClips.AI, for chat sessions.
  name: OpenClips.AI Chat Sessions API
  slug: openclips-ai-chat-sessions-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Coinis AI API from OpenClips.AI, for coinis ai.
  name: OpenClips.AI Coinis AI API
  slug: openclips-ai-coinis-ai-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Community Workflows API from OpenClips.AI, for community workflows.
  name: OpenClips.AI Community Workflows API
  slug: openclips-ai-community-workflows-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Creative Tags API from OpenClips.AI, for creative tags.
  name: OpenClips.AI Creative Tags API
  slug: openclips-ai-creative-tags-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Creator Program API from OpenClips.AI, for creator program.
  name: OpenClips.AI Creator Program API
  slug: openclips-ai-creator-program-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Design comments API from OpenClips.AI, for design comments.
  name: OpenClips.AI Design comments API
  slug: openclips-ai-design-comments-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Designs API from OpenClips.AI, for designs.
  name: OpenClips.AI Designs API
  slug: openclips-ai-designs-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Designs - Brand kit pages API from OpenClips.AI, for designs - brand kit pages.
  name: OpenClips.AI Designs - Brand kit pages API
  slug: openclips-ai-designs-brand-kit-pages-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Designs - Exports API from OpenClips.AI, for designs - exports.
  name: OpenClips.AI Designs - Exports API
  slug: openclips-ai-designs-exports-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Elements API from OpenClips.AI, for elements.
  name: OpenClips.AI Elements API
  slug: openclips-ai-elements-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Environments API from OpenClips.AI, for environments.
  name: OpenClips.AI Environments API
  slug: openclips-ai-environments-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Finance API from OpenClips.AI, for finance.
  name: OpenClips.AI Finance API
  slug: openclips-ai-finance-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Generated Creative Folders API from OpenClips.AI, for generated creative folders.
  name: OpenClips.AI Generated Creative Folders API
  slug: openclips-ai-generated-creative-folders-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Generated Creatives API from OpenClips.AI, for generated creatives.
  name: OpenClips.AI Generated Creatives API
  slug: openclips-ai-generated-creatives-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Generated Creatives - Feedback API from OpenClips.AI, for generated creatives - feedback.
  name: OpenClips.AI Generated Creatives - Feedback API
  slug: openclips-ai-generated-creatives-feedback-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Generated Creatives - Generate API from OpenClips.AI, for generated creatives - generate.
  name: OpenClips.AI Generated Creatives - Generate API
  slug: openclips-ai-generated-creatives-generate-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Generated Creatives - Reports API from OpenClips.AI, for generated creatives - reports.
  name: OpenClips.AI Generated Creatives - Reports API
  slug: openclips-ai-generated-creatives-reports-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Generated Creatives - Uploads API from OpenClips.AI, for generated creatives - uploads.
  name: OpenClips.AI Generated Creatives - Uploads API
  slug: openclips-ai-generated-creatives-uploads-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Image Agent API from OpenClips.AI, for image agent.
  name: OpenClips.AI Image Agent API
  slug: openclips-ai-image-agent-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Languages API from OpenClips.AI, for languages.
  name: OpenClips.AI Languages API
  slug: openclips-ai-languages-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Media - Resize API from OpenClips.AI, for media - resize.
  name: OpenClips.AI Media - Resize API
  slug: openclips-ai-media-resize-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Media tools API from OpenClips.AI, for media tools.
  name: OpenClips.AI Media tools API
  slug: openclips-ai-media-tools-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Model Registry API from OpenClips.AI, for model registry.
  name: OpenClips.AI Model Registry API
  slug: openclips-ai-model-registry-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Notifications API from OpenClips.AI, for notifications.
  name: OpenClips.AI Notifications API
  slug: openclips-ai-notifications-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Promotions API from OpenClips.AI, for promotions.
  name: OpenClips.AI Promotions API
  slug: openclips-ai-promotions-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Referral API from OpenClips.AI, for referral.
  name: OpenClips.AI Referral API
  slug: openclips-ai-referral-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Shop outfit API from OpenClips.AI, for shop outfit.
  name: OpenClips.AI Shop outfit API
  slug: openclips-ai-shop-outfit-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Status API from OpenClips.AI, for status.
  name: OpenClips.AI Status API
  slug: openclips-ai-status-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Stock outfits API from OpenClips.AI, for stock outfits.
  name: OpenClips.AI Stock outfits API
  slug: openclips-ai-stock-outfits-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Studio API from OpenClips.AI, for studio.
  name: OpenClips.AI Studio API
  slug: openclips-ai-studio-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Studio turns API from OpenClips.AI, for studio turns.
  name: OpenClips.AI Studio turns API
  slug: openclips-ai-studio-turns-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Styles API from OpenClips.AI, for styles.
  name: OpenClips.AI Styles API
  slug: openclips-ai-styles-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Take check API from OpenClips.AI, for take check.
  name: OpenClips.AI Take check API
  slug: openclips-ai-take-check-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The User Auth API from OpenClips.AI, for user auth.
  name: OpenClips.AI User Auth API
  slug: openclips-ai-user-auth-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The User Memories API from OpenClips.AI, for user memories.
  name: OpenClips.AI User Memories API
  slug: openclips-ai-user-memories-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Users API from OpenClips.AI, for users.
  name: OpenClips.AI Users API
  slug: openclips-ai-users-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Video Agent API from OpenClips.AI, for video agent.
  name: OpenClips.AI Video Agent API
  slug: openclips-ai-video-agent-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Voices API from OpenClips.AI, for voices.
  name: OpenClips.AI Voices API
  slug: openclips-ai-voices-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Watermarks API from OpenClips.AI, for watermarks.
  name: OpenClips.AI Watermarks API
  slug: openclips-ai-watermarks-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Workflow Runs API from OpenClips.AI, for workflow runs.
  name: OpenClips.AI Workflow Runs API
  slug: openclips-ai-workflow-runs-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Workspace Pricing API from OpenClips.AI, for workspace pricing.
  name: OpenClips.AI Workspace Pricing API
  slug: openclips-ai-workspace-pricing-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Workspace Skills API from OpenClips.AI, for workspace skills.
  name: OpenClips.AI Workspace Skills API
  slug: openclips-ai-workspace-skills-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Workspace Tokens API from OpenClips.AI, for workspace tokens.
  name: OpenClips.AI Workspace Tokens API
  slug: openclips-ai-workspace-tokens-api
- baseURL: https://api.openclips.ai
  baseurl_source: declared
  description: The Workspaces API from OpenClips.AI, for workspaces.
  name: OpenClips.AI Workspaces API
  slug: openclips-ai-workspaces-api
artifact_total: 76
common:
- group: agent
  href: https://artifacts.apis.io/openclips-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/openclips-ai/agentic-access/openclips-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openclips-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/openclips-ai/rate-limits/openclips-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openclips-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/openclips-ai/plans/openclips-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openclips-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/openclips-ai/rules/openclips-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/openclips-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/openclips-ai/json-ld/openclips-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/openclips-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/openclips-ai/vocabulary/openclips-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openclips-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/openclips-ai/data-model/openclips-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openclips-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/openclips-ai/cli/openclips-ai-cli.yml
  title: ''
  type: CLI
  url: cli/openclips-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/openclips-ai/changelog/openclips-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/openclips-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/openclips-ai/conventions/openclips-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/openclips-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/openclips-ai/conventions/openclips-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/openclips-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/openclips-ai/scopes/openclips-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/openclips-ai-scopes.yml
- group: operate
  href: https://artifacts.apis.io/openclips-ai/lifecycle/openclips-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/openclips-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/openclips-ai/lifecycle/openclips-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/openclips-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/openclips-ai/errors/openclips-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/openclips-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/openclips-ai/errors/openclips-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openclips-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openclips-ai/conformance/openclips-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openclips-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openclips-ai/llms/openclips-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openclips-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/openclips-ai/mcp/openclips-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/openclips-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/openclips-ai/mcp/openclips-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/openclips-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/openclips-ai/well-known/openclips-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openclips-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/openclips-ai/hosts/openclips-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/openclips-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/openclips-ai/integrations/openclips-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/openclips-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/openclips-ai/vendors/openclips-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/openclips-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/openclips-ai/packages/openclips-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/openclips-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/openclips-ai/packages/openclips-ai-packages.yml
  title: ''
  type: Packages
  url: packages/openclips-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/openclips-ai/authentication/openclips-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openclips-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/openclips-ai/security/openclips-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openclips-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openclips.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://openclips.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.openclips.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://openclips.ai/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://openclips.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://openclips.ai/whats-new
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/openclips
- group: commercial
  title: ''
  type: Pricing
  url: https://openclips.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openclips.ai/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openclips.ai/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://openclips.ai/help
- group: operate
  title: ''
  type: StatusPage
  url: https://openclips.ai/status
- group: start
  title: ''
  type: Login
  url: https://openclips.ai/login
- group: other
  title: ''
  type: AITransparency
  url: https://openclips.ai/llms.txt
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://openclips.ai/legal/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://openclips.ai/legal/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://openclips.ai/legal/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://openclips.ai/legal/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://openclips.ai/legal/privacy
created: '2026-12-24'
description: OpenClips.AI is an AI video, image and ad studio. Its Marketing Studio turns a product link into finished video and image ads from ready-made templates, and a multi-model catalog (Seedance, Kling, Veo, Nano Banana and others) runs on the web, through a REST API, in a local CLI and over a hosted Model Context Protocol server. Every render is quoted in credits before it starts with preview_cost, jobs run asynchronously and are polled by actionStatus, and failed renders refund automatically. The REST API authenticates with a personal X-Auth-Token key and spends top-up credits; Hosted MCP signs in with OAuth 2.1; a zero-auth public docs MCP serves docs, model rosters, pricing and per-model OpenAPI contracts.
image: https://media.openclips.ai/site/og/home-691a931b.jpg
json_schemas:
- name: ClipsSubmitRequest
  property_count: 35
  slug: openclips-ai-clips-submit-request
- name: CommunityWorkflowResponseSchema
  property_count: 33
  slug: openclips-ai-community-workflow-response-schema
- name: CommunityWorkflowWorkspaceResponseSchema
  property_count: 37
  slug: openclips-ai-community-workflow-workspace-response-schema
- name: GeneratedCreativeResponseSchema
  property_count: 62
  slug: openclips-ai-generated-creative-response-schema
- name: TvcV1Request
  property_count: 24
  slug: openclips-ai-tvc-v1-request
- name: UgcV1Request
  property_count: 32
  slug: openclips-ai-ugc-v1-request
jsonld:
- class_count: 120
  name: Openclips Ai Context
  property_count: 317
  slug: openclips-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.openclips.ai requiring OAuth; 46 tools listed.
  name: OpenClips MCP
  slug: openclips-mcp
modified: '2026-12-24'
name: OpenClips.AI
nav: Providers
network: true
overview: 'OpenClips.AI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 56 APIs, including Agent Billing API, Agent Lessons API, Agent Video Formats API, and 53 more. Tagged areas include Company, Artificial Intelligence, Video Generation, Image Generation, and Advertising.


  The OpenClips.AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OpenClips.AI''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 41 more developer resources.'
plans:
- name: OpenClips.AI Plans Pricing
  plan_count: 19
  slug: openclips-ai-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 5
  name: OpenClips.AI Rate Limits
  slug: openclips-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: OpenClips.AI API Rules
  rule_count: 56
  severity_counts:
    error: 33
    hint: 0
    info: 2
    warn: 21
  slug: openclips-ai-rules
scopes:
- name: OpenClips.AI Scopes
  scope_count: 1
  slug: openclips-ai-scopes
  summary_line: 1 scope
score:
  band: exemplar
  composite: 76.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.64
      facet: regulatory
      mean: 17.9
      score: 48.8
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 66.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 76.78
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 77.9
    developer_ergonomics: 79.1
    discoverability: 75.0
    operational_transparency: 69.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 54
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 48.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 61.1
security:
- kind: authentication
  name: OpenClips.AI Authentication
  slug: openclips-ai-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: OpenClips.AI Domain Security
  slug: openclips-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: openclips
  slug: openclips-ai-openclips
  url: https://artifacts.apis.io/openclips-ai/skills/openclips-ai-openclips.md
- name: openclips-setup
  slug: openclips-ai-setup
  url: https://artifacts.apis.io/openclips-ai/skills/openclips-ai-setup.md
- name: openclips-verdict
  slug: openclips-ai-verdict
  url: https://artifacts.apis.io/openclips-ai/skills/openclips-ai-verdict.md
- name: openclips-video-review
  slug: openclips-ai-video-review
  url: https://artifacts.apis.io/openclips-ai/skills/openclips-ai-video-review.md
- name: openclips-viral-clone
  slug: openclips-ai-viral-clone
  url: https://artifacts.apis.io/openclips-ai/skills/openclips-ai-viral-clone.md
slug: openclips-ai
tags:
- Company
- Artificial Intelligence
- Video Generation
- Image Generation
- Advertising
- Generative AI
- MCP
- Marketing
website: https://openclips.ai/
---
