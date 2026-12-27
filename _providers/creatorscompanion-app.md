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
  - rate-limits
  - security
  trial: false
  try_now: true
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
  score: 30.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote MCP server that lets an AI app (Claude, ChatGPT, Cursor, VS Code and others) use a CreatorsCompanion account to write scripts and posts in the saved voice, find viral posts, track competitors, '
  name: CreatorsCompanion MCP Server
  slug: creatorscompanion-mcp-server
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/creatorscompanion-app/rate-limits/creatorscompanion-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/creatorscompanion-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/creatorscompanion-app/plans/creatorscompanion-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/creatorscompanion-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/creatorscompanion-app/conventions/creatorscompanion-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/creatorscompanion-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/creatorscompanion-app/authentication/creatorscompanion-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/creatorscompanion-app-authentication.yml
- group: agent
  href: https://artifacts.apis.io/creatorscompanion-app/llms/creatorscompanion-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/creatorscompanion-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/creatorscompanion-app/mcp/creatorscompanion-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/creatorscompanion-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/creatorscompanion-app/well-known/creatorscompanion-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/creatorscompanion-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/creatorscompanion-app/hosts/creatorscompanion-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/creatorscompanion-app-hosts.yml
- group: build
  href: https://artifacts.apis.io/creatorscompanion-app/integrations/creatorscompanion-app-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/creatorscompanion-app-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/creatorscompanion-app/vendors/creatorscompanion-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/creatorscompanion-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/creatorscompanion-app/security/creatorscompanion-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/creatorscompanion-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.creatorscompanion.app/
- group: docs
  title: ''
  type: Documentation
  url: https://www.creatorscompanion.app/connect
- group: commercial
  title: ''
  type: Pricing
  url: https://www.creatorscompanion.app/pricing
- group: operate
  title: ''
  type: Roadmap
  url: https://www.creatorscompanion.app/roadmap
- group: start
  title: ''
  type: SignUp
  url: https://www.creatorscompanion.app/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.creatorscompanion.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.creatorscompanion.app/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:support@creatorscompanion.app
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://creatorscompanion.app/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.creatorscompanion.app/.well-known/agent-skills/index.json
created: '2026-11-04'
description: 'CreatorsCompanion (operated by CreatorsCompanion LLC) is an AI content tool for creators that finds the posts going viral in a niche on TikTok and Instagram, ranks them by views relative to the creator''s follower count, and remixes them into scripts and posts written in the user''s own voice: Instagram Reels and TikTok scripts, LinkedIn posts, X posts and threads, YouTube scripts, email newsletters and Instagram carousels. It is sold as credit packs and memberships, offers a set of free generator tools, and exposes a remote MCP server (https://www.creatorscompanion.app/mcp) so Claude, ChatGPT, Cursor and other AI apps can write in the saved voice, find viral posts, track competitors, pull transcripts and manage the user''s library.'
image: https://www.creatorscompanion.app/logo512.png
layout: provider
mcp_servers:
- description: Official remote MCP server that lets an AI app use a CreatorsCompanion account to write scripts and posts in the saved voice, find viral posts, track competitors, pull transcripts and manage the libra
  name: CreatorsCompanion MCP Server
  slug: creatorscompanion-mcp-server
modified: '2026-11-04'
name: CreatorsCompanion
nav: Providers
network: true
overview: 'CreatorsCompanion is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Content Creation, Creator Economy, Social Media, and Artificial Intelligence.


  CreatorsCompanion''s developer surface includes authentication, documentation, pricing, signup flow, support, and 16 more developer resources.'
plans:
- name: CreatorsCompanion Plans Pricing
  plan_count: 5
  slug: creatorscompanion-app-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 3
  name: CreatorsCompanion Rate Limits
  slug: creatorscompanion-app-rate-limits
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 30.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.4
  coverage:
    artifact_dirs: 13
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 31.9
    discoverability: 75.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CreatorsCompanion Authentication
  slug: creatorscompanion-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CreatorsCompanion Domain Security
  slug: creatorscompanion-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: creatorscompanion-app
tags:
- Company
- Content Creation
- Creator Economy
- Social Media
- Artificial Intelligence
- Copywriting
- MCP
website: https://www.creatorscompanion.app/
---
