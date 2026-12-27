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
- description: 'Remote MCP server (Streamable HTTP) for making AI dog and cat portraits from chat: upload photos, save pet cards, paint portraits in a chosen style, upscale to 4K print files, make living portraits an'
  name: bowwowbattle.com MCP Server
  slug: mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/bowwowbattle-com/plans/bowwowbattle-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bowwowbattle-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bowwowbattle-com/conventions/bowwowbattle-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bowwowbattle-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/bowwowbattle-com/authentication/bowwowbattle-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bowwowbattle-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bowwowbattle-com/scopes/bowwowbattle-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bowwowbattle-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/bowwowbattle-com/conformance/bowwowbattle-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bowwowbattle-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bowwowbattle-com/llms/bowwowbattle-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bowwowbattle-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/bowwowbattle-com/mcp/bowwowbattle-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bowwowbattle-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bowwowbattle-com/well-known/bowwowbattle-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bowwowbattle-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/bowwowbattle-com/hosts/bowwowbattle-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/bowwowbattle-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/bowwowbattle-com/vendors/bowwowbattle-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/bowwowbattle-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bowwowbattle-com/security/bowwowbattle-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bowwowbattle-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bowwowbattle.com
- group: docs
  title: ''
  type: Documentation
  url: https://bowwowbattle.com/mcp-server
- group: commercial
  title: ''
  type: Pricing
  url: https://bowwowbattle.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://bowwowbattle.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bowwowbattle.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bowwowbattle.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://bowwowbattle.com/sign-up?callbackUrl=%2F%23studio
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://bowwowbattle.com/privacy-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://bowwowbattle.com/acceptable-use
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://bowwowbattle.com/mcp
  - status: 200
    url: https://bowwowbattle.com
  reason: partner-login
  state: gated
created: '2026-12-24'
description: bowwowbattle.com is an independent AI pet portrait studio that turns 1 to 3 photos of a dog or cat into royal, Renaissance, watercolor, cartoon and other styled portraits, with 4K print files, 4-second living portraits and battle cards. It runs a remote MCP server (Streamable HTTP, OAuth 2.1 with PKCE, or API keys on higher plans) so assistants such as Claude, ChatGPT, Cursor and VS Code can make portraits with the user's own credits.
image: https://bowwowbattle.com/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at bowwowbattle.com over streamable HTTP requiring OAuth; 12 tools listed.
  name: bowwowbattle.com MCP server
  slug: com-bowwowbattle-mcp
modified: '2026-12-24'
name: bowwowbattle.com
nav: Providers
network: true
overview: 'bowwowbattle.com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Image Generation, Pets, and MCP.


  bowwowbattle.com''s developer surface includes authentication, documentation, pricing, support, signup flow, and 15 more developer resources.'
plans:
- name: bowwowbattle.com Plans Pricing
  plan_count: 7
  slug: bowwowbattle-com-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: bowwowbattle.com Rate Limits
  slug: bowwowbattle-com-rate-limits
scopes:
- name: bowwowbattle.com Scopes
  scope_count: 4
  slug: bowwowbattle-com-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.25
      facet: regulatory
      mean: 17.9
      score: 32.9
      weight: 0.15
    base: 27.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.39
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
    developer_ergonomics: 25.6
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
    score: 32.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: bowwowbattle.com Authentication
  slug: bowwowbattle-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: bowwowbattle.com Domain Security
  slug: bowwowbattle-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bowwowbattle-com
tags:
- Company
- Artificial Intelligence
- Image Generation
- Pets
- MCP
- Consumer
- Generative AI
website: https://bowwowbattle.com
---
