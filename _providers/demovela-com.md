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
    idempotency: documented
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
  score: 34.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'OAuth-protected Demovela REST API at https://demovela.com/v1, documented on the n8n integration page: six operations (GET /v1/account, GET /v1/templates, GET /v1/videos, GET /v1/videos/:videoId, GET /'
  name: Demovela REST API
  slug: demovela-rest-api
- description: 'Hosted remote MCP server at https://mcp.demovela.com/mcp (OAuth 2.0, scopes profile:read videos:read drafts:write, authorization server demovela.com) exposing six documented tools: get_profile, list_t'
  name: Demovela MCP Server
  slug: demovela-mcp-server
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/demovela-com/plans/demovela-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/demovela-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/demovela-com/conventions/demovela-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/demovela-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/demovela-com/conventions/demovela-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/demovela-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/demovela-com/authentication/demovela-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/demovela-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/demovela-com/scopes/demovela-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/demovela-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/demovela-com/lifecycle/demovela-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/demovela-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/demovela-com/conformance/demovela-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/demovela-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/demovela-com/llms/demovela-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/demovela-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/demovela-com/mcp/demovela-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/demovela-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/demovela-com/well-known/demovela-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/demovela-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/demovela-com/hosts/demovela-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/demovela-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/demovela-com/vendors/demovela-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/demovela-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/demovela-com/packages/demovela-com-packages.yml
  title: ''
  type: SDKs
  url: packages/demovela-com-packages.yml
- group: build
  href: https://artifacts.apis.io/demovela-com/packages/demovela-com-packages.yml
  title: ''
  type: Packages
  url: packages/demovela-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/demovela-com/security/demovela-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/demovela-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://demovela.com/
- group: docs
  title: ''
  type: Documentation
  url: https://demovela.com/guides/
- group: build
  title: ''
  type: Integrations
  url: https://demovela.com/integrations/
- group: commercial
  title: ''
  type: Pricing
  url: https://demovela.com/#pricing
- group: start
  title: ''
  type: Login
  url: https://demovela.com/app/
- group: company
  title: ''
  type: Blog
  url: https://demovela.com/articles/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/demovela
- group: agent
  title: ''
  type: LLMsTxt
  url: https://demovela.com/llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://demovela.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://demovela.com/privacy/
- group: other
  href: https://artifacts.apis.io/demovela-com/privacy/demovela-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/demovela-com-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/demovela/agent-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/demovela/plugin
created: '2026-11-05'
description: 'Demovela is an AI product demo and marketing video maker: from a public HTTPS website URL it generates a launch film, product overview and vertical ad, with optional product recordings or uploads and edits refined through chat. Pricing is credit-based (one credit per finished second; Starter $19, Studio $49, Agency $99 one-time packs, first watermarked film free). It offers an n8n integration node using OAuth sign-in and an OAuth-gated MCP endpoint at demovela.com/mcp for connected MCP apps.'
image: https://demovela.com/media/social-card.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.demovela.com over streamable HTTP requiring OAuth; 6 tools listed.
  name: Demovela MCP Server
  slug: demovela-mcp-server
modified: '2026-11-05'
name: Demovela
nav: Providers
network: true
overview: 'Demovela is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Video, Product Demos, Marketing Video, and Video Generation.


  Demovela''s developer surface includes authentication, documentation, pricing, engineering blog, and 24 more developer resources.'
plans:
- name: Demovela Plans Pricing
  plan_count: 4
  slug: demovela-com-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Demovela Rate Limits
  slug: demovela-com-rate-limits
scopes:
- name: Demovela Scopes
  scope_count: 3
  slug: demovela-com-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 31.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 17.9
      score: 28.0
      weight: 0.15
    base: 29.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.46
  coverage:
    artifact_dirs: 19
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 36.5
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Demovela Authentication
  slug: demovela-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Demovela Domain Security
  slug: demovela-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: demovela-com
tags:
- Company
- AI Video
- Product Demos
- Marketing Video
- Video Generation
- MCP
- n8n
- Software-as-a-Service
website: https://demovela.com/
---
