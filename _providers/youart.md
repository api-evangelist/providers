---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted, OAuth-secured Model Context Protocol (MCP) server that gives AI agents access to YouArt's catalog of 60+ image, video, audio, and TTS models plus its node-based workflow builder, asset library
  name: YouArt MCP & Model Platform
  slug: youart-mcp-model-platform
artifact_total: 4
common:
- group: company
  title: ''
  type: Blog
  url: https://youart.ai/blog
- group: auth
  href: https://artifacts.apis.io/youart/security/youart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/youart-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://youart.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://youart.ai/mcp
- group: docs
  title: ''
  type: Documentation
  url: https://youart.ai/model
- group: docs
  title: ''
  type: APIReference
  url: https://youart.ai/model
- group: commercial
  title: ''
  type: Pricing
  url: https://youart.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://youart.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://youart.ai/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://youart.typeform.com/enterprise
- group: agent
  href: https://artifacts.apis.io/youart/mcp/youart-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/youart-mcp.yml
- group: agent
  href: https://artifacts.apis.io/youart/llms/youart-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/youart-llms.txt
- group: auth
  href: https://artifacts.apis.io/youart/authentication/youart-authentication.yml
  title: ''
  type: Authentication
  url: authentication/youart-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/youart/terms/youart-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/youart-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/youart/privacy/youart-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/youart-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/youart/eligibility/youart-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/youart-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/youart/ai-preferences/youart-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/youart-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/youart/data-license/youart-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/youart-data-license.yml
created: '2026-07-17'
description: YouArt is an all-in-one AI creative studio out of Y Combinator (founded 2025, San Francisco), positioned as "Patreon for AI Originals." It lets creators browse and run 60+ leading image, video, audio, and text-to-speech models — GPT Image 2, Nano Banana, Seedream, Sora 2, Kling, Veo 3, ElevenLabs v3, Suno — or compose them into multi-model, node-based creative workflows on a canvas. Agents and developers connect over a hosted, OAuth-secured Model Context Protocol (MCP) server to generate images, video, and audio and assemble workflows from chat, sharing the same account, credits, and projects as the web application. Creators can also launch original AI films and series, get funded directly by fans, and earn subscription revenue.
image: https://youart.ai/opengraph-image.png
layout: provider
mcp_servers:
- description: Hosted Model Context Protocol server for YouArt. Lets AI clients generate and edit images, create video and audio, and assemble multi-model creative workflows using the same YouArt account, credits, a
  name: Youart MCP Server
  slug: youart
modified: '2026-10-06'
name: Youart
nav: Providers
network: true
overview: 'Youart is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Generative AI, Image Generation, and Video Generation.


  Youart''s developer surface includes engineering blog, documentation, API reference, pricing, support, authentication, and 12 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 17.9
      score: 13.1
      weight: 0.15
    base: 23.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.76
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 22.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/youart/youart-2026-09-02T171325.png
security:
- kind: authentication
  name: Youart Authentication
  slug: youart-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Youart Domain Security
  slug: youart-domain-security
  summary_line: TLSv1.3 · DMARC
slug: youart
tags:
- Company
- Artificial Intelligence
- Generative AI
- Image Generation
- Video Generation
- Text-to-Speech
- Creative Tools
- MCP
- AI Agents
- Y Combinator
website: https://youart.ai
---
