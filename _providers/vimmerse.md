---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    error_semantics: verified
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
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 82
  human_in_the_loop: 0
  name: Vimmerse Agentic Access
  operation_count: 120
  slug: vimmerse-agentic-access
  summary_line: 120 operations · 82 acting
api_count: 2
apis:
- description: Hosted remote Model Context Protocol server that gives Claude, Antigravity, Codex and CLI agents access to the Vimmerse V2 creative tools for images, videos, audio, prompts, media, stories, workflows,
  name: Vimmerse MCP Server
  slug: vimmerse-mcp-server
- baseURL: https://api.vimmerse.net
  baseurl_source: declared
  description: APIs for creating/editing media via agent orchestration and managing sessions with comprehensive control over user requests. The Agent Orchestration enables iterative creation and editing with context
  name: Vimmerse Agent API
  slug: vimmerse-agent-api
- baseURL: https://agents.vimmerse.net
  baseurl_source: declared
  description: The Asset API from Vimmerse, for asset.
  name: Vimmerse Asset API
  slug: vimmerse-asset-api
- baseURL: https://agents.vimmerse.net
  baseurl_source: declared
  description: The Audio API from Vimmerse, for audio.
  name: Vimmerse Audio API
  slug: vimmerse-audio-api
- baseURL: https://api.vimmerse.net
  baseurl_source: declared
  description: APIs to set photobooth events.
  name: Vimmerse Event API
  slug: vimmerse-event-api
- baseURL: https://agents.vimmerse.net
  baseurl_source: declared
  description: The Image API from Vimmerse, for image.
  name: Vimmerse Image API
  slug: vimmerse-image-api
- baseURL: https://agents.vimmerse.net
  baseurl_source: declared
  description: The Media API from Vimmerse, for media.
  name: Vimmerse Media API
  slug: vimmerse-media-api
- baseURL: https://api.vimmerse.net
  baseurl_source: declared
  description: Vimmerse health checker service.
  name: Vimmerse Other API
  slug: vimmerse-other-api
- baseURL: https://api.vimmerse.net
  baseurl_source: declared
  description: APIs for getting statistics data.
  name: Vimmerse Statistics API
  slug: vimmerse-statistics-api
- baseURL: https://agents.vimmerse.net
  baseurl_source: declared
  description: The Story API from Vimmerse, for story.
  name: Vimmerse Story API
  slug: vimmerse-story-api
- baseURL: https://agents.vimmerse.net
  baseurl_source: declared
  description: The Text API from Vimmerse, for text.
  name: Vimmerse Text API
  slug: vimmerse-text-api
- baseURL: https://agents.vimmerse.net
  baseurl_source: declared
  description: The Video API from Vimmerse, for video.
  name: Vimmerse Video API
  slug: vimmerse-video-api
- baseURL: https://agents.vimmerse.net
  baseurl_source: declared
  description: The Workflow API from Vimmerse, for workflow.
  name: Vimmerse Workflow API
  slug: vimmerse-workflow-api
- baseURL: https://agents.vimmerse.net
  baseurl_source: declared
  description: The Zeroclick API from Vimmerse, for zeroclick.
  name: Vimmerse Zeroclick API
  slug: vimmerse-zeroclick-api
artifact_total: 43
common:
- group: agent
  href: https://artifacts.apis.io/vimmerse/agentic-access/vimmerse-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vimmerse-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/vimmerse/plans/vimmerse-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vimmerse-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vimmerse/rules/vimmerse-rules.yml
  title: ''
  type: Spectral
  url: rules/vimmerse-rules.yml
- group: design
  href: https://artifacts.apis.io/vimmerse/json-ld/vimmerse-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vimmerse-context.jsonld
- group: design
  href: https://artifacts.apis.io/vimmerse/vocabulary/vimmerse-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vimmerse-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vimmerse/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vimmerse/data-model/vimmerse-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vimmerse-data-model.yml
- group: design
  href: https://artifacts.apis.io/vimmerse/conventions/vimmerse-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vimmerse-conventions.yml
- group: auth
  href: https://artifacts.apis.io/vimmerse/scopes/vimmerse-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/vimmerse-scopes.yml
- group: design
  href: https://artifacts.apis.io/vimmerse/errors/vimmerse-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vimmerse-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vimmerse/conformance/vimmerse-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vimmerse-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vimmerse/llms/vimmerse-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vimmerse-llms.txt
- group: agent
  href: https://artifacts.apis.io/vimmerse/llms/vimmerse-www-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vimmerse-www-llms.txt
- group: build
  href: https://artifacts.apis.io/vimmerse/mcp/vimmerse-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/vimmerse-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/vimmerse/mcp/vimmerse-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vimmerse-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vimmerse/well-known/vimmerse-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vimmerse-well-known.yml
- group: other
  href: https://artifacts.apis.io/vimmerse/hosts/vimmerse-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vimmerse-hosts.yml
- group: build
  href: https://artifacts.apis.io/vimmerse/integrations/vimmerse-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/vimmerse-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/vimmerse/vendors/vimmerse-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vimmerse-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vimmerse/authentication/vimmerse-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vimmerse-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.vimmerse.net/
- group: auth
  href: https://artifacts.apis.io/vimmerse/security/vimmerse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vimmerse-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://vimmerse-api.redoc.ly
- group: docs
  title: ''
  type: APIReference
  url: https://vimmerse-api.redoc.ly
- group: commercial
  title: ''
  type: Pricing
  url: https://www.vimmerse.net/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.vimmerse.net/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vimmerse.net/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vimmerse.net/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.vimmerse.net/news/vimmerse-bring-best
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vimmerse/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/VimmerseInc
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@vimmerse
- group: other
  title: ''
  type: AITransparency
  url: https://www.vimmerse.net/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.vimmerse.net/privacy-policy
created: '2026-12-24'
description: Vimmerse Inc. is a Y Combinator-backed AI video workflow platform for creators, marketing agencies, event and photobooth operators, and developers. It generates and edits images, videos, speech, sound effects and music, and runs template workflows and multi-scene stories from text prompts and media URLs, priced in credits by model tier. Developers reach it through the Vimmerse REST API (X-Api-Key), a hosted remote MCP server for Claude, Codex and other agents, and an agent storefront at agents.vimmerse.net where AI agents can buy runs with x402, MPP or card payments.
image: https://www.vimmerse.net/images/og-vimmerse-20260728.jpg
json_schemas:
- name: Batch
  property_count: 43
  slug: vimmerse-batch
- name: EventCreateRequest
  property_count: 32
  slug: vimmerse-event-create-request
- name: EventUpdateRequest
  property_count: 31
  slug: vimmerse-event-update-request
- name: Idea2VideoRequest
  property_count: 13
  slug: vimmerse-idea2-video-request
- name: Images2VideoRequest
  property_count: 10
  slug: vimmerse-images2-video-request
- name: WorkflowResponse
  property_count: 26
  slug: vimmerse-sds-ju-e72-zb8vm-mbgwc46s-f0s-16802c0d27684cf3-ref1
- name: CreateMediaV2Request
  property_count: 12
  slug: vimmerse-sds-ju-e72-zb8vm-mbgwc46s-f0s-2d7154ea3285d66f-ref0
- name: Images2VideoRequest
  property_count: 10
  slug: vimmerse-sds-ju-e72-zb8vm-mbgwc46s-f0s-9b802b38641ff3df-ref0
- name: Url2VideoRequest
  property_count: 12
  slug: vimmerse-sds-ju-e72-zb8vm-mbgwc46s-f0s-de427674c9aafc90-ref0
- name: WorkflowResponse
  property_count: 26
  slug: vimmerse-sds-ju-e72-zb8vm-mbgwc46s-f0s-ead611d9b0914954-ref0
- name: Idea2VideoRequest
  property_count: 13
  slug: vimmerse-sds-ju-e72-zb8vm-mbgwc46s-f0s-ed7cc7c3f90e9467-ref0
- name: Url2VideoRequest
  property_count: 12
  slug: vimmerse-url2-video-request
jsonld:
- class_count: 120
  name: Vimmerse Context
  property_count: 86
  slug: vimmerse-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.vimmerse.net over streamable HTTP requiring OAuth; 56 tools listed.
  name: Vimmerse MCP Server
  slug: vimmerse-mcp-server
modified: '2026-12-24'
name: Vimmerse
nav: Providers
network: true
overview: 'Vimmerse publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Agent API, Asset API, Audio API, and 11 more. Tagged areas include Company, Artificial Intelligence, Video Generation, Image Generation, and Generative AI.


  The Vimmerse catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vimmerse''s developer surface includes authentication, documentation, API reference, pricing, support, YouTube channel, and 28 more developer resources.'
plans:
- name: Vimmerse Plans Pricing
  plan_count: 5
  slug: vimmerse-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Vimmerse Rate Limits
  slug: vimmerse-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Vimmerse API Rules
  rule_count: 58
  severity_counts:
    error: 45
    hint: 0
    info: 6
    warn: 7
  slug: vimmerse-rules
scopes:
- name: Vimmerse Scopes
  scope_count: 4
  slug: vimmerse-scopes
  summary_line: 4 scopes
score:
  band: developing
  composite: 47.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 17.9
      score: 35.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.87
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 74.5
    developer_ergonomics: 34.3
    discoverability: 76.7
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 35.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Vimmerse Authentication
  slug: vimmerse-authentication
  summary_line: apiKey/http/oauth2 · 6 schemes
- kind: domain-security
  name: Vimmerse Domain Security
  slug: vimmerse-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 8
skills:
- name: vimmerse-create-and-get-event
  slug: vimmerse-create-and-get-event
  url: https://artifacts.apis.io/vimmerse/skills/vimmerse-create-and-get-event.md
- name: vimmerse-create-media-video
  slug: vimmerse-create-media-video
  url: https://artifacts.apis.io/vimmerse/skills/vimmerse-create-media-video.md
- name: vimmerse-create-media
  slug: vimmerse-create-media
  url: https://artifacts.apis.io/vimmerse/skills/vimmerse-create-media.md
- name: vimmerse-create-storyboard
  slug: vimmerse-create-storyboard
  url: https://artifacts.apis.io/vimmerse/skills/vimmerse-create-storyboard.md
- name: vimmerse-generate-image
  slug: vimmerse-generate-image
  url: https://artifacts.apis.io/vimmerse/skills/vimmerse-generate-image.md
- name: vimmerse-idea-to-story-video
  slug: vimmerse-idea-to-story-video
  url: https://artifacts.apis.io/vimmerse/skills/vimmerse-idea-to-story-video.md
- name: vimmerse-manage-agent-session
  slug: vimmerse-manage-agent-session
  url: https://artifacts.apis.io/vimmerse/skills/vimmerse-manage-agent-session.md
- name: vimmerse-run-workflow-template
  slug: vimmerse-run-workflow-template
  url: https://artifacts.apis.io/vimmerse/skills/vimmerse-run-workflow-template.md
slug: vimmerse
tags:
- Company
- Artificial Intelligence
- Video Generation
- Image Generation
- Generative AI
- Audio
- MCP
- Agentic Commerce
- Media
website: https://www.vimmerse.net/
---
