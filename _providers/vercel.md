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
    agent_skills: partial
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
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Vercel Agentic Access
  operation_count: 6
  slug: vercel-agentic-access
  summary_line: 6 operations · 4 acting
api_count: 3
apis:
- description: Vercel is a developer cloud to build and deploy web applications.
  name: Vercel
  slug: vercel
- description: Vercel Webhooks deliver platform events to a subscriber-configured HTTPS endpoint via HTTP POST with a JSON body. Subscriptions are created as Account Webhooks (Team Settings) or through Vercel Integr
  name: Vercel Webhooks
  slug: vercel-webhooks
- baseURL: https://v0.dev/api
  baseurl_source: spec
  description: AI-powered app generation via chat sessions
  name: Vercel Chats API
  phrasing_intents:
  - id: createChat
    intent: Start a chat to generate a web app
    question: How do I generate a full-stack web app from a natural language prompt?
  - id: continueChat
    intent: Continue a chat session
    question: How do I refine an app I already started generating?
  - id: getChat
    intent: Get a chat's generated code
    question: Where can I see the generated code from a chat?
  phrasing_ops: 3
  slug: vercel-chats-api
- baseURL: https://ai-gateway.vercel.sh
  baseurl_source: spec
  description: Text embeddings
  name: Vercel Embeddings API
  phrasing_intents:
  - id: createEmbedding
    intent: Create text embeddings
    question: How do I turn a piece of text into vector embeddings with the AI Gateway?
  phrasing_ops: 1
  slug: vercel-embeddings-api
- baseURL: https://ai-gateway.vercel.sh
  baseurl_source: spec
  conformant_ops: 1
  description: List available AI models
  name: Vercel Models API
  phrasing_intents:
  - id: listModels
    intent: List AI models available through the gateway
    question: Which AI models can I call through the Vercel AI Gateway?
  phrasing_ops: 1
  slug: vercel-models-api
- baseURL: https://api.vercel.com
  baseurl_source: declared
  description: The perimeters API from Vercel, for perimeters.
  name: Vercel Perimeters API
  slug: vercel-perimeters-api
- baseURL: https://ai-gateway.vercel.sh
  baseurl_source: declared
  description: Chat completions (OpenAI-compatible)
  name: Vercel Chat Completions API
  phrasing_intents:
  - id: createChatCompletion
    intent: Generate a chat completion over the AI Gateway
    question: How do I send a chat message to any model through the Vercel AI Gateway?
  phrasing_ops: 1
  slug: vercel-chat-completions-api
- description: 'Spoiler-aware fan answers with sources, watch orders and release status across anime, manga, film and series. Unofficial fan reference. OpenAPI: https://nerdsfandom.vercel.app/api/v1/openapi.json'
  listing_surface: platform-site
  name: NerdsFandom
  provenance: marketplace-listing
  publisher: NerdsFandom
  slug: nerdsfandom
arazzos:
- description: Attempt a chat completion with a provider fallback chain, retrying on rate limit.
  name: Vercel AI Gateway Chat Completion With Provider Fallback
  slug: vercel-chat-completion-with-fallback-workflow
- description: Run a cost-sorted chat completion, then send a follow-up turn carrying the prior reply.
  name: Vercel AI Gateway Cost-Routed Two-Turn Conversation
  slug: vercel-cost-routed-conversation-workflow
- description: List available models, confirm the requested one is present, then run a chat completion.
  name: Vercel AI Gateway Discover Model Then Complete
  slug: vercel-discover-model-then-complete-workflow
- description: List available models, confirm the embedding model is present, then create an embedding.
  name: Vercel AI Gateway Discover Model Then Embed
  slug: vercel-discover-model-then-embed-workflow
- description: Create an embedding for a document, then run a chat completion that summarizes it.
  name: Vercel AI Gateway Embed Then Summarize
  slug: vercel-embed-then-summarize-workflow
- description: Generate an app with v0, fetch its files, then explain the code via the AI Gateway.
  name: Vercel Generate App Then Explain Code
  slug: vercel-generate-app-then-explain-code-workflow
- description: Generate a web app from a prompt, then poll the chat until generated files are present.
  name: Vercel v0 Generate App Then Poll For Files
  slug: vercel-generate-app-then-poll-workflow
- description: Generate an app from a prompt, then send a follow-up refinement in the same chat.
  name: Vercel v0 Generate Then Refine App
  slug: vercel-generate-then-refine-app-workflow
- description: Generate an app, apply two sequential refinements, then read back the final chat.
  name: Vercel v0 Iterative App Build
  slug: vercel-iterative-app-build-workflow
- description: Draft an app spec via the AI Gateway, then feed that spec into v0 to generate the app.
  name: Vercel Draft Spec With Gateway Then Build App
  slug: vercel-prompt-with-gateway-then-build-app-workflow
- description: Fetch an existing chat to confirm it exists, then continue it with a refinement.
  name: Vercel v0 Resume And Refine Chat
  slug: vercel-resume-and-refine-chat-workflow
artifact_total: 77
asyncapis:
- description: AsyncAPI definition for Vercel's webhook surface. Vercel webhooks are HTTP POST deliveries from Vercel to a subscriber-configured endpoint URL registered either as an Account Webhook (Team Settings ->
  name: Vercel Webhooks
  slug: vercel-webhooks-asyncapi
- description: ''
  name: Vercel Webhooks
  slug: vercel-webhooks
collections:
- collection_type: postman
  name: Vercel AI Gateway Chat API
  slug: postman-vercel-chat-api
- collection_type: postman
  name: Vercel AI Gateway Chat Chats API
  slug: postman-vercel-chats-api
- collection_type: postman
  name: Vercel AI Gateway Chat Embeddings API
  slug: postman-vercel-embeddings-api
- collection_type: postman
  name: Vercel AI Gateway Chat Models API
  slug: postman-vercel-models-api
- collection_type: open
  name: Vercel AI Gateway API
  slug: open-vercel-ai-gateway
- collection_type: open
  name: Vercel AI Gateway Chat API
  slug: open-vercel-chat-api
- collection_type: open
  name: Vercel AI Gateway Chat Chats API
  slug: open-vercel-chats-api
- collection_type: open
  name: Vercel AI Gateway Chat Embeddings API
  slug: open-vercel-embeddings-api
- collection_type: open
  name: Vercel AI Gateway Chat Models API
  slug: open-vercel-models-api
- collection_type: open
  name: Vercel v0 Platform API
  slug: open-vercel-v0-platform
common:
- group: build
  href: https://artifacts.apis.io/vercel/cli/vercel-cli.yml
  title: ''
  type: CLI
  url: cli/vercel-cli.yml
- group: operate
  href: https://artifacts.apis.io/vercel/rate-limits/vercel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vercel-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/vercel/rules/vercel-rules.yml
  title: ''
  type: Spectral
  url: rules/vercel-rules.yml
- group: design
  href: https://artifacts.apis.io/vercel/rules/vercel-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/vercel-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/vercel/rules/vercel-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/vercel-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/vercel/json-ld/vercel-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vercel-context.jsonld
- group: design
  href: https://artifacts.apis.io/vercel/vocabulary/vercel-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vercel-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vercel/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vercel/asyncapi/vercel-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vercel-webhooks.yml
- group: design
  href: https://artifacts.apis.io/vercel/asyncapi/vercel-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/vercel-webhooks-asyncapi.yml
- group: docs
  href: https://artifacts.apis.io/vercel/asyncapi/vercel-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/vercel-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/vercel/data-model/vercel-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vercel-data-model.yml
- group: operate
  href: https://artifacts.apis.io/vercel/changelog/vercel-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vercel-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.vercel.com/
- group: design
  href: https://artifacts.apis.io/vercel/errors/vercel-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vercel-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vercel/conformance/vercel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vercel-conformance.yml
- group: other
  href: https://artifacts.apis.io/vercel/overlays/vercel-chat-completions-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/vercel-chat-completions-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/vercel/llms/vercel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vercel-llms.txt
- group: agent
  href: https://artifacts.apis.io/vercel/well-known/vercel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vercel-well-known.yml
- group: other
  href: https://artifacts.apis.io/vercel/hosts/vercel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vercel-hosts.yml
- group: build
  href: https://artifacts.apis.io/vercel/integrations/vercel-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/vercel-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/vercel/vendors/vercel-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vercel-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://vercel.com/docs/getting-started-with-vercel.md?from=llms-txt
- group: other
  href: https://artifacts.apis.io/vercel/capabilities/vercel-capability-edges.yml
  title: Vercel Business Capability Map
  type: CapabilityMap
  url: capabilities/vercel-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/vercel/plans/vercel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vercel-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/vercel/finops/vercel-finops.yml
  title: ''
  type: FinOps
  url: finops/vercel-finops.yml
- group: other
  href: https://artifacts.apis.io/vercel/vendor-facets/vercel-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/vercel-vendor-facets.yml
- group: company
  title: ''
  type: Website
  url: https://www.vercel.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/vercel/overview
- group: agent
  href: https://artifacts.apis.io/vercel/agentic-access/vercel-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vercel-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vercel/security/vercel-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vercel-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vercel/security/vercel-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vercel-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vercel/security/vercel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vercel-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vercel/authentication/vercel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vercel-authentication.yml
- group: design
  href: https://artifacts.apis.io/vercel/arazzo/vercel-chat-completion-with-fallback-workflow.yml
  title: Vercel AI Gateway Chat Completion With Provider Fallback
  type: Arazzo
  url: arazzo/vercel-chat-completion-with-fallback-workflow.yml
- group: design
  href: https://artifacts.apis.io/vercel/arazzo/vercel-cost-routed-conversation-workflow.yml
  title: Vercel AI Gateway Cost-Routed Two-Turn Conversation
  type: Arazzo
  url: arazzo/vercel-cost-routed-conversation-workflow.yml
- group: design
  href: https://artifacts.apis.io/vercel/arazzo/vercel-discover-model-then-complete-workflow.yml
  title: Vercel AI Gateway Discover Model Then Complete
  type: Arazzo
  url: arazzo/vercel-discover-model-then-complete-workflow.yml
- group: design
  href: https://artifacts.apis.io/vercel/arazzo/vercel-discover-model-then-embed-workflow.yml
  title: Vercel AI Gateway Discover Model Then Embed
  type: Arazzo
  url: arazzo/vercel-discover-model-then-embed-workflow.yml
- group: design
  href: https://artifacts.apis.io/vercel/arazzo/vercel-embed-then-summarize-workflow.yml
  title: Vercel AI Gateway Embed Then Summarize
  type: Arazzo
  url: arazzo/vercel-embed-then-summarize-workflow.yml
- group: design
  href: https://artifacts.apis.io/vercel/arazzo/vercel-generate-app-then-explain-code-workflow.yml
  title: Vercel Generate App Then Explain Code
  type: Arazzo
  url: arazzo/vercel-generate-app-then-explain-code-workflow.yml
- group: design
  href: https://artifacts.apis.io/vercel/arazzo/vercel-generate-app-then-poll-workflow.yml
  title: Vercel v0 Generate App Then Poll For Files
  type: Arazzo
  url: arazzo/vercel-generate-app-then-poll-workflow.yml
- group: design
  href: https://artifacts.apis.io/vercel/arazzo/vercel-generate-then-refine-app-workflow.yml
  title: Vercel v0 Generate Then Refine App
  type: Arazzo
  url: arazzo/vercel-generate-then-refine-app-workflow.yml
- group: design
  href: https://artifacts.apis.io/vercel/arazzo/vercel-iterative-app-build-workflow.yml
  title: Vercel v0 Iterative App Build
  type: Arazzo
  url: arazzo/vercel-iterative-app-build-workflow.yml
- group: design
  href: https://artifacts.apis.io/vercel/arazzo/vercel-prompt-with-gateway-then-build-app-workflow.yml
  title: Vercel Draft Spec With Gateway Then Build App
  type: Arazzo
  url: arazzo/vercel-prompt-with-gateway-then-build-app-workflow.yml
- group: design
  href: https://artifacts.apis.io/vercel/arazzo/vercel-resume-and-refine-chat-workflow.yml
  title: Vercel v0 Resume And Refine Chat
  type: Arazzo
  url: arazzo/vercel-resume-and-refine-chat-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vercel
- group: build
  title: Vercel Marketplace
  type: Integrations
  url: https://vercel.com/marketplace
- group: docs
  title: Guides
  type: Guide
  url: https://vercel.com/guides
- group: company
  title: Blog - Vercel
  type: Blog
  url: https://vercel.com/blog
- group: operate
  title: Press - Vercel
  type: PressReleases
  url: https://vercel.com/press
- group: operate
  title: Changelog - Vercel
  type: ChangeLog
  url: https://vercel.com/changelog
- group: docs
  title: Vercel Documentation
  type: Documentation
  url: https://vercel.com/docs
- group: operate
  title: Using the REST API - Vercel API Docs
  type: RateLimits
  url: https://vercel.com/docs/rest-api/reference#rate-limits
- group: design
  title: Using the REST API - Vercel API Docs
  type: Versioning
  url: https://vercel.com/docs/rest-api/reference#versioning
- group: design
  title: Using the REST API - Vercel API Docs
  type: Pagination
  url: https://vercel.com/docs/rest-api/reference#pagination
- group: operate
  title: Help
  type: Support
  url: https://vercel.com/help
- group: commercial
  title: Find a plan to power your projects.
  type: Pricing
  url: https://vercel.com/pricing
- group: other
  title: Find your Template
  type: Templates
  url: https://vercel.com/templates
- group: start
  title: Login  Vercel
  type: Login
  url: https://vercel.com/login
- group: start
  title: Sign Up  Vercel
  type: Signup
  url: https://vercel.com/signup
- group: build
  title: Vercel GitHub Repository
  type: GitHubOrganization
  url: https://github.com/vercel/vercel
- group: operate
  title: Vercel Community Forum
  type: Forums
  url: https://community.vercel.com/
- group: operate
  title: Vercel Status
  type: StatusPage
  url: https://www.vercel-status.com
- group: commercial
  title: Vercel Terms of Service
  type: TermsOfService
  url: https://vercel.com/legal/terms
- group: commercial
  title: Vercel Privacy Policy
  type: PrivacyPolicy
  url: https://vercel.com/legal/privacy-policy
- group: auth
  title: Vercel Trust Center
  type: Security
  url: https://security.vercel.com
- group: build
  title: Vercel CLI
  type: CLI
  url: https://vercel.com/docs/cli
- group: build
  title: Vercel AI SDK
  type: SDKs
  url: https://vercel.com/docs/ai-sdk
- group: auth
  title: Vercel Firewall
  type: Security
  url: https://vercel.com/docs/vercel-firewall
- group: docs
  title: Vercel Firewall API
  type: Documentation
  url: https://vercel.com/docs/vercel-firewall/firewall-api
- group: docs
  title: Vercel REST API OpenAPI Specification
  type: OpenAPI
  url: https://openapi.vercel.sh/
- group: auth
  title: Vercel Security
  type: Security
  url: https://vercel.com/security
- group: docs
  title: Vercel REST API Reference
  type: APIReference
  url: https://vercel.com/docs/rest-api/reference
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/vercel/next-devtools-mcp
- group: commercial
  href: https://artifacts.apis.io/vercel/terms/vercel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vercel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vercel/privacy/vercel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vercel-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vercel/eligibility/vercel-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vercel-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vercel/ai-preferences/vercel-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vercel-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vercel/marketplace-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vercel/eve
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vercel/workflow
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vercel/vercel-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vercel/vercel-deploy-claude-code-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vercel/turborepo
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vercel/ai
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vercel/streamdown
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vercel/ai-elements
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vercel/chat
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vercel/board
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vercel/next-evals-oss
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vercel/slack-tools
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vercel/academy-starters
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.vercel.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://vercel.com/.well-known/agent-skills/index.json
created: '2025-02-08'
description: Vercel is a cloud platform that helps developers build, deploy, and scale modern web applications quickly and efficiently. It provides an optimized hosting environment for frontend frameworks like Next.js (which it created), as well as other React, Vue, Angular, and static site projects. Vercel automates workflows for continuous deployment, edge caching, and serverless functions, so developers can push code changes and see them live almost instantly.
examples:
- key_count: 2
  name: Vercel Ai Gateway Chat Completion Example
  slug: vercel-ai-gateway-chat-completion-example
- key_count: 2
  name: Vercel Ai Gateway List Models Example
  slug: vercel-ai-gateway-list-models-example
- key_count: 2
  name: Vercel V0 Create Chat Example
  slug: vercel-v0-create-chat-example
features:
- 'Hobby plan (free, non-commercial): 100GB bandwidth, 1M edge req/mo'
- Pro plan at $20/dev/mo with $20 usage credits and 1TB bandwidth
- Enterprise with custom limits, SAML SSO, SOC 2/HIPAA
- Bandwidth overage at $0.15/GB above 1TB
- Edge requests overage at $2/1M above 10M included
- Function invocations at $0.60/1M
- Active CPU at $0.128/hour, Provisioned Memory at $0.0106/GB-hour
- Image Optimization with on-demand transformations
- Blob Storage, KV, Postgres, Edge Config
- REST API for projects, deployments, domains, env vars
- 'Deployment limits: 100/day Hobby, 6000/day Pro'
- 'Build concurrency: 1 Hobby, 12 Pro'
- GitHub/GitLab/Bitbucket auto-deploy
- Edge Functions and Edge Middleware
- Speed Insights and Web Analytics
- AI Gateway for LLM routing and observability
finops:
- has_sources: true
  method: derived
  name: Vercel Finops
  primary_unit: team
  service_category: ''
  slug: vercel-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vercel.png
json_schemas:
- name: ChatCompletionRequest
  property_count: 9
  slug: vercel-chat-completion-request
- name: ChatCompletionResponse
  property_count: 6
  slug: vercel-chat-completion-response
- name: Vercel AI Gateway Chat Completion Request
  property_count: 7
  slug: vercel-chat-completion
- name: ChatResponse
  property_count: 7
  slug: vercel-chat-response
- name: ContinueChatRequest
  property_count: 1
  slug: vercel-continue-chat-request
- name: CreateChatRequest
  property_count: 3
  slug: vercel-create-chat-request
- name: EmbeddingRequest
  property_count: 3
  slug: vercel-embedding-request
- name: EmbeddingResponse
  property_count: 4
  slug: vercel-embedding-response
- name: ModelsResponse
  property_count: 2
  slug: vercel-models-response
- name: Perimeter
  property_count: 0
  slug: vercel-perimeter
json_structures:
- name: Vercel Chat Completion Structure
  property_count: 0
  slug: vercel-chat-completion-structure
jsonld:
- class_count: 30
  name: Vercel Context
  property_count: 2
  slug: vercel-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
- description: Remote MCP server at mcp.vercel.com over HTTP.
  name: Vercel MCP Server
  slug: vercel
modified: '2026-05-30'
name: Vercel
nav: Providers
network: true
overview: 'Vercel publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Webhooks, Chats API, Embeddings API, and 5 more. Tagged areas include AI Gateway, Gateways, Observability, Webhook, and Serverless.


  The Vercel catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Vercel''s developer surface includes CLI, changelog, getting-started guide, authentication, engineering blog, documentation, support, and 87 more developer resources.'
plans:
- name: Vercel Plans Pricing
  plan_count: 3
  slug: vercel-plans-pricing
- name: Vercel Price Estimates
  plan_count: 0
  slug: vercel-price-estimates
random_paper: 1
rate_limits:
- limit_count: 6
  name: Vercel Rate Limits
  slug: vercel-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Vercel — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 5
  slug: vercel-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Vercel — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: vercel-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Vercel API Rules
  rule_count: 11
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 6
  slug: vercel-rules
score:
  band: exemplar
  composite: 70.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 68.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.88
  coverage:
    artifact_dirs: 50
    catalog_earned: 79.0
    catalog_earned_first_party: 12.0
    catalog_gap: 36.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 71.0
    developer_ergonomics: 65.7
    discoverability: 73.3
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 70.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vercel/vercel-2026-06-20T200923.png
security:
- kind: authentication
  name: Vercel Authentication
  slug: vercel-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Vercel Domain Security
  slug: vercel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Vercel Vulnerability Disclosure
  slug: vercel-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Vercel Trust Center
  slug: vercel-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR
skill_count: 1
skills:
- name: vercel-chat-session
  slug: vercel-chat-session
  url: https://artifacts.apis.io/vercel/skills/vercel-chat-session.md
slug: vercel
tags:
- AI Gateway
- Gateways
- Observability
- Webhook
- Serverless
- Hosting
- Deployment
website: https://www.vercel.com/
---
