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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP) that lets Claude, ChatGPT, Codex, Cursor, VS Code, Windsurf and other MCP clients list studio setups and models, pick a photo uploaded in the stu
  name: relightai.net MCP Server
  slug: relightai-net-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/relightai-net/plans/relightai-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/relightai-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/relightai-net/conventions/relightai-net-conventions.yml
  title: ''
  type: Conventions
  url: conventions/relightai-net-conventions.yml
- group: auth
  href: https://artifacts.apis.io/relightai-net/authentication/relightai-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/relightai-net-authentication.yml
- group: auth
  href: https://artifacts.apis.io/relightai-net/scopes/relightai-net-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/relightai-net-scopes.yml
- group: design
  href: https://artifacts.apis.io/relightai-net/conformance/relightai-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/relightai-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/relightai-net/llms/relightai-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/relightai-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/relightai-net/mcp/relightai-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/relightai-net-mcp.yml
- group: agent
  href: https://artifacts.apis.io/relightai-net/well-known/relightai-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/relightai-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/relightai-net/hosts/relightai-net-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/relightai-net-hosts.yml
- group: build
  href: https://artifacts.apis.io/relightai-net/integrations/relightai-net-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/relightai-net-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/relightai-net/vendors/relightai-net-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/relightai-net-vendors.yml
- group: auth
  href: https://artifacts.apis.io/relightai-net/security/relightai-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/relightai-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://relightai.net
- group: docs
  title: ''
  type: Documentation
  url: https://relightai.net/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://relightai.net/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://relightai.net/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://relightai.net/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://relightai.net/sign-up?callbackUrl=%2F%23editor
- group: operate
  title: ''
  type: Support
  url: https://relightai.net/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://relightai.net/terms-of-service
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://relightai.net/privacy-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://relightai.net/terms-of-service
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://relightai.net/mcp
  - status: 200
    url: https://relightai.net
  reason: partner-login
  state: gated
created: '2026-12-24'
description: relightai.net is an independent AI product photo relighting studio for small sellers. Users upload phone shots of products, pick one of eight studio lighting setups (white sweep, key light 45, top-down, rim, low key, window, colour gel, high key), choose a shadow and background, and get marketplace-ready photos relit by Nano Banana Pro or GPT Image 2, with the product's own colour restored and its label checked for warped text. Agents can drive it through a remote MCP server at https://relightai.net/mcp (Streamable HTTP, OAuth 2.1 with PKCE or API-key bearer), spending the same credits as the web studio.
image: https://relightai.net/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at relightai.net over streamable HTTP requiring OAuth; 7 tools listed.
  name: relightai.net MCP Server
  slug: net-relightai-mcp
modified: '2026-12-24'
name: relightai.net
nav: Providers
network: true
overview: 'relightai.net is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Image Generation, Product Photography, and E-Commerce.


  relightai.net''s developer surface includes authentication, documentation, engineering blog, pricing, signup flow, support, and 16 more developer resources.'
plans:
- name: relightai.net Plans Pricing
  plan_count: 7
  slug: relightai-net-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: relightai.net Rate Limits
  slug: relightai-net-rate-limits
scopes:
- name: relightai.net Scopes
  scope_count: 4
  slug: relightai-net-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.42
      facet: regulatory
      mean: 17.9
      score: 34.0
      weight: 0.15
    base: 27.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.02
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 34.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: relightai.net Authentication
  slug: relightai-net-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: relightai.net Domain Security
  slug: relightai-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: relightai-net
tags:
- Company
- Artificial Intelligence
- Image Generation
- Product Photography
- E-Commerce
- MCP
- Photo Editing
website: https://relightai.net
---
