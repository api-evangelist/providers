---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 1
  name: Hourone Agentic Access
  operation_count: 26
  slug: hourone-agentic-access
  summary_line: 26 operations · 15 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.makereals.com/api/v1
  baseurl_source: declared
  description: The general API from Hourone — 3 operation(s) for general.
  name: Hourone General API
  slug: hourone-general-api
- baseURL: https://api.makereals.com/api/v1
  baseurl_source: declared
  description: The keys API from Hourone — 2 operation(s) for keys.
  name: Hourone Keys API
  slug: hourone-keys-api
- baseURL: https://api.makereals.com/api/v1
  baseurl_source: declared
  description: The playground API from Hourone — 4 operation(s) for playground.
  name: Hourone Playground API
  slug: hourone-playground-api
- baseURL: https://api.makereals.com/api/v1
  baseurl_source: declared
  description: The videos API from Hourone — 4 operation(s) for videos.
  name: Hourone Videos API
  slug: hourone-videos-api
- baseURL: https://api.makereals.com/api/v1
  baseurl_source: declared
  description: The voice-preview API from Hourone — 2 operation(s) for voice-preview.
  name: Hourone Voice Preview API
  slug: hourone-voice-preview-api
- baseURL: https://api.makereals.com/api/v1
  baseurl_source: declared
  description: The webhook API from Hourone — 5 operation(s) for webhook.
  name: Hourone Webhook API
  slug: hourone-webhook-api
artifact_total: 21
asyncapis:
- description: Outbound webhook notifications for video processing lifecycle. Hour One POSTs a signed JSON payload to your registered endpoint when a video finishes rendering or fails. Each request carries an x-hour
  name: Hour One (MakeReals) Webhooks
  slug: hourone-webhooks-asyncapi
- description: ''
  name: Hourone Webhooks
  slug: hourone-webhooks
collections:
- collection_type: open
  name: sizzle-server general API
  slug: open-hourone-general-api
- collection_type: open
  name: sizzle-server general keys API
  slug: open-hourone-keys-api
- collection_type: open
  name: sizzle-server general playground API
  slug: open-hourone-playground-api
- collection_type: open
  name: sizzle-server general videos API
  slug: open-hourone-videos-api
- collection_type: open
  name: sizzle-server general webhook API
  slug: open-hourone-webhook-api
common:
- group: auth
  href: https://artifacts.apis.io/hourone/security/hourone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hourone-domain-security.yml
- group: other
  href: https://artifacts.apis.io/hourone/capabilities/hourone-capability-edges.yml
  title: Hourone Business Capability Map
  type: CapabilityMap
  url: capabilities/hourone-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://hourone.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hourone.gitbook.io/api-docs
- group: docs
  title: ''
  type: Documentation
  url: https://hourone.gitbook.io/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://hourone.gitbook.io/api-docs/reference/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://hourone.gitbook.io/api-docs/blueprint-quick-start
- group: operate
  title: ''
  type: Support
  url: https://help.hourone.ai/hc/en-us/categories/8918170914449-Hour-One
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hourone-ai
- group: start
  title: ''
  type: SignUp
  url: https://app.hourone.ai
- group: docs
  href: https://artifacts.apis.io/hourone/openapi/_original/hourone-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/hourone-openapi-original.json
- group: auth
  href: https://artifacts.apis.io/hourone/authentication/hourone-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hourone-authentication.yml
- group: agent
  href: https://artifacts.apis.io/hourone/agentic-access/hourone-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hourone-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/hourone/asyncapi/hourone-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hourone-webhooks.yml
- group: design
  href: https://artifacts.apis.io/hourone/conventions/hourone-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hourone-conventions.yml
- group: design
  href: https://artifacts.apis.io/hourone/errors/hourone-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hourone-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hourone/lifecycle/hourone-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hourone-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hourone/conformance/hourone-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hourone-conformance.yml
- group: design
  href: https://artifacts.apis.io/hourone/data-model/hourone-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hourone-data-model.yml
- group: agent
  href: https://artifacts.apis.io/hourone/mcp/hourone-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/hourone-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hourone/llms/hourone-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hourone-llms.txt
- group: other
  href: https://artifacts.apis.io/hourone/overlays/hourone-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hourone-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/hourone/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  href: https://artifacts.apis.io/hourone/asyncapi/hourone-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/hourone-webhooks-asyncapi.yml
created: '2026-07-17'
description: Hour One (developer surface "MakeReals") is an AI video-generation platform that turns text, scripts and data into studio-quality videos fronted by lifelike AI presenters (characters) and text-to-speech voices. Its REST API lets developers create videos programmatically two ways — from a Blueprint (an existing HourOne studio project/template) or Dynamically (scenes built from scratch with media, text, palette, character and voice) — preview voices, generate multi-language subtitles, pull usage analytics, manage API keys, and subscribe to video.ready / video.failed webhooks. The API is asynchronous (create, then poll by id or receive a signed webhook) and authenticates with a single api-key header. Common uses include personalized video at scale, L&D and training content, CRM/LMS automation, and localized marketing video. Hour One is a portfolio company of Kindred Ventures.
image: https://hourone.ai/
layout: provider
modified: '2026-08-08'
name: Hourone
nav: Providers
network: true
overview: 'Hourone publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including General API, Keys API, Playground API, and 3 more. Tagged areas include Company, Artificial Intelligence, Video, Video Generation, and Generative AI.


  The Hourone catalog on APIs.io includes 2 event-driven AsyncAPI specifications and 1 Spectral governance ruleset.


  Hourone''s developer surface includes documentation, API reference, getting-started guide, support, signup flow, authentication, and 18 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Hourone API Rules
  rule_count: 50
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 6
  slug: hourone-rules
score:
  band: thin
  composite: 35.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.06
      facet: regulatory
      mean: 17.9
      score: 10.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.67
  coverage:
    artifact_dirs: 26
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 5.3
    contract_governance: 18.2
    contract_quality: 59.0
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 35.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hourone/hourone-2026-07-25T221530.png
security:
- kind: authentication
  name: Hourone Authentication
  slug: hourone-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Hourone Domain Security
  slug: hourone-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Create a video from a Blueprint and wait for it
  slug: hourone-create-video-from-blueprint
  url: https://artifacts.apis.io/hourone/skills/hourone-create-video-from-blueprint.md
- name: Preview a voice, then build a dynamic video
  slug: hourone-dynamic-video-with-voice-preview
  url: https://artifacts.apis.io/hourone/skills/hourone-dynamic-video-with-voice-preview.md
- name: Preview a voice then generate a dynamic video with subtitles
  slug: hourone-preview-voice-and-generate
  url: https://artifacts.apis.io/hourone/skills/hourone-preview-voice-and-generate.md
- name: Subscribe to video webhooks and verify signatures
  slug: hourone-subscribe-webhooks
  url: https://artifacts.apis.io/hourone/skills/hourone-subscribe-webhooks.md
slug: hourone
tags:
- Company
- Artificial Intelligence
- Video
- Video Generation
- Generative AI
- AI Avatars
- Text-to-Speech
- Media
- Content Creation
- Webhook
website: https://hourone.ai/
---
