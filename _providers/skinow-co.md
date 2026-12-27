---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - rate-limits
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Free, unauthenticated remote Model Context Protocol server (streamable-http) exposing Skinow snow forecasts, mountain operations, season history, trip costs and AI trip planning tools for 2,800+ ski r
  name: Skinow MCP Server
  slug: skinow-mcp-server
- description: Public read-only JSON endpoints linked from https://skinow.co/llms.txt -- the daily forecast-accuracy scoreboard verified against mountain stations (/api/accuracy) and live 7-day snowfall leaderboards
  name: Skinow Public JSON Data
  slug: skinow-public-json-data
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/skinow-co/rate-limits/skinow-co-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/skinow-co-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/skinow-co/plans/skinow-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skinow-co-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/skinow-co/changelog/skinow-co-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/skinow-co-changelog.yml
- group: design
  href: https://artifacts.apis.io/skinow-co/conventions/skinow-co-conventions.yml
  title: ''
  type: Conventions
  url: conventions/skinow-co-conventions.yml
- group: design
  href: https://artifacts.apis.io/skinow-co/lifecycle/skinow-co-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/skinow-co-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/skinow-co/llms/skinow-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skinow-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/skinow-co/mcp/skinow-co-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/skinow-co-mcp.yml
- group: other
  href: https://artifacts.apis.io/skinow-co/hosts/skinow-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skinow-co-hosts.yml
- group: build
  href: https://artifacts.apis.io/skinow-co/integrations/skinow-co-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/skinow-co-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/skinow-co/vendors/skinow-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skinow-co-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://skinow.co/
- group: auth
  href: https://artifacts.apis.io/skinow-co/security/skinow-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skinow-co-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://skinow.co/mcp
- group: agent
  title: ''
  type: LLMsTxt
  url: https://skinow.co/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://skinow.co/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://skinow.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skinow.co/privacy
- group: other
  title: ''
  type: Email
  url: mailto:contact@skinow.co
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/skinow.co/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/profile.php?id=61593307679768
- group: other
  title: ''
  type: TikTok
  url: https://www.tiktok.com/@skinow.co
- group: other
  title: ''
  type: iOSApp
  url: https://apps.apple.com/app/skimetric/id6801488451
- group: other
  title: ''
  type: AndroidApp
  url: https://play.google.com/store/apps/details?id=eu.skimetric.app
created: '2026-11-30'
description: Skinow (operated by Skinow OÜ, a private limited company registered in Tallinn, Estonia; formerly Skimetric, renamed 19 September 2026) publishes precision snow forecasts by elevation for ski resorts across Europe, the Caucasus and beyond, with sister sites for the Americas (skinow.us) and Asia/Oceania (skinow.au). It adds live mountain operations, season history, trip costs, piste and lift maps from OpenStreetMap, free snow alerts, and Skym, an AI concierge that plans ski trips. Its data is exposed to AI agents through a free, unauthenticated MCP server at skinow.co/mcp, alongside iOS and Android apps.
image: https://skinow.co/opengraph-image?ac8b91b0b73fe284
layout: provider
mcp_servers:
- description: 'Free, unauthenticated remote MCP server (streamable-http) for Skinow snow forecasts, conditions, season history, trip costs, alerts and Skym AI trip planning. Tool list below is exactly what the live '
  name: Skinow MCP Server
  slug: skinow-mcp-server
modified: '2026-11-30'
name: Skinow
nav: Providers
network: true
overview: 'Skinow is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Weather, Snow Forecasts, Skiing, and Travel.


  Skinow''s developer surface includes changelog, documentation, engineering blog, and 20 more developer resources.'
plans:
- name: Skinow Plans Pricing
  plan_count: 1
  slug: skinow-co-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 3
  name: Skinow Rate Limits
  slug: skinow-co-rate-limits
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 22.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.54
  coverage:
    artifact_dirs: 16
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 42.9
  previous_composite: 21.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Skinow Authentication
  slug: skinow-co-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Skinow Domain Security
  slug: skinow-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: skinow-co
tags:
- Company
- Weather
- Snow Forecasts
- Skiing
- Travel
- MCP
- AI Agents
website: https://skinow.co/
---
