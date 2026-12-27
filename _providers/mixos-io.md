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
    rate_limit_signal: documented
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
- description: 'Remote MCP server (streamable HTTP) that exposes the Mixos Studio command layer to AI assistants: create and edit meshes, assemble objects, assign materials, set lights and cameras, animate on a timel'
  name: Mixos Studio MCP Server
  slug: mixos-studio-mcp-server
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/mixos-io/plans/mixos-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mixos-io-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://www.mixos.io/security
- group: auth
  href: https://artifacts.apis.io/mixos-io/security/mixos-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mixos-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mixos-io/authentication/mixos-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mixos-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mixos-io/scopes/mixos-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mixos-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/mixos-io/llms/mixos-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mixos-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/mixos-io/mcp/mixos-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mixos-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mixos-io/well-known/mixos-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mixos-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/mixos-io/hosts/mixos-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mixos-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/mixos-io/integrations/mixos-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/mixos-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mixos-io/vendors/mixos-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mixos-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mixos-io/security/mixos-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mixos-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mixos.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mixos.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mixos.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mixos.io/terms
- group: operate
  title: ''
  type: Support
  url: https://www.mixos.io/support
- group: docs
  title: ''
  type: Documentation
  url: https://www.mixos.io/learn/studio-manual
- group: learn
  title: ''
  type: Tutorials
  url: https://www.mixos.io/tutorials
- group: company
  title: ''
  type: About
  url: https://www.mixos.io/about
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/AEXEtXHvK5
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.mixos.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://www.mixos.io/privacy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://www.mixos.io/terms
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://www.mixos.io/api/mcp
  - status: 200
    url: https://mixos.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: Mixos is a browser-based 3D suite from Mixos Labs, Inc. (Delaware, based in New York) for animation, modeling, sculpting and PBR texture painting, with Studio, Paint, Mold, Motion, Games and Auto apps that run in a browser tab plus native Windows, iPhone, iPad and Android apps. Its developer surface is the Mixos Studio MCP server, a remote streamable-HTTP connector at https://www.mixos.io/api/mcp that lets Claude, ChatGPT and other MCP clients model, light, texture, animate and render scenes in a connected Studio tab, authorized with OAuth 2.0 authorization code plus PKCE and dynamic client registration.
image: https://www.mixos.io/opengraph-image-12o0cb?a5dc717de7a3ecfe
layout: provider
mcp_servers:
- description: Model, light, texture and render 3D scenes in your open Mixos Studio browser tab.
  name: Mixos Studio
  slug: mixos-studio
modified: '2026-12-25'
name: Mixos
nav: Providers
network: true
overview: 'Mixos is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, 3D Modeling, Animation, Texturing, and MCP.


  Mixos'' developer surface includes authentication, pricing, support, documentation, and 20 more developer resources.'
plans:
- name: Mixos Plans Pricing
  plan_count: 7
  slug: mixos-io-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Mixos Rate Limits
  slug: mixos-io-rate-limits
scopes:
- name: Mixos Scopes
  scope_count: 5
  slug: mixos-io-scopes
  summary_line: 5 scopes
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.83
      facet: regulatory
      mean: 17.9
      score: 43.4
      weight: 0.15
    base: 26.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.22
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 9.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 43.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Mixos Authentication
  slug: mixos-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Mixos Domain Security
  slug: mixos-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Mixos Vulnerability Disclosure
  slug: mixos-io-vulnerability-disclosure
  summary_line: contact published
slug: mixos-io
tags:
- Company
- 3D Modeling
- Animation
- Texturing
- MCP
- Creative Tools
- Generative AI
- OAuth
website: https://www.mixos.io/
---
