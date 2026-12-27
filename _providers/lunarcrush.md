---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    cli: half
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'REST API for LunarCrush social and market intelligence. Endpoints cover trending topics, categories, creators, posts, coins, stocks, and NFTs, including summary snapshots, historical time series, top '
  name: LunarCrush API v4
  slug: lunarcrush-api-v4
- description: AI/agent-native interface to LunarCrush data at lunarcrush.ai. Exposes topics, categories, creators, posts, and search as clean machine-readable endpoints returning markdown by default (JSON with ?for
  name: LunarCrush.ai
  slug: lunarcrushai
artifact_total: 8
common:
- group: company
  title: ''
  type: Website
  url: https://lunarcrush.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://lunarcrush.com/developers/api
- group: docs
  title: ''
  type: Documentation
  url: https://lunarcrush.com/developers/api/endpoints
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/lunarcrush/api
- group: auth
  href: https://artifacts.apis.io/lunarcrush/authentication/lunarcrush-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lunarcrush-authentication.yml
- group: agent
  href: https://artifacts.apis.io/lunarcrush/mcp/lunarcrush-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lunarcrush-mcp.yml
- group: build
  href: https://artifacts.apis.io/lunarcrush/cli/lunarcrush-cli.yml
  title: ''
  type: CLI
  url: cli/lunarcrush-cli.yml
- group: build
  href: https://artifacts.apis.io/lunarcrush/packages/lunarcrush-packages.yml
  title: ''
  type: Packages
  url: packages/lunarcrush-packages.yml
- group: design
  href: https://artifacts.apis.io/lunarcrush/conventions/lunarcrush-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lunarcrush-conventions.yml
- group: design
  href: https://artifacts.apis.io/lunarcrush/lifecycle/lunarcrush-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lunarcrush-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lunarcrush/conformance/lunarcrush-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lunarcrush-conformance.yml
- group: design
  href: https://artifacts.apis.io/lunarcrush/data-model/lunarcrush-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lunarcrush-data-model.yml
- group: agent
  href: https://artifacts.apis.io/lunarcrush/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/lunarcrush/llms/lunarcrush-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lunarcrush-llms.txt
- group: auth
  href: https://artifacts.apis.io/lunarcrush/security/lunarcrush-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lunarcrush-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lunarcrush
- group: commercial
  title: ''
  type: Pricing
  url: https://lunarcrush.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://lunarcrush.com/signup
- group: company
  title: ''
  type: Blog
  url: https://lunarcrush.com/blog
- group: operate
  title: ''
  type: Support
  url: https://lunarcrush.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lunarcrush.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lunarcrush.com/privacy
- group: other
  href: https://artifacts.apis.io/lunarcrush/privacy/lunarcrush-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lunarcrush-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/lunarcrush/lunarcrush-skill
created: '2026-07-17'
description: 'LunarCrush is a real-time social intelligence platform for crypto, stocks, and trending topics. It aggregates billions of public posts from X (Twitter), Reddit, YouTube, TikTok, Instagram, and News across 4,000+ assets, runs them through topic classification, spam/bot filtering, sentiment scoring, and creator weighting, and turns them into proprietary metrics such as Galaxy Score, AltRank, TopicRank, CreatorRank, Social Dominance, and Sentiment. LunarCrush exposes this data through two developer surfaces: the LunarCrush API v4 (a REST API at lunarcrush.com/api4 for topics, categories, creators, posts, coins, stocks, and NFTs) and lunarcrush.ai (an AI/agent-native interface returning markdown/JSON/CSV, with a hosted Model Context Protocol server and a first-party CLI). Both use Bearer-token API-key authentication.'
image: https://lunarcrush.com/apple-touch-icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at lunarcrush.ai over HTTP; 15 tools listed.
  name: LunarCrush MCP
  slug: lunarcrush-mcp
modified: '2026-07-20'
name: LunarCrush
nav: Providers
network: true
overview: 'LunarCrush is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social Intelligence, Cryptocurrency, Stocks, and Sentiment Analysis.


  LunarCrush''s developer surface includes documentation, API reference, authentication, CLI, pricing, signup flow, engineering blog, and 17 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 25.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 20.6
      score: 18.8
      weight: 0.15
    base: 25.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.39
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 25.4
  provenance:
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 18.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lunarcrush/lunarcrush-2026-07-25T225725.png
security:
- kind: authentication
  name: LunarCrush Authentication
  slug: lunarcrush-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: LunarCrush Domain Security
  slug: lunarcrush-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Find and profile the top creators for a topic
  slug: lunarcrush-creator-influence
  url: https://artifacts.apis.io/lunarcrush/skills/lunarcrush-creator-influence.md
- name: Rank cryptocurrencies by social and market signal
  slug: lunarcrush-rank-crypto-by-social
  url: https://artifacts.apis.io/lunarcrush/skills/lunarcrush-rank-crypto-by-social.md
- name: Get a real-time social snapshot for a topic
  slug: lunarcrush-topic-social-snapshot
  url: https://artifacts.apis.io/lunarcrush/skills/lunarcrush-topic-social-snapshot.md
slug: lunarcrush
tags:
- Company
- Social Intelligence
- Cryptocurrency
- Stocks
- Sentiment Analysis
- Social Media
- Market Data
- Analytics
- AI Agents
- MCP
website: https://lunarcrush.com/
---
