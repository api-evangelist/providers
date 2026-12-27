---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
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
    mcp_registry_listing: hosted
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
  score: 31.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Hosted, OAuth-secured Model Context Protocol server that lets supported AI assistants work inside Martini projects using the signed-in user''s account permissions — browse projects, canvases, subjects '
  name: Martini MCP Connector
  slug: martini-mcp-connector
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/martini/plans/martini-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/martini-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.martini.film/blog
- group: company
  title: ''
  type: Website
  url: https://www.martini.film/
- group: docs
  title: ''
  type: Documentation
  url: https://www.martini.film/docs/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://www.martini.film/docs/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://www.martini.film/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.martini.film/waitlist
- group: start
  title: ''
  type: Login
  url: https://www.martini.film/login
- group: operate
  title: ''
  type: Support
  url: https://www.martini.film/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.martini.film/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.martini.film/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/martini-film
- group: other
  title: ''
  type: Download
  url: https://www.martini.film/download
- group: agent
  href: https://artifacts.apis.io/martini/mcp/martini-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/martini-mcp.yml
- group: agent
  href: https://artifacts.apis.io/martini/llms/martini-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/martini-llms.txt
- group: agent
  href: https://artifacts.apis.io/martini/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/martini/authentication/martini-authentication.yml
  title: ''
  type: Authentication
  url: authentication/martini-authentication.yml
- group: design
  href: https://artifacts.apis.io/martini/conformance/martini-conformance.yml
  title: ''
  type: Conformance
  url: conformance/martini-conformance.yml
- group: auth
  title: ''
  type: Security
  url: https://www.martini.film/security
- group: auth
  href: https://artifacts.apis.io/martini/security/martini-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/martini-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/martini/security/martini-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/martini-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/martini/terms/martini-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/martini-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/martini/privacy/martini-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/martini-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/martini/eligibility/martini-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/martini-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/martini/ai-preferences/martini-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/martini-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/martini/data-license/martini-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/martini-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/martini-film/skills
created: '2026-07-17'
description: Martini is a collaborative, AI-native filmmaking platform — "Figma for filmmaking" — that lets teams generate, direct, and edit AI video in real time and export to professional editing software (Adobe Premiere Pro, DaVinci Resolve) via XML. Filmmakers compose shots with virtual camera control, keep characters consistent across shots using reusable Subjects, and generate footage across leading models (Google Veo 3.1, Kling 3.0 Pro, OpenAI Sora 2, MiniMax Hailuo 02, ByteDance Seedance, Nano Banana Pro, Flux 2). Its developer surface is a hosted, OAuth-secured Model Context Protocol (MCP) connector at https://www.martini.film/mcp that lets AI assistants (Claude Desktop/Code, Gemini CLI, ChatGPT, Cursor) browse projects, organize canvases and subjects, upload references, and run approved generation inside a user's own account. Martini also publishes open Agent Skills on GitHub, including a Blender-to-Martini camera-faithful handoff. Built by C47 Inc.; Y Combinator Winter 2026.
image: https://www.martini.film/marketing/uisample-3.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.martini.film over HTTP requiring OAuth; 22 tools listed.
  name: Martini MCP Server
  slug: martini
modified: '2026-10-06'
name: Martini
nav: Providers
network: true
overview: 'Martini is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Video, Filmmaking, and Generative AI.


  Martini''s developer surface includes engineering blog, documentation, API reference, pricing, signup flow, support, authentication, and 20 more developer resources.'
plans:
- name: Martini Plans Pricing
  plan_count: 5
  slug: martini-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.75
      facet: regulatory
      mean: 17.9
      score: 22.9
      weight: 0.15
    base: 24.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.93
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 24.9
  provenance:
    conformance: derived
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 22.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/martini/martini-2026-07-25T230407.png
security:
- kind: authentication
  name: Martini Authentication
  slug: martini-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Martini Domain Security
  slug: martini-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Martini Vulnerability Disclosure
  slug: martini-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 2
skills:
- name: blender-to-martini
  slug: martini-blender-to-martini
  url: https://artifacts.apis.io/martini/skills/martini-blender-to-martini.md
- name: martini-skills
  slug: martini-films
  url: https://artifacts.apis.io/martini/skills/martini-films.md
slug: martini
tags:
- Company
- Artificial Intelligence
- Video
- Filmmaking
- Generative AI
- Creative Tools
- MCP
- Agents
- Collaboration
- Media Production
website: https://www.martini.film/
---
