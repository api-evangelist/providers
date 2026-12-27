---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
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
  score: 27.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server that lets an AI assistant list options, write a story, draw characters, render a narrated story video, make series episodes, poll a run and read the credit balance on
  name: Story Video MCP Server
  slug: story-video-mcp
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/storyvideo-ai/rate-limits/storyvideo-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/storyvideo-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/storyvideo-ai/plans/storyvideo-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/storyvideo-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/storyvideo-ai/conventions/storyvideo-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/storyvideo-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/storyvideo-ai/authentication/storyvideo-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/storyvideo-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/storyvideo-ai/scopes/storyvideo-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/storyvideo-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/storyvideo-ai/conformance/storyvideo-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/storyvideo-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/storyvideo-ai/llms/storyvideo-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/storyvideo-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/storyvideo-ai/mcp/storyvideo-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/storyvideo-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/storyvideo-ai/mcp/storyvideo-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/storyvideo-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/storyvideo-ai/well-known/storyvideo-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/storyvideo-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/storyvideo-ai/hosts/storyvideo-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/storyvideo-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/storyvideo-ai/vendors/storyvideo-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/storyvideo-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/storyvideo-ai/security/storyvideo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/storyvideo-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://storyvideo.ai
- group: docs
  title: ''
  type: Documentation
  url: https://storyvideo.ai/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://storyvideo.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://storyvideo.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://storyvideo.ai/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://storyvideo.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://storyvideo.ai/privacy-policy
- group: other
  title: ''
  type: AITransparency
  url: https://storyvideo.ai/acceptable-use
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://storyvideo.ai/privacy-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://storyvideo.ai/acceptable-use
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://storyvideo.ai/mcp
  - status: 200
    url: https://storyvideo.ai
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Story Video (storyvideo.ai) is a browser-based AI story video generator for adults who make stories for children. From a one-line idea or a pasted story it writes an age-appropriate story, draws a consistent character sheet, voices a narrator and characters, adds a music bed and read-along captions, and renders a narrated MP4 with SRT captions and an MP3. Its agent surface is a remote MCP server at https://storyvideo.ai/mcp, secured with OAuth 2.1 and PKCE, that lets assistants write stories, draw characters, render videos and check runs and credit balances; no API keys are offered.
image: https://storyvideo.ai/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at storyvideo.ai over streamable HTTP requiring OAuth; 8 tools listed.
  name: Story Video MCP server
  slug: story-video-mcp-server
modified: '2026-12-24'
name: Story Video
nav: Providers
network: true
overview: 'Story Video is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Video Generation, Storytelling, Children, and Text-to-Speech.


  Story Video''s developer surface includes authentication, documentation, engineering blog, pricing, support, and 18 more developer resources.'
plans:
- name: Story Video Plans Pricing
  plan_count: 14
  slug: storyvideo-ai-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 6
  name: Story Video Rate Limits
  slug: storyvideo-ai-rate-limits
scopes:
- name: Story Video Scopes
  scope_count: 4
  slug: storyvideo-ai-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.93
      facet: regulatory
      mean: 17.9
      score: 37.4
      weight: 0.15
    base: 29.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.13
  coverage:
    artifact_dirs: 14
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 37.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Story Video Authentication
  slug: storyvideo-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Story Video Domain Security
  slug: storyvideo-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: storyvideo-ai
tags:
- Company
- AI Video Generation
- Storytelling
- Children
- Text-to-Speech
- MCP
- Generative AI
website: https://storyvideo.ai
---
