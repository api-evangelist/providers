---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
    mcp_registry_listing: listed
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
  score: 24.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Valmera's AI video editing platform, providing endpoints for video upload, editing tools, captioning, and content repurposing.
  name: Valmera Video Editing API
  slug: valmera-video-editing-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/valmera-io/plans/valmera-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/valmera-io-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/valmera-io/authentication/valmera-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/valmera-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/valmera-io/llms/valmera-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/valmera-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/valmera-io/mcp/valmera-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/valmera-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/valmera-io/well-known/valmera-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/valmera-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/valmera-io/hosts/valmera-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/valmera-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/valmera-io/vendors/valmera-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/valmera-io-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://valmera.io/login
- group: company
  title: ''
  type: Blog
  url: https://valmera.io/blog
- group: auth
  href: https://artifacts.apis.io/valmera-io/security/valmera-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/valmera-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://valmera.io/
- group: docs
  title: ''
  type: Documentation
  url: https://valmera.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://valmera.io/video-editing-api
- group: start
  title: ''
  type: GettingStarted
  url: https://valmera.io/docs/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://valmera.io/pricing
created: '2026-11-27'
description: Valmera provides an AI-powered video editing platform that automates editing, captioning, and content repurposing. Users can upload raw footage and let the AI agent generate polished videos, add subtitles, remove filler words, and create short clips for social media. The service targets creators, podcasters, marketers, and enterprises seeking efficient video production with advanced AI tools.
image: https://valmera.io/social-preview-v5.png
layout: provider
mcp_servers:
- description: Remote MCP server at valmera.io requiring OAuth.
  name: Valmera MCP Server
  slug: valmera-io-mcp-yml
modified: '2026-11-27'
name: Valmera
nav: Providers
network: true
overview: 'Valmera is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Video Editing, Automation, and Creators.


  Valmera''s developer surface includes authentication, engineering blog, documentation, API reference, getting-started guide, pricing, and 9 more developer resources.'
plans:
- name: Valmera Plans Pricing
  plan_count: 3
  slug: valmera-io-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 15.1
      score: 8.3
      weight: 0.15
    base: 23.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.97
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Valmera Authentication
  slug: valmera-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Valmera Domain Security
  slug: valmera-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: valmera-io
tags:
- Company
- Artificial Intelligence
- Video Editing
- Automation
- Creators
- Marketing
website: https://valmera.io/
---
