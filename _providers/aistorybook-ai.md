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
- description: Remote Model Context Protocol server (Streamable HTTP) that lets an AI assistant write an age-appropriate picture-book story, illustrate it page by page with the same hero, narrate it, and read back b
  name: AI Storybook MCP Server
  slug: aistorybook-ai-mcp-server
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/aistorybook-ai/plans/aistorybook-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aistorybook-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aistorybook-ai/conventions/aistorybook-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aistorybook-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/aistorybook-ai/authentication/aistorybook-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aistorybook-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aistorybook-ai/scopes/aistorybook-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aistorybook-ai-scopes.yml
- group: agent
  href: https://artifacts.apis.io/aistorybook-ai/llms/aistorybook-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aistorybook-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/aistorybook-ai/mcp/aistorybook-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aistorybook-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aistorybook-ai/well-known/aistorybook-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aistorybook-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/aistorybook-ai/hosts/aistorybook-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aistorybook-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/aistorybook-ai/integrations/aistorybook-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/aistorybook-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aistorybook-ai/vendors/aistorybook-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aistorybook-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aistorybook-ai/security/aistorybook-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aistorybook-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aistorybook.ai
- group: docs
  title: ''
  type: Documentation
  url: https://aistorybook.ai/llms.txt
- group: docs
  title: ''
  type: Documentation
  url: https://aistorybook.ai/mcp-server
- group: company
  title: ''
  type: Blog
  url: https://aistorybook.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://aistorybook.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aistorybook.ai/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://aistorybook.ai/sign-up
- group: operate
  title: ''
  type: Support
  url: https://aistorybook.ai/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aistorybook.ai/terms-of-service
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://aistorybook.ai/privacy-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://aistorybook.ai/acceptable-use
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://aistorybook.ai/mcp
  - status: 200
    url: https://aistorybook.ai
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'AI Storybook (aistorybook.ai) writes and illustrates children''s picture books for parents, teachers and other adults: name a hero, pick a theme, age band and art style, and the studio writes the story with Gemini 3 Flash, draws every page from the cover with Nano Banana 2.1 or GPT Image 2 so the hero stays consistent, narrates it with ElevenLabs and prints it at home. Its agent surface is a remote MCP server (Streamable HTTP, OAuth 2.1) that lets Claude, ChatGPT, Cursor and other assistants quote prices, write, illustrate and narrate books on the user''s credit-based account.'
image: https://aistorybook.ai/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at aistorybook.ai over streamable HTTP requiring OAuth; 7 tools listed.
  name: AI Storybook MCP Server
  slug: ai-aistorybook-mcp
- description: ''
  name: AI Storybook MCP Server
  slug: server-card
modified: '2026-12-24'
name: AI Storybook
nav: Providers
network: true
overview: 'AI Storybook is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Children''s Books, Storytelling, and Image Generation.


  AI Storybook''s developer surface includes authentication, documentation, engineering blog, pricing, signup flow, support, and 16 more developer resources.'
plans:
- name: AI Storybook Plans Pricing
  plan_count: 9
  slug: aistorybook-ai-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: AI Storybook Rate Limits
  slug: aistorybook-ai-rate-limits
scopes:
- name: AI Storybook Scopes
  scope_count: 4
  slug: aistorybook-ai-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.7
      facet: regulatory
      mean: 18.4
      score: 29.7
      weight: 0.15
    base: 25.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.12
  coverage:
    artifact_dirs: 13
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 29.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: AI Storybook Authentication
  slug: aistorybook-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AI Storybook Domain Security
  slug: aistorybook-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aistorybook-ai
tags:
- Company
- Artificial Intelligence
- Children's Books
- Storytelling
- Image Generation
- Text-to-Speech
- MCP
- Education
website: https://aistorybook.ai
---
