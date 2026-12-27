---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Official Model Context Protocol server providing AI agents access to OP.GG game data for League of Legends, Teamfight Tactics, and Valorant over Streamable HTTP.
  name: OP.GG MCP Server
  slug: opgg-mcp-server
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://op.gg
- group: company
  title: ''
  type: About
  url: https://op.gg/lol/about
- group: agent
  href: https://artifacts.apis.io/opgg/mcp/opgg-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/opgg-mcp.yml
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/opgginc/opgg-mcp
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/opgginc
- group: company
  title: ''
  type: Blog
  url: https://log.op.gg
- group: operate
  title: ''
  type: Support
  url: https://help.op.gg/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://op.gg/lol/policies/agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://op.gg/lol/policies/privacy
- group: build
  href: https://artifacts.apis.io/opgg/packages/opgg-packages.yml
  title: ''
  type: Packages
  url: packages/opgg-packages.yml
- group: agent
  href: https://artifacts.apis.io/opgg/llms/opgg-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opgg-llms.txt
- group: agent
  href: https://artifacts.apis.io/opgg/well-known/opgg-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opgg-well-known.yml
- group: auth
  href: https://artifacts.apis.io/opgg/security/opgg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opgg-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/opgg/terms/opgg-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/opgg-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/opgg/privacy/opgg-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/opgg-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/opgg/eligibility/opgg-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/opgg-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/opgg/ai-preferences/opgg-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/opgg-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/opgg/data-license/opgg-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/opgg-data-license.yml
created: '2026-07-17'
description: OP.GG is the world's leading League of Legends statistics and performance tracking platform. Founded in Seoul, South Korea and launched in 2013, it grew from a LoL stats search engine into a global gaming platform serving tens of millions of monthly active users across games including League of Legends, Valorant, Teamfight Tactics, Overwatch 2, and PUBG. OP.GG surfaces summoner ranks, win rates, champion mastery, builds, tier lists, match history, and live meta trends. Its programmatic surface centers on an official, hosted Model Context Protocol (MCP) server that gives AI agents access to LoL, TFT, and Valorant game data, plus first-party AI-readable ai.json summoner/match snapshot endpoints advertised in its published llms.txt. OP.GG is backed by 500 Global, SBVA, DS Asset Management, Dunamu & Partners, and others.
image: https://op.gg/images/logo/logo.svg
layout: provider
mcp_servers:
- description: Official Model Context Protocol server that provides AI agents with access to OP.GG game data for League of Legends, Teamfight Tactics, and Valorant.
  name: OPGG MCP Server
  slug: opgg-mcp
modified: '2026-07-20'
name: OPGG
nav: Providers
network: true
overview: 'OPGG is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Esports, Game Data, and Analytics.


  OPGG''s developer surface includes documentation, engineering blog, support, and 15 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 17.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.77
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 16.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/opgg/opgg-2026-08-07T190721.png
security:
- kind: domain-security
  name: OPGG Domain Security
  slug: opgg-domain-security
  summary_line: TLSv1.3 · DMARC
slug: opgg
tags:
- Company
- Gaming
- Esports
- Game Data
- Analytics
- League of Legends
- VALORANT
- Statistics
- MCP
website: https://op.gg
---
