---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    event_surface_described: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: ReelsFarm provides an MCP server and tools for AI agents to create and manage short‑form content. Documentation is at https://reelsfarm.com/docs. No public OpenAPI spec was found.
  name: ReelsFarm API
  slug: reelsfarm-api
artifact_total: 5
asyncapis:
- description: ''
  name: Reelsfarm Com Webhooks
  slug: reelsfarm-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/reelsfarm-com/plans/reelsfarm-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reelsfarm-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/reelsfarm-com/asyncapi/reelsfarm-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/reelsfarm-com-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/reelsfarm-com/llms/reelsfarm-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reelsfarm-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/reelsfarm-com/mcp/reelsfarm-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/reelsfarm-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/reelsfarm-com/well-known/reelsfarm-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reelsfarm-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/reelsfarm-com/hosts/reelsfarm-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reelsfarm-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/reelsfarm-com/vendors/reelsfarm-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reelsfarm-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/reelsfarm-com/packages/reelsfarm-com-packages.yml
  title: ''
  type: SDKs
  url: packages/reelsfarm-com-packages.yml
- group: build
  href: https://artifacts.apis.io/reelsfarm-com/packages/reelsfarm-com-packages.yml
  title: ''
  type: Packages
  url: packages/reelsfarm-com-packages.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://reelsfarm.com/pricing
- group: start
  title: ''
  type: Login
  url: https://reelsfarm.com/login
- group: auth
  href: https://artifacts.apis.io/reelsfarm-com/security/reelsfarm-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reelsfarm-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reelsfarm.com/
- group: docs
  title: ''
  type: Documentation
  url: https://reelsfarm.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://reelsfarm.com/docs/reference.md
- group: start
  title: ''
  type: GettingStarted
  url: https://reelsfarm.com/docs/agents.md
- group: operate
  title: ''
  type: Support
  url: https://reelsfarm.com/faq
- group: company
  title: ''
  type: Blog
  url: https://reelsfarm.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reelsfarm.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reelsfarm.com/terms
created: '2026-11-22'
description: Reels Farm is an AI‑powered short‑form content platform that helps creators, product brands, and marketing teams create, organize, schedule, and publish social media content across TikTok, Instagram, YouTube and Facebook. It offers AI avatars, product visuals, UGC‑style video hooks, automated slideshow creation, and a content calendar, plus an MCP server and CLI for AI‑agent workflows. The service is delivered as a SaaS subscription with multiple pricing plans.
image: https://reelsfarm.com/reelsfarm_og.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.reelsfarm.com.
  name: ReelsFarm MCP Server
  slug: reelsfarm-com-mcp-yml
modified: '2026-11-22'
name: ReelsFarm
nav: Providers
network: true
overview: 'ReelsFarm is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Marketing Automation, TikTok, Instagram, YouTube, and Facebook.


  The ReelsFarm catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  ReelsFarm''s developer surface includes pricing, documentation, API reference, getting-started guide, support, engineering blog, and 14 more developer resources.'
plans:
- name: ReelsFarm Plans Pricing
  plan_count: 5
  slug: reelsfarm-com-plans-pricing
random_paper: 5
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 38.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.24
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 41.9
    discoverability: 66.7
    operational_transparency: 7.1
  previous_composite: 38.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ReelsFarm Domain Security
  slug: reelsfarm-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: reelsfarm-com
tags:
- Marketing Automation
- TikTok
- Instagram
- YouTube
- Facebook
website: https://reelsfarm.com/
---
