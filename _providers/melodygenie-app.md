---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Melody Genie platform offering AI music generation tools. Documentation is at the guides page, but no machine‑readable contract is published.
  name: Melody Genie API
  slug: melody-genie-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/melodygenie-app/plans/melodygenie-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/melodygenie-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/melodygenie-app/llms/melodygenie-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/melodygenie-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/melodygenie-app/mcp/melodygenie-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/melodygenie-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/melodygenie-app/well-known/melodygenie-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/melodygenie-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/melodygenie-app/hosts/melodygenie-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/melodygenie-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/melodygenie-app/vendors/melodygenie-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/melodygenie-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/melodygenie-app/security/melodygenie-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/melodygenie-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://melodygenie.app/
- group: company
  title: ''
  type: Blog
  url: https://melodygenie.app/blog
- group: docs
  title: ''
  type: Documentation
  url: https://melodygenie.app/guides
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://melodygenie.app/privacy
- group: operate
  title: ''
  type: Support
  url: https://melodygenie.app/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://melodygenie.app/terms
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://melodygenie.app/.well-known/agent-skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://melodygenie.app/api/mcp
  - status: 200
    url: https://melodygenie.app/
  reason: partner-login
  state: gated
created: '2026-11-18'
description: Melody Genie is an AI-powered music creation platform offering lyric-first songwriting tools, music style DNA analysis, and multiple AI music models such as Suno V6, Lyria 3.5, and ElevenLabs. Users can generate songs, customize with their own voice, collaborate live, and access the suite via web, iPhone, and Android apps. The service includes tools for beat creation, lyric writing, and music video generation, with a focus on empowering creators to produce professional-quality music efficiently. Reviewed October 2026.
image: https://melodygenie.app/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at melodygenie.app requiring OAuth.
  name: Melody Genie MCP Server
  slug: melodygenie-app-mcp-yml
modified: '2026-11-18'
name: Melody Genie
nav: Providers
network: true
overview: 'Melody Genie is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Music, Songwriting, Platform, and Creative Tools.


  Melody Genie''s developer surface includes engineering blog, documentation, support, and 11 more developer resources.'
plans:
- name: Melody Genie Plans Pricing
  plan_count: 1
  slug: melodygenie-app-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 18.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.08
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 76.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/melodygenie-app/melodygenie-app-2026-12-08T230705.png
security:
- kind: domain-security
  name: Melody Genie Domain Security
  slug: melodygenie-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: melodygenie-app
tags:
- Artificial Intelligence
- Music
- Songwriting
- Platform
- Creative Tools
website: https://melodygenie.app/
---
