---
access_model:
  confidence: high
  label: Paid API on a subscription plan
  onboarding: unknown
  pricing: unknown
  public: true
  source:
  - '{''url'': ''https://www.florafauna.ai'', ''status'': 301, ''note'': ''declared website redirects to https://flora.ai/ — a different registrable domain (florafauna.ai -> flora.ai), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  - https://developer.flora.ai/api
  - https://docs.flora.ai/plans-and-billing/pricing
  trial: true
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 63.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: FLORA's hosted remote Model Context Protocol server. Streamable HTTP at https://agents.flora.ai/mcp, authenticated with OAuth 2.1 + PKCE (RFC 8414 authorization-server metadata and RFC 9728 protected-
  name: FLORA MCP Server
  slug: flora-mcp
- baseURL: https://app.flora.ai/api/v1
  baseurl_source: declared
  description: Prebuilt action catalog endpoints.
  name: FLORA Actions API
  phrasing_intents:
  - id: listActions
    intent: List available prebuilt actions
    question: Which prebuilt Flora actions can I run through the API?
  - id: getAction
    intent: Get details of one prebuilt action
    question: What does a specific prebuilt action do and what metadata does it have?
  phrasing_ops: 2
  slug: flora-fauna-actions-api
- baseURL: https://app.flora.ai/api/v1
  baseurl_source: declared
  description: Asset upload and retrieval endpoints.
  name: FLORA Assets API
  phrasing_intents:
  - id: listAssets
    intent: List assets in a workspace or project
    question: How can I see all the media assets my Flora API key has access to?
  - id: uploadAsset
    intent: Upload a new asset
    question: How do I import an image from a URL into my workspace as an asset?
  - id: getAsset
    intent: Get one asset's metadata
    question: What metadata can I look up for a single asset by its ID?
  - id: completeAssetUpload
    intent: Mark a signed upload as complete
    question: What do I call after I finish pushing the file to the signed upload URL?
  - id: retryAssetUpload
    intent: Retry a failed or expired asset upload
    question: My signed upload URL expired before the file finished — can I get a fresh one?
  phrasing_ops: 5
  slug: flora-fauna-assets-api
- baseURL: https://app.flora.ai/api/v1
  baseurl_source: declared
  description: Project canvas endpoints.
  name: FLORA Canvas API
  phrasing_intents:
  - id: createCanvasAction
    intent: Add a prebuilt action node to a canvas
    question: How do I place a prebuilt action like rotate-image onto my project canvas?
  - id: runCanvasAction
    intent: Run an action node already on a canvas
    question: How do I execute an action node that's already sitting on my canvas?
  - id: listCanvasNodes
    intent: List media nodes on a project canvas
    question: Which images and videos are currently on a project's canvas?
  - id: attachCanvasAsset
    intent: Place an existing asset on a canvas
    question: How do I put an asset I've already uploaded onto a project canvas?
  phrasing_ops: 4
  slug: flora-fauna-canvas-api
- baseURL: https://app.flora.ai/api/v1
  baseurl_source: declared
  description: Product feedback endpoints.
  name: FLORA Feedback API
  phrasing_intents:
  - id: recordFeedback
    intent: Send product feedback
    question: How do I report a bug or feature request to Flora through the API?
  phrasing_ops: 1
  slug: flora-fauna-feedback-api
- baseURL: https://app.flora.ai/api/v1
  baseurl_source: declared
  description: Generation endpoints.
  name: FLORA Generations API
  phrasing_intents:
  - id: startGeneration
    intent: Start a model generation from a prompt
    question: How do I generate an image or video from a text prompt and poll for the result?
  phrasing_ops: 1
  slug: flora-fauna-generations-api
- baseURL: https://app.flora.ai/api/v1
  baseurl_source: declared
  description: Model catalog endpoints.
  name: FLORA Models API
  phrasing_intents:
  - id: listModels
    intent: List available generation models
    question: Which models can I generate with?
  phrasing_ops: 1
  slug: flora-fauna-models-api
- baseURL: https://app.flora.ai/api/v1
  baseurl_source: declared
  description: Project management endpoints.
  name: FLORA Projects API
  phrasing_intents:
  - id: listProjects
    intent: List projects in a workspace
    question: Which projects are in my workspace, most recently active first?
  - id: createProject
    intent: Create a project
    question: How do I start a new Flora project through the API?
  - id: getProject
    intent: Get a project's details
    question: How can I look up the metadata for one project by its ID?
  - id: getProjectCanvas
    intent: Get a project canvas as a Mermaid flowchart
    question: Can I export the layout of a project canvas as a Mermaid diagram?
  - id: patchProjectCanvas
    intent: Add and connect canvas nodes from Mermaid
    question: Can I add nodes to a canvas by sending a Mermaid flowchart?
  phrasing_ops: 5
  slug: flora-fauna-projects-api
- baseURL: https://app.flora.ai/api/v1
  baseurl_source: declared
  description: Top-level run creation endpoints.
  name: FLORA Runs API
  phrasing_intents:
  - id: getRun
    intent: Check a run's status and outputs
    question: How do I check whether my generation or action run has finished?
  - id: createActionRun
    intent: Run a prebuilt action headlessly
    question: Can I run an action like rotate-image on an image URL without touching any canvas?
  - id: createGenerationRun
    intent: Start a generation run on a project canvas
    question: How do I generate an image into a project canvas through the normalized runs resource?
  - id: createTopLevelTechniqueRun
    intent: Start a technique run via the top-level runs route
    question: How do I start a technique run using the newer top-level runs endpoint?
  phrasing_ops: 4
  slug: flora-fauna-runs-api
- baseURL: https://app.flora.ai/api/v1
  baseurl_source: declared
  description: Nested technique run endpoints.
  name: FLORA Technique Runs API
  phrasing_intents:
  - id: startTechniqueRun
    intent: Start a technique run via its nested route
    question: Can I get a callback to my HTTPS endpoint when a technique run finishes?
  - id: getTechniqueRun
    intent: Check a technique run's progress
    question: How far along is my technique run and did it produce outputs?
  phrasing_ops: 2
  slug: flora-fauna-technique-runs-api
- baseURL: https://app.flora.ai/api/v1
  baseurl_source: declared
  description: Technique catalog endpoints.
  name: FLORA Techniques API
  phrasing_intents:
  - id: listTechniques
    intent: Browse reusable techniques
    question: Which reusable techniques are available to my API key?
  - id: getTechnique
    intent: Get a technique's input and output schema
    question: What inputs does a technique expect before I start a run?
  phrasing_ops: 2
  slug: flora-fauna-techniques-api
- baseURL: https://app.flora.ai/api/v1
  baseurl_source: declared
  description: Workspace discovery endpoints.
  name: FLORA Workspaces API
  phrasing_intents:
  - id: listWorkspaces
    intent: List my accessible workspaces
    question: Which workspaces does my API key have access to?
  phrasing_ops: 1
  slug: flora-fauna-workspaces-api
artifact_total: 27
asyncapis:
- description: ''
  name: Flora Fauna Webhooks
  slug: flora-fauna-webhooks
collections:
- collection_type: open
  name: Flora.ai API
  slug: open-flora-fauna-flora-api
common:
- group: other
  href: https://artifacts.apis.io/flora-fauna/capabilities/flora-fauna-capability-edges.yml
  title: FLORA Business Capability Map
  type: CapabilityMap
  url: capabilities/flora-fauna-capability-edges.yml
- group: docs
  href: https://artifacts.apis.io/flora-fauna/openapi/_original/flora-fauna-flora-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/flora-fauna-flora-api-openapi.yml
- group: other
  href: https://artifacts.apis.io/flora-fauna/overlays/flora-fauna-flora-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/flora-fauna-flora-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/flora-fauna/mcp/flora-fauna-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flora-fauna-mcp.yml
- group: build
  href: https://artifacts.apis.io/flora-fauna/mcp/flora-fauna-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/flora-fauna-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/flora-fauna/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/flora-fauna/llms/flora-fauna-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flora-fauna-llms.txt
- group: build
  href: https://artifacts.apis.io/flora-fauna/packages/flora-fauna-packages.yml
  title: ''
  type: Packages
  url: packages/flora-fauna-packages.yml
- group: build
  href: https://artifacts.apis.io/flora-fauna/packages/flora-fauna-packages.yml
  title: ''
  type: SDKs
  url: packages/flora-fauna-packages.yml
- group: build
  href: https://artifacts.apis.io/flora-fauna/cli/flora-fauna-cli.yml
  title: ''
  type: CLI
  url: cli/flora-fauna-cli.yml
- group: auth
  href: https://artifacts.apis.io/flora-fauna/authentication/flora-fauna-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flora-fauna-authentication.yml
- group: auth
  href: https://artifacts.apis.io/flora-fauna/scopes/flora-fauna-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/flora-fauna-scopes.yml
- group: design
  href: https://artifacts.apis.io/flora-fauna/conventions/flora-fauna-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flora-fauna-conventions.yml
- group: design
  href: https://artifacts.apis.io/flora-fauna/conventions/flora-fauna-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/flora-fauna-conventions.yml
- group: design
  href: https://artifacts.apis.io/flora-fauna/errors/flora-fauna-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flora-fauna-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flora-fauna/data-model/flora-fauna-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flora-fauna-data-model.yml
- group: operate
  href: https://artifacts.apis.io/flora-fauna/rate-limits/flora-fauna-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flora-fauna-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/flora-fauna/asyncapi/flora-fauna-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/flora-fauna-webhooks.yml
- group: design
  href: https://artifacts.apis.io/flora-fauna/lifecycle/flora-fauna-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/flora-fauna-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/flora-fauna/changelog/flora-fauna-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/flora-fauna-changelog.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.flora.ai
- group: design
  href: https://artifacts.apis.io/flora-fauna/conformance/flora-fauna-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flora-fauna-conformance.yml
- group: auth
  href: https://artifacts.apis.io/flora-fauna/security/flora-fauna-trust-center.yml
  title: ''
  type: Compliance
  url: security/flora-fauna-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/flora-fauna/well-known/flora-fauna-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flora-fauna-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/flora-fauna/plans/flora-fauna-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flora-fauna-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/flora-fauna/security/flora-fauna-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/flora-fauna-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/flora-fauna/security/flora-fauna-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flora-fauna-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.flora.ai
- group: docs
  title: ''
  type: APIReference
  url: https://developer.flora.ai/reference/resources/techniques
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.flora.ai/api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/florafauna-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://flora.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.flora.ai
- group: company
  title: ''
  type: Website
  url: https://www.florafauna.ai
- group: other
  title: ''
  type: Application
  url: https://app.florafauna.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.flora.ai
- group: company
  title: ''
  type: Blog
  url: https://flora.ai/blog
- group: operate
  title: ''
  type: Community
  url: https://app.florafauna.ai/community
- group: company
  title: ''
  type: Careers
  url: https://flora.ai/careers
- group: other
  title: ''
  type: JobBoard
  url: https://jobs.ashbyhq.com/FLORA
- group: other
  title: ''
  type: Brand
  url: https://flora.ai/brand
- group: operate
  title: ''
  type: Status
  url: https://status.flora.ai
- group: operate
  title: ''
  type: Support
  url: mailto:support@florafauna.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.flora.ai/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flora.ai/legal/terms-of-service
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/florafaunaai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/floraai
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@florafaunaai
- group: other
  title: ''
  type: FoundingAnnouncement
  url: https://flora.ai/blog/flora-raises-6-5m-to-build-the-world-s-most-powerful-creative-tool
- group: commercial
  href: https://artifacts.apis.io/flora-fauna/terms/flora-fauna-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flora-fauna-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flora-fauna/privacy/flora-fauna-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flora-fauna-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flora-fauna/compliance/flora-fauna-compliance.yml
  title: ''
  type: Attestations
  url: compliance/flora-fauna-compliance.yml
- group: other
  href: https://artifacts.apis.io/flora-fauna/eligibility/flora-fauna-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flora-fauna-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/flora-fauna/ai-preferences/flora-fauna-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/flora-fauna-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/flora-fauna/data-license/flora-fauna-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flora-fauna-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/florafauna-ai/flora-mcp-skills
created: '2026-05-25'
description: 'FLORA is a Brooklyn, New York-based applied AI / HCI company building a browser-based "infinite canvas" creative workspace for professional creators. Founded in 2024 by Weber Wong out of NYU''s Interactive Telecommunications Program (ITP), FLORA unifies 50+ third-party text, image, and video AI models inside a single node-based visual workspace where designers, filmmakers, photographers, and creative agencies wire prompts, references, characters, and outputs into reusable generative workflows called Techniques. The platform integrates leading image models (FLUX.2, FLUX Kontext, Stable Diffusion 3.5, Nano Banana, Recraft, Seedream, Minimax Hailuo) and video models (Veo 3, Sora 2, Runway Gen-4 Turbo / Gen-3 Alpha / Act-Two, Pika, Kling, Luma Ray 2, Seedance, Marey) alongside reasoning models such as Gemini 3 Pro and GPT-5.4, and ships a creative agent named FAUNA for ideation, iteration, and workflow scaffolding. FLORA is used at agencies and studios including Pentagram, Milk,
  and MSCHF; the company raised a $6.5M seed led by Mike Volpi at Hanabi Capital with Menlo Ventures, a16z Games Speedrun, Long Journey Ventures, Company Ventures, Alumni Ventures, Embedding VC, and angels including Justin Kan (Twitch) and Gabe Whaley (MSCHF), and operates in-person from the Domino Refinery in Williamsburg. Beyond the canvas FLORA now ships a public developer surface: the Flora.ai REST API (OpenAPI 3.1.1, base https://app.flora.ai/api/v1) for running Techniques, one-off generations, assets, projects, canvas patches and actions programmatically; a hosted remote MCP server at https://agents.flora.ai/mcp exposing two tools (search_docs, execute) over OAuth 2.1 + PKCE; first-party TypeScript and Go SDKs and a Go CLI; signed HMAC-SHA256 run webhooks; idempotency keys; and a Stainless-generated developer portal at developer.flora.ai. API and MCP access begin on the paid Starter plan.'
finops:
- has_sources: true
  method: derived
  name: FLORA Finops
  primary_unit: seat
  service_category: ''
  slug: flora-fauna-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/flora-fauna.png
layout: provider
mcp_servers:
- description: Remote MCP server at agents.flora.ai over HTTP; 2 tools listed.
  name: FLORA MCP Server
  slug: flora
modified: '2026-09-16'
name: FLORA
nav: Providers
network: true
overview: 'FLORA publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Actions API, Assets API, Canvas API, and 9 more. Tagged areas include Creative AI, Generative AI, Infinite Canvas, Node-Based Workflows, and Creative Workspace.


  The FLORA catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  FLORA''s developer surface includes CLI, authentication, changelog, API reference, getting-started guide, pricing, signup flow, and 49 more developer resources.'
plans:
- name: FLORA Plans Pricing
  plan_count: 5
  slug: flora-fauna-plans-pricing
- name: FLORA Price Estimates
  plan_count: 0
  slug: flora-fauna-price-estimates
random_paper: 20
rate_limits:
- limit_count: 0
  name: FLORA Rate Limits
  slug: flora-fauna-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: FLORA API Rules
  rule_count: 57
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 4
  slug: flora-fauna-rules
score:
  band: exemplar
  composite: 68.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.18
      facet: regulatory
      mean: 17.9
      score: 32.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.57
  coverage:
    artifact_dirs: 42
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 31.8
    contract_quality: 60.6
    developer_ergonomics: 73.8
    discoverability: 75.0
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 68.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 32.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/flora-fauna/flora-fauna-2026-06-20T181332.png
security:
- kind: authentication
  name: FLORA Authentication
  slug: flora-fauna-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: FLORA Domain Security
  slug: flora-fauna-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: FLORA Trust Center
  slug: flora-fauna-trust-center
  summary_line: SOC 2, GDPR
skill_count: 4
skills:
- name: Generate directly from a model, without a saved Technique
  slug: flora-fauna-generate-without-a-technique
  url: https://artifacts.apis.io/flora-fauna/skills/flora-fauna-generate-without-a-technique.md
- name: Read and patch a FLORA project canvas
  slug: flora-fauna-patch-a-project-canvas
  url: https://artifacts.apis.io/flora-fauna/skills/flora-fauna-patch-a-project-canvas.md
- name: Run a FLORA Technique and collect its outputs
  slug: flora-fauna-run-a-technique
  url: https://artifacts.apis.io/flora-fauna/skills/flora-fauna-run-a-technique.md
- name: Upload a local file and use it as a Technique input
  slug: flora-fauna-upload-and-attach-an-asset
  url: https://artifacts.apis.io/flora-fauna/skills/flora-fauna-upload-and-attach-an-asset.md
slug: flora-fauna
tags:
- Creative AI
- Generative AI
- Infinite Canvas
- Node-Based Workflows
- Creative Workspace
- Image Generation
- Video Generation
- AI Agents
- Multimodal AI
- Design Tools
- Creative Professionals
- FAUNA
- MCP
- Agent Tools
- Workflow Automation
website: https://www.florafauna.ai
---
