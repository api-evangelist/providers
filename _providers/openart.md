---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
  score: 30.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'OpenArt''s remote Model Context Protocol server, letting AI agents generate and edit images and video, discover models, manage the library and projects, and check account credits — authorized with the '
  name: OpenArt MCP Server
  slug: openart-mcp-server
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/openart/mcp/openart-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/openart-mcp.yml
- group: auth
  href: https://artifacts.apis.io/openart/authentication/openart-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openart-authentication.yml
- group: auth
  href: https://artifacts.apis.io/openart/scopes/openart-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/openart-scopes.yml
- group: agent
  href: https://artifacts.apis.io/openart/well-known/openart-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openart-well-known.yml
- group: design
  href: https://artifacts.apis.io/openart/conformance/openart-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openart-conformance.yml
- group: design
  href: https://artifacts.apis.io/openart/conventions/openart-conventions.yml
  title: ''
  type: Conventions
  url: conventions/openart-conventions.yml
- group: agent
  href: https://artifacts.apis.io/openart/llms/openart-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openart-llms.txt
- group: auth
  href: https://artifacts.apis.io/openart/security/openart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openart-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://openart.ai/mcp
- group: operate
  title: ''
  type: Support
  url: https://openart.ai/general_faq
- group: company
  title: ''
  type: Blog
  url: https://openart.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/openart-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://openart.ai/suite/pricing
- group: start
  title: ''
  type: SignUp
  url: https://openart.ai/home
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openart.ai/suite/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openart.ai/privacy
- group: company
  title: ''
  type: Website
  url: https://openart.ai/
- group: commercial
  href: https://artifacts.apis.io/openart/terms/openart-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/openart-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/openart/privacy/openart-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/openart-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/openart/eligibility/openart-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/openart-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/openart/ai-preferences/openart-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/openart-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/openart/data-license/openart-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/openart-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/openart-ai/skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://openart.ai/.well-known/agent-skills/index.json
created: '2026-07-17'
description: OpenArt is an all-in-one AI creation platform for generating and editing images, video, audio, and 3D content from a single workspace. It aggregates leading generative models (Seedance, Google Veo, Sora, GPT Image, Kling and others) and adds tools for consistent character creation, world-building, motion and camera control, relighting, background replacement, and cinematic storytelling for creators, brands, and studios. OpenArt exposes its capabilities to AI agents through a hosted remote Model Context Protocol (MCP) server at https://mcp.openart.ai/mcp, authorized with OAuth 2.0 (PKCE + Dynamic Client Registration, scope full_access); it does not publish a conventional REST API. OpenArt was added to the API Evangelist network as a portfolio company of Canaan Partners and DCM Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openart.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.openart.ai over HTTP.
  name: Openart MCP Server
  slug: openart
modified: '2026-07-20'
name: Openart
nav: Providers
network: true
overview: 'Openart is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Generative AI, Image Generation, and Video Generation.


  Openart''s developer surface includes authentication, documentation, support, engineering blog, pricing, signup flow, and 18 more developer resources.'
random_paper: 1
scopes:
- name: Openart Scopes
  scope_count: 1
  slug: openart-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.35
      facet: regulatory
      mean: 17.9
      score: 20.2
      weight: 0.15
    base: 16.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.21
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 17.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/openart/openart-2026-08-07T190531.png
security:
- kind: authentication
  name: Openart Authentication
  slug: openart-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Openart Domain Security
  slug: openart-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: openart
tags:
- Company
- Artificial Intelligence
- Generative AI
- Image Generation
- Video Generation
- Creative Tools
- MCP
website: https://openart.ai/
---
