---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: true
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote streamable-HTTP MCP server (registry name ai.adplay/research) that searches the AdPlay.ai Ad Library of Facebook and Instagram ads, tracks competitor brands, reads Meta, TikTok and Google ad re
  name: AdPlay Research MCP Server
  slug: adplay-research-mcp
- description: Remote streamable-HTTP MCP server (registry name ai.adplay/maker) that makes image ads, video ads and voiceovers on a chosen image or video model, or from your own photos and videos, and saves them as
  name: AdPlay Maker MCP Server
  slug: adplay-maker-mcp
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/adplay-ai/rate-limits/adplay-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/adplay-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/adplay-ai/plans/adplay-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adplay-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/adplay-ai/changelog/adplay-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/adplay-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/adplay-ai/conventions/adplay-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/adplay-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/adplay-ai/authentication/adplay-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adplay-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/adplay-ai/scopes/adplay-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/adplay-ai-scopes.yml
- group: agent
  href: https://artifacts.apis.io/adplay-ai/llms/adplay-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adplay-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/adplay-ai/mcp/adplay-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/adplay-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/adplay-ai/well-known/adplay-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adplay-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/adplay-ai/hosts/adplay-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/adplay-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/adplay-ai/integrations/adplay-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/adplay-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/adplay-ai/vendors/adplay-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/adplay-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/adplay-ai/security/adplay-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adplay-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://adplay.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://adplay.ai/learn
- group: start
  title: ''
  type: GettingStarted
  url: https://adplay.ai/learn/start-here
- group: operate
  title: ''
  type: Support
  url: https://adplay.ai/learn/get-help
- group: company
  title: ''
  type: Blog
  url: https://adplay.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://adplay.ai/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.adplay.ai/users/signup
- group: start
  title: ''
  type: Login
  url: https://app.adplay.ai/users/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.adplay.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.adplay.ai/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://adplay.ai/updates
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://app.adplay.ai/privacy-policy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.adplay.ai/mcp
  - status: 200
    url: https://adplay.ai/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: AdPlay.ai is an AI ad platform for marketers, operated by ADPLAY AI SDN. BHD. (Malaysia). It researches winning Facebook and Instagram ads in its Ad Library, tracks competitor brands, makes image and video ads and voiceovers with AI, launches them on Meta, TikTok and Google, and reads the results, with a person approving every change to an ad account. It exposes the platform to agents through two remote OAuth-protected MCP servers, AdPlay Research and AdPlay Maker, listed in the official MCP Registry and usable from Claude, ChatGPT or any assistant that can add a remote MCP server.
image: https://adplay.ai/images/site/new/link-preview.jpg
layout: provider
mcp_servers:
- description: AdPlay.ai publishes two remote MCP servers behind one OAuth sign-in. AdPlay Research searches the AdPlay.ai Ad Library of Facebook and Instagram ads, tracks competitor brands, reads Meta, TikTok and G
  name: AdPlay.ai MCP servers
  slug: adplay-ai-mcp-servers
modified: '2026-12-24'
name: AdPlay.ai
nav: Providers
network: true
overview: 'AdPlay.ai is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Advertising, Ad Library, Competitor Tracking, AI Ad Generation, and Video Editing.


  AdPlay.ai''s developer surface includes changelog, authentication, documentation, getting-started guide, support, engineering blog, pricing, and 18 more developer resources.'
plans:
- name: AdPlay.ai Plans Pricing
  plan_count: 4
  slug: adplay-ai-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 3
  name: AdPlay.ai Rate Limits
  slug: adplay-ai-rate-limits
scopes:
- name: AdPlay.ai Scopes
  scope_count: 7
  slug: adplay-ai-scopes
  summary_line: 7 scopes
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.46
      facet: regulatory
      mean: 18.4
      score: 28.1
      weight: 0.15
    base: 33.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.77
  coverage:
    artifact_dirs: 15
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 42.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: AdPlay.ai Authentication
  slug: adplay-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AdPlay.ai Domain Security
  slug: adplay-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: adplay-ai
tags:
- Advertising
- Ad Library
- Competitor Tracking
- AI Ad Generation
- Video Editing
- Marketing
- MCP
- Meta Ads
- TikTok Ads
- Google Ads
website: https://adplay.ai/
---
