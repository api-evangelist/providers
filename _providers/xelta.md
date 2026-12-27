---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    markdown_negotiation: true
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
  score: 28.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Xelta's REST API — 74 operations across seven tags (Auth, Models, Site Scan / Brand DNA, Community, Upload, Asset History, Contact) described by an OpenAPI 3.0.0 document served live at https://api.xe
  name: Xelta AI Platform API
  slug: xelta-ai-platform-api
- description: 'Hosted, remote Model Context Protocol server — Xelta''s documented agent surface, reached at a single streamable-HTTP /mcp endpoint. Probed live 2026-09-01: a JSON-RPC tools/list returns HTTP 401 inval'
  name: Xelta MCP Server
  slug: xelta-mcp-server
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/xelta/security/xelta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xelta-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xelta.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://xelta.ai/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://xelta.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://xelta.ai/login
- group: operate
  title: ''
  type: Support
  url: https://xelta.ai/contact
- group: operate
  title: ''
  type: FAQ
  url: https://xelta.ai/faqs
- group: company
  title: ''
  type: Blog
  url: https://xelta.ai/blogs
- group: operate
  title: ''
  type: PressReleases
  url: https://xelta.ai/press-releases
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xelta.ai/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xelta.ai/privacy-policy
- group: other
  title: ''
  type: Refund
  url: https://xelta.ai/refund
- group: company
  title: ''
  type: About
  url: https://xelta.ai/about-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/thexelta/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@XeltaAI
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/theXelta/
- group: agent
  href: https://artifacts.apis.io/xelta/llms/xelta-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xelta-llms.txt
- group: agent
  href: https://artifacts.apis.io/xelta/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/xelta/terms/xelta-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/xelta-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/xelta/privacy/xelta-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/xelta-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/xelta/eligibility/xelta-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/xelta-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/xelta/ai-preferences/xelta-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/xelta-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/xelta/data-license/xelta-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/xelta-data-license.yml
created: '2026-08-31'
description: 'Xelta AI Studio is a credit-based generative-AI creative platform from Xelta Pvt Ltd, unifying 90+ third-party models (FAL, BytePlus, OpenAI, Google, HuggingFace, Replicate) behind one account for image generation, video and micro-drama production, voice and dubbing, website building, and marketing/ad automation. It ships THREE distinct developer surfaces that barely acknowledge one another: a hosted OAuth 2.1 MCP server at mcp.xelta.ai (the company''s documented agent surface, with five first-party Agent Skills published to npm), a 74-operation REST API at api.xelta.ai whose OpenAPI 3.0.0 is served live but linked from nowhere, and an llms.txt site guide that mentions neither. The REST API covers auth, model discovery and generation, uploads, asset history, a community gallery and a Brand DNA / campaign engine; the MCP server covers generation and website building. Not one MCP tool maps to a REST operation.'
image: https://xelta.ai/og-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.xelta.ai over HTTP.
  name: Xelta - Create Images, Videos & More with Generative AI MCP Server
  slug: xelta
modified: '2026-09-01'
name: Xelta - Create Images, Videos & More with Generative AI
nav: Providers
network: true
overview: 'Xelta - Create Images, Videos & More with Generative AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AI Image, AI Video, AI Audio, Generative AI, and Video Editing.


  Xelta - Create Images, Videos & More with Generative AI''s developer surface includes documentation, pricing, support, FAQ, engineering blog, YouTube channel, and 17 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 17.9
      score: 14.1
      weight: 0.15
    base: 22.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.98
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 76.7
    operational_transparency: 0.0
  previous_composite: 22.0
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/xelta/xelta-2026-09-02T171111.png
security:
- kind: domain-security
  name: Xelta - Create Images, Videos & More with Generative AI Domain Security
  slug: xelta-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: xelta-generate
  slug: xelta-generate
  url: https://artifacts.apis.io/xelta/skills/xelta-generate.md
- name: xelta-image-to-prompt
  slug: xelta-image-to-prompt
  url: https://artifacts.apis.io/xelta/skills/xelta-image-to-prompt.md
- name: xelta-prompt-enhance
  slug: xelta-prompt-enhance
  url: https://artifacts.apis.io/xelta/skills/xelta-prompt-enhance.md
- name: xelta-real-estate
  slug: xelta-real-estate
  url: https://artifacts.apis.io/xelta/skills/xelta-real-estate.md
- name: xelta-websites
  slug: xelta-websites
  url: https://artifacts.apis.io/xelta/skills/xelta-websites.md
slug: xelta
tags:
- AI Image
- AI Video
- AI Audio
- Generative AI
- Video Editing
- Marketing Ads
- Social Automation
- MCP
- Agent-Native
- Content Creation
- Video Generation
- Creative Tools
- Marketing Automation
- Social Media Content
- Website Builder
- Credit-based Pricing
website: https://xelta.ai/
---
