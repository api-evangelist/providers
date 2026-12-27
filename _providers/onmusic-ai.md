---
access_model:
  confidence: high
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
  - scopes
  - security
  trial: false
  try_now: true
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
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Hosted remote MCP server (streamable HTTP) that lets an AI assistant such as Claude, ChatGPT or Cursor create songs, lyrics, voice covers, translated songs, stems and music videos in a signed-in OnMus
  name: OnMusic Studio MCP Server
  slug: onmusic-studio-mcp-server
- description: 'Free, unauthenticated remote MCP server that returns text only: song prompts for AI music models, lyric singability checks, song structures, genre and model guides, song ideas and singable-translation'
  name: OnMusic Songwriter MCP Server
  slug: onmusic-songwriter-mcp-server
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/onmusic-ai/plans/onmusic-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/onmusic-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/onmusic-ai/conventions/onmusic-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/onmusic-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/onmusic-ai/authentication/onmusic-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/onmusic-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/onmusic-ai/scopes/onmusic-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/onmusic-ai-scopes.yml
- group: agent
  href: https://artifacts.apis.io/onmusic-ai/llms/onmusic-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onmusic-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/onmusic-ai/mcp/onmusic-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/onmusic-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/onmusic-ai/well-known/onmusic-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/onmusic-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/onmusic-ai/hosts/onmusic-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/onmusic-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/onmusic-ai/integrations/onmusic-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/onmusic-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/onmusic-ai/vendors/onmusic-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/onmusic-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/onmusic-ai/packages/onmusic-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/onmusic-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/onmusic-ai/packages/onmusic-ai-packages.yml
  title: ''
  type: Packages
  url: packages/onmusic-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/onmusic-ai/security/onmusic-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onmusic-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://onmusic.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://onmusic.ai/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://help.onmusic.ai/hc/onmusic/en/categories/getting-started
- group: operate
  title: ''
  type: Support
  url: https://onmusic.ai/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.onmusic.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://onmusic.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://onmusic.ai/blogs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/onkasolutions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://onmusic.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://onmusic.ai/terms-of-service
- group: company
  title: ''
  type: About
  url: https://onmusic.ai/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://help.onmusic.ai/hc/onmusic/articles/privacy-and-your-data
- group: other
  title: ''
  type: AITransparency
  url: https://onmusic.ai/terms-of-service
created: '2026-12-24'
description: OnMusic AI is an AI music generator operated by Onka Solutions, Co. (Newark, Delaware) that makes songs with vocals from a prompt or lyrics, AI lyrics, voice covers, singable song translations, stem splits and music videos on models such as Google Lyria, ElevenLabs Music and MiniMax Music. Its developer surface is a hosted remote MCP server (OnMusic studio, OAuth sign-in, spends the account's credits) plus a free no-sign-in Songwriter MCP server, both listed in the official MCP Registry.
image: https://onmusic.ai/icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.onmusic.ai requiring OAuth; 21 tools listed.
  name: OnMusic AI MCP Server
  slug: onmusic-ai-mcp-yml
modified: '2026-12-24'
name: OnMusic AI
nav: Providers
network: true
overview: 'OnMusic AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Music, Generative AI, and Audio.


  OnMusic AI''s developer surface includes authentication, documentation, getting-started guide, support, pricing, engineering blog, and 20 more developer resources.'
plans:
- name: OnMusic AI Plans Pricing
  plan_count: 3
  slug: onmusic-ai-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: OnMusic AI Rate Limits
  slug: onmusic-ai-rate-limits
scopes:
- name: OnMusic AI Scopes
  scope_count: 3
  slug: onmusic-ai-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 17.9
      score: 29.7
      weight: 0.15
    base: 28.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.41
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 85.0
    operational_transparency: 4.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 29.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: OnMusic AI Authentication
  slug: onmusic-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: OnMusic AI Domain Security
  slug: onmusic-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: music-creation
  slug: onmusic-ai-music-creation
  url: https://artifacts.apis.io/onmusic-ai/skills/onmusic-ai-music-creation.md
slug: onmusic-ai
tags:
- Company
- Artificial Intelligence
- Music
- Generative AI
- Audio
- MCP
- Songwriting
website: https://onmusic.ai/
---
