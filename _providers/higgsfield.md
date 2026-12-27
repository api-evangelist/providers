---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 55
  human_in_the_loop: 0
  name: Higgsfield AI Agentic Access
  operation_count: 58
  slug: higgsfield-agentic-access
  summary_line: 58 operations · 55 acting
api_count: 2
apis:
- baseURL: https://platform.higgsfield.ai
  baseurl_source: declared
  description: The Kling Video API from Higgsfield — 3 operation(s) for kling video.
  name: Higgsfield Kling Video API
  phrasing_intents:
  - id: post_kling_video_v2_5_turbo_pro_image_to_video
    intent: Generate a video from an image with the pro model
    question: Can the pro image-to-video model animate a still image into a video?
  - id: post_kling_video_v2_5_turbo_pro_text_to_video
    intent: Generate a video from text with the pro model
    question: Can the pro model turn a text prompt into a video?
  - id: post_kling_video_v2_5_turbo_standard_image_to_video
    intent: Generate a video from an image with the standard model
    question: Can the standard model animate a still image into a video?
  phrasing_ops: 3
  slug: higgsfield-kling-video-api
- baseURL: https://platform.higgsfield.ai
  baseurl_source: declared
  description: The Minimax API from Higgsfield — 2 operation(s) for minimax.
  name: Higgsfield Minimax API
  phrasing_intents:
  - id: post_minimax_hailuo_2_3_standard_image_to_video
    intent: Generate a video from an image
    question: Can I turn a still image into a short video with Hailuo 2.3?
  - id: post_minimax_hailuo_2_3_standard_text_to_video
    intent: Generate a video from text with Hailuo-2.3
    question: Can I make a short video from a prompt with Hailuo-2.3?
  phrasing_ops: 2
  slug: higgsfield-minimax-api
- baseURL: https://platform.higgsfield.ai
  baseurl_source: declared
  description: The Requests API from Higgsfield — 2 operation(s) for requests.
  name: Higgsfield Requests API
  phrasing_intents:
  - id: get_request_status
    intent: Check a generation request's status
    question: Has my generation request finished yet?
  - id: cancel_request
    intent: Cancel a queued generation request
    question: How do I stop a generation request that hasn't started?
  - id: delete_request
    intent: Delete a finished request's data
    question: Can I permanently remove the input and output files of a finished request?
  phrasing_ops: 3
  slug: higgsfield-requests-api
- baseURL: https://platform.higgsfield.ai
  baseurl_source: declared
  description: The Soul API from Higgsfield — 1 operation(s) for soul.
  name: Higgsfield Soul API
  phrasing_intents:
  - id: post_higgsfield_ai_soul_standard
    intent: Generate images with the standard soul model
    question: How do I generate images with the standard Higgsfield AI Soul model?
  phrasing_ops: 1
  slug: higgsfield-soul-api
artifact_total: 18
asyncapis:
- description: ''
  name: Higgsfield Webhooks
  slug: higgsfield-webhooks
collections:
- collection_type: open
  name: API Reference
  slug: open-higgsfield-openapi-original
common:
- group: operate
  href: https://artifacts.apis.io/higgsfield/rate-limits/higgsfield-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/higgsfield-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/higgsfield/rules/higgsfield-rules.yml
  title: ''
  type: Spectral
  url: rules/higgsfield-rules.yml
- group: design
  href: https://artifacts.apis.io/higgsfield/json-ld/higgsfield-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/higgsfield-context.jsonld
- group: design
  href: https://artifacts.apis.io/higgsfield/vocabulary/higgsfield-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/higgsfield-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/higgsfield/hosts/higgsfield-hosts.yml
  title: ''
  type: Hosts
  url: hosts/higgsfield-hosts.yml
- group: build
  href: https://artifacts.apis.io/higgsfield/integrations/higgsfield-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/higgsfield-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/higgsfield/vendors/higgsfield-vendors.yml
  title: ''
  type: Vendors
  url: vendors/higgsfield-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.higgsfield.ai/
- group: start
  title: ''
  type: Sandbox
  url: https://open.higgsfield.ai/models/ideogram/v4.0/playground
- group: other
  href: https://artifacts.apis.io/higgsfield/capabilities/higgsfield-capability-edges.yml
  title: Higgsfield Business Capability Map
  type: CapabilityMap
  url: capabilities/higgsfield-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/higgsfield/overlays/higgsfield-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/higgsfield-openapi-overlay.yaml
- group: company
  title: ''
  type: BlogRSS
  url: https://higgsfield.ai/blog/rss.xml
- group: agent
  href: https://artifacts.apis.io/higgsfield/agentic-access/higgsfield-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/higgsfield-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/higgsfield/security/higgsfield-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/higgsfield-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/higgsfield/security/higgsfield-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/higgsfield-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://higgsfield.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cloud.higgsfield.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.higgsfield.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.higgsfield.ai/docs/how-to/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.higgsfield.ai/docs/how-to/introduction
- group: company
  title: ''
  type: Blog
  url: https://higgsfield.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://higgsfield.ai/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/higgsfield-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://higgsfield.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://cloud.higgsfield.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://higgsfield.ai/terms-of-use-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://higgsfield.ai/privacy-policy
- group: auth
  href: https://artifacts.apis.io/higgsfield/authentication/higgsfield-authentication.yml
  title: ''
  type: Authentication
  url: authentication/higgsfield-authentication.yml
- group: build
  href: https://artifacts.apis.io/higgsfield/packages/higgsfield-packages.yml
  title: ''
  type: Packages
  url: packages/higgsfield-packages.yml
- group: build
  href: https://artifacts.apis.io/higgsfield/packages/higgsfield-packages.yml
  title: ''
  type: SDKs
  url: packages/higgsfield-packages.yml
- group: build
  href: https://artifacts.apis.io/higgsfield/cli/higgsfield-cli.yml
  title: ''
  type: CLI
  url: cli/higgsfield-cli.yml
- group: agent
  href: https://artifacts.apis.io/higgsfield/mcp/higgsfield-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/higgsfield-mcp.yml
- group: agent
  href: https://artifacts.apis.io/higgsfield/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/higgsfield/llms/higgsfield-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/higgsfield-llms.txt
- group: auth
  href: https://artifacts.apis.io/higgsfield/well-known/higgsfield-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/higgsfield-security.txt
- group: agent
  href: https://artifacts.apis.io/higgsfield/well-known/higgsfield-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/higgsfield-well-known.yml
- group: auth
  title: ''
  type: Security
  url: https://higgsfield.ai/security-policy.pdf
- group: design
  href: https://artifacts.apis.io/higgsfield/conventions/higgsfield-conventions.yml
  title: ''
  type: Conventions
  url: conventions/higgsfield-conventions.yml
- group: design
  href: https://artifacts.apis.io/higgsfield/conformance/higgsfield-conformance.yml
  title: ''
  type: Conformance
  url: conformance/higgsfield-conformance.yml
- group: design
  href: https://artifacts.apis.io/higgsfield/errors/higgsfield-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/higgsfield-problem-types.yml
- group: design
  href: https://artifacts.apis.io/higgsfield/lifecycle/higgsfield-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/higgsfield-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.higgsfield.ai/
- group: design
  href: https://artifacts.apis.io/higgsfield/data-model/higgsfield-data-model.yml
  title: ''
  type: DataModel
  url: data-model/higgsfield-data-model.yml
- group: design
  href: https://artifacts.apis.io/higgsfield/asyncapi/higgsfield-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/higgsfield-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/higgsfield/terms/higgsfield-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/higgsfield-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/higgsfield/privacy/higgsfield-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/higgsfield-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/higgsfield/eligibility/higgsfield-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/higgsfield-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/higgsfield/ai-preferences/higgsfield-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/higgsfield-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/higgsfield/data-license/higgsfield-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/higgsfield-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/higgsfield-ai/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/higgsfield-ai/higgsfield-video-engineer
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/higgsfield-ai/omagotchi
created: '2026-07-17'
description: 'Higgsfield is a multi-model generative AI platform for video, image, editing, storyboarding, and commercial content creation. Its public developer API (platform.higgsfield.ai) exposes 100+ generative models — Sora 2, Veo 3.1, Kling, Seedance, Hailuo, FLUX, Nano Banana, Reve, and Higgsfield''s own Soul / DoP / Popcorn models — behind a single asynchronous request/response contract: POST a model endpoint to enqueue a generation, then poll the request status or receive a webhook when it completes. The platform ships an official Python SDK (higgsfield-client), a Node.js/TypeScript SDK (@higgsfield/client), a cross-platform CLI (@higgsfield/cli), a remote MCP server (mcp.higgsfield.ai) for agent access, and a public set of Agent Skills for Claude, Cursor, and Codex. Backed by Accel and Menlo Ventures.'
image: https://higgsfield.ai/favicon.ico
json_schemas:
- name: DeletedRequest
  property_count: 2
  slug: higgsfield-deleted-request
- name: Request
  property_count: 9
  slug: higgsfield-request-status
jsonld:
- class_count: 4
  name: Higgsfield Context
  property_count: 11
  slug: higgsfield-context
layout: provider
mcp_servers:
- description: Official hosted (remote) Higgsfield MCP server. Exposes the full Higgsfield generation platform (30+ video and image models — Veo 3.1, Sora 2, Kling 3.0, Seedance 2.0, and more) to MCP-capable agents.
  name: Higgsfield AI MCP Server
  slug: higgsfield
modified: '2026-10-06'
name: Higgsfield AI
nav: Providers
network: true
overview: 'Higgsfield AI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Higgsfield Kling Video API, Higgsfield Minimax API, Higgsfield Requests API, and 1 more. Tagged areas include Company, Artificial Intelligence, Generative AI, Video Generation, and Image Generation.


  The Higgsfield AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Higgsfield AI''s developer surface includes sandbox, documentation, getting-started guide, API reference, engineering blog, support, pricing, and 45 more developer resources.'
random_paper: 6
rate_limits:
- limit_count: 3
  name: Higgsfield AI Rate Limits
  slug: higgsfield-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Higgsfield AI API Rules
  rule_count: 55
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 1
  slug: higgsfield-rules
score:
  band: strong
  composite: 65.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.28
      facet: regulatory
      mean: 17.9
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.4
  coverage:
    artifact_dirs: 44
    catalog_earned: 68.2
    catalog_earned_first_party: 12.0
    catalog_gap: 46.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 72.7
    developer_ergonomics: 80.8
    discoverability: 73.2
    operational_transparency: 61.9
  previous_composite: 65.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 75.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/higgsfield/higgsfield-2026-07-25T221304.png
security:
- kind: authentication
  name: Higgsfield AI Authentication
  slug: higgsfield-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Higgsfield AI Domain Security
  slug: higgsfield-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Higgsfield AI Vulnerability Disclosure
  slug: higgsfield-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: generate-an-image-from-a-text-prompt
  slug: higgsfield-generate-image
  url: https://artifacts.apis.io/higgsfield/skills/higgsfield-generate-image.md
- name: generate-a-video-and-receive-it-via-webhook
  slug: higgsfield-generate-video
  url: https://artifacts.apis.io/higgsfield/skills/higgsfield-generate-video.md
slug: higgsfield
tags:
- Company
- Artificial Intelligence
- Generative AI
- Video Generation
- Image Generation
- Machine Learning
- Media
- Content Creation
- Developer API
website: https://higgsfield.ai/
---
