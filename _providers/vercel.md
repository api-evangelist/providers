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
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    pagination_ratio: false
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.0
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Vercel Agentic Access
  operation_count: 6
  slug: vercel-agentic-access
  summary_line: 6 operations · 4 acting
api_count: 2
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
- baseURL: https://ai-gateway.vercel.sh
  baseurl_source: spec
  description: Chat completions (OpenAI-compatible)
  name: Vercel Chat Completions API
  phrasing_intents:
  - id: createChatCompletion
    intent: Generate a chat completion over the AI Gateway
    question: How do I send a chat message to any model through the Vercel AI Gateway?
  phrasing_ops: 1
  slug: vercel-chat-completions-api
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
artifact_total: 64
asyncapis:
- description: AsyncAPI definition for Vercel's webhook surface. Vercel webhooks are HTTP POST deliveries from Vercel to a subscriber-configured endpoint URL registered either as an Account Webhook (Team Settings ->
  name: Vercel Webhooks
  slug: vercel-webhooks-asyncapi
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
- group: other
  href: https://artifacts.apis.io/vercel/capabilities/vercel-capability-edges.yml
  title: ''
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
  title: ''
  type: Arazzo
  url: arazzo/vercel-chat-completion-with-fallback-workflow.yml
- group: design
  href: https://artifacts.apis.io/vercel/arazzo/vercel-cost-routed-conversation-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/vercel-cost-routed-conversation-workflow.yml
- group: design
  href: https://artifacts.apis.io/vercel/arazzo/vercel-discover-model-then-complete-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/vercel-discover-model-then-complete-workflow.yml
- group: design
  href: https://artifacts.apis.io/vercel/arazzo/vercel-discover-model-then-embed-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/vercel-discover-model-then-embed-workflow.yml
- group: design
  href: https://artifacts.apis.io/vercel/arazzo/vercel-embed-then-summarize-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/vercel-embed-then-summarize-workflow.yml
- group: design
  href: https://artifacts.apis.io/vercel/arazzo/vercel-generate-app-then-explain-code-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/vercel-generate-app-then-explain-code-workflow.yml
- group: design
  href: https://artifacts.apis.io/vercel/arazzo/vercel-generate-app-then-poll-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/vercel-generate-app-then-poll-workflow.yml
- group: design
  href: https://artifacts.apis.io/vercel/arazzo/vercel-generate-then-refine-app-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/vercel-generate-then-refine-app-workflow.yml
- group: design
  href: https://artifacts.apis.io/vercel/arazzo/vercel-iterative-app-build-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/vercel-iterative-app-build-workflow.yml
- group: design
  href: https://artifacts.apis.io/vercel/arazzo/vercel-prompt-with-gateway-then-build-app-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/vercel-prompt-with-gateway-then-build-app-workflow.yml
- group: design
  href: https://artifacts.apis.io/vercel/arazzo/vercel-resume-and-refine-chat-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/vercel-resume-and-refine-chat-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vercel
- group: docs
  title: ''
  type: Guide
  url: https://vercel.com/guides
- group: company
  title: ''
  type: Blog
  url: https://vercel.com/blog
- group: operate
  title: ''
  type: PressReleases
  url: https://vercel.com/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://vercel.com/changelog
- group: docs
  title: ''
  type: Documentation
  url: https://vercel.com/docs
- group: operate
  title: ''
  type: RateLimits
  url: https://vercel.com/docs/rest-api/reference#rate-limits
- group: design
  title: ''
  type: Versioning
  url: https://vercel.com/docs/rest-api/reference#versioning
- group: design
  title: ''
  type: Pagination
  url: https://vercel.com/docs/rest-api/reference#pagination
- group: operate
  title: ''
  type: Support
  url: https://vercel.com/help
- group: commercial
  title: ''
  type: Pricing
  url: https://vercel.com/pricing
- group: other
  title: ''
  type: Templates
  url: https://vercel.com/templates
- group: start
  title: ''
  type: Login
  url: https://vercel.com/login
- group: start
  title: ''
  type: Signup
  url: https://vercel.com/signup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vercel/vercel
- group: operate
  title: ''
  type: Forums
  url: https://community.vercel.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.vercel-status.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vercel.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vercel.com/legal/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://security.vercel.com
- group: build
  title: ''
  type: CLI
  url: https://vercel.com/docs/cli
- group: build
  title: ''
  type: SDKs
  url: https://vercel.com/docs/ai-sdk
- group: auth
  title: ''
  type: Security
  url: https://vercel.com/docs/vercel-firewall
- group: docs
  title: ''
  type: Documentation
  url: https://vercel.com/docs/vercel-firewall/firewall-api
- group: docs
  title: ''
  type: OpenAPI
  url: https://openapi.vercel.sh/
- group: auth
  title: ''
  type: Security
  url: https://vercel.com/security
- group: docs
  title: ''
  type: APIReference
  url: https://vercel.com/docs/rest-api/reference
- group: agent
  title: ''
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
  title: ''
  type: AgentSkills
  url: https://github.com/vercel/marketplace-skills
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/vercel/eve
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/vercel/workflow
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/vercel/vercel-plugin
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/vercel/vercel-deploy-claude-code-plugin
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/vercel/turborepo
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/vercel/ai
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/vercel/streamdown
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/vercel/ai-elements
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/vercel/chat
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/vercel/board
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/vercel/next-evals-oss
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/vercel/slack-tools
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/vercel/academy-starters
- group: agent
  title: ''
  type: AgentSkills
  url: https://www.vercel.com/.well-known/agent-skills/index.json
- group: agent
  title: ''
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
- name: Vercel AI Gateway Chat Completion Request
  property_count: 7
  slug: vercel-chat-completion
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
overview: 'Vercel publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Webhooks, Chats API, Embeddings API, and 3 more. Tagged areas include AI Gateway, Gateways, Observability, Webhook, and Serverless.


  The Vercel catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Vercel''s developer surface includes authentication, engineering blog, changelog, documentation, support, pricing, signup flow, and 63 more developer resources.'
plans:
- name: Vercel Plans Pricing
  plan_count: 3
  slug: vercel-plans-pricing
- name: Vercel Price Estimates
  plan_count: 0
  slug: vercel-price-estimates
random_paper: 25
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
  band: strong
  composite: 65.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.03
      facet: regulatory
      mean: 15.1
      score: 35.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.29
  coverage:
    artifact_dirs: 38
    catalog_earned: 62.5
    catalog_earned_first_party: 12.0
    catalog_gap: 52.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.4
  facets:
    access_clarity: 87.2
    contract_governance: 13.6
    contract_quality: 66.1
    developer_ergonomics: 70.2
    discoverability: 68.3
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 63.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.3
  schema_version: 0.35.0
  scored_at: '2026-12-12'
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
