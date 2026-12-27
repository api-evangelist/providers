---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Melon's first-party remote Model Context Protocol server, published by Kakao Entertainment's AI Application Technology team. Streamable HTTP transport at https://mcp.melon.com/mcp, OAuth 2.0 authentic
  name: Melon MCP Server
  slug: kakao-entertainment-melon-mcp
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/kakao-entertainment/security/kakao-entertainment-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kakao-entertainment-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kakaoent.com/
- group: company
  title: ''
  type: Blog
  url: https://tech.kakaoent.com/
- group: company
  title: ''
  type: BlogRSS
  url: https://tech.kakaoent.com/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kakaoent
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kakaoent.com/privacy/policy
- group: agent
  href: https://artifacts.apis.io/kakao-entertainment/mcp/kakao-entertainment-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kakao-entertainment-mcp.yml
- group: auth
  href: https://artifacts.apis.io/kakao-entertainment/authentication/kakao-entertainment-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kakao-entertainment-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kakao-entertainment/scopes/kakao-entertainment-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/kakao-entertainment-scopes.yml
- group: agent
  href: https://artifacts.apis.io/kakao-entertainment/well-known/kakao-entertainment-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kakao-entertainment-well-known.yml
- group: design
  href: https://artifacts.apis.io/kakao-entertainment/conformance/kakao-entertainment-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kakao-entertainment-conformance.yml
- group: design
  href: https://artifacts.apis.io/kakao-entertainment/conventions/kakao-entertainment-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kakao-entertainment-conventions.yml
- group: design
  href: https://artifacts.apis.io/kakao-entertainment/errors/kakao-entertainment-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kakao-entertainment-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kakao-entertainment/lifecycle/kakao-entertainment-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kakao-entertainment-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/kakao-entertainment/plans/kakao-entertainment-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kakao-entertainment-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kakao-entertainment/rate-limits/kakao-entertainment-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kakao-entertainment-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/kakao-entertainment/llms/kakao-entertainment-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kakao-entertainment-llms.txt
- group: agent
  href: https://artifacts.apis.io/kakao-entertainment/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/kakao-entertainment/privacy/kakao-entertainment-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kakao-entertainment-privacy-policy.yml
created: '2026-08-23'
description: 'Kakao Entertainment Corp. is the South Korean entertainment subsidiary of Kakao Corp., formed from the 2021 merger of Kakao Page and Kakao M. It operates three business lines — Story (Kakao Page and Kakao Webtoon serialized webtoon and web-novel platforms, plus the overseas Tapas and Radish properties), Music (the Melon streaming service and the StarShip, IST, EDAM and Antenna labels), and Media (film, drama and artist management). Its public machine-readable API surface is agent-native rather than REST: Melon publishes a first-party remote Model Context Protocol (MCP) server at https://mcp.melon.com/mcp, in beta, exposing 18 anonymously-introspectable tools for music search, official Melon charts, artist and album detail, genre browsing, personalized DJ Mallang recommendations, listening history and playlist/playback URL generation. Access is authenticated with OAuth 2.0 against the Melon Alliance Auth v3 platform, which publishes RFC 8414 authorization server metadata and
  an RFC 7591 dynamic client registration endpoint. Kakao Entertainment publishes no OpenAPI, no REST developer portal, and no SDKs; the corporate site and the Melon consumer properties carry no developer program. Kakao Corp''s general developer platform at developers.kakao.com belongs to the parent company and is profiled separately as `kakao`.'
image: https://www.kakaoent.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.melon.com over HTTP requiring OAuth; 18 tools listed.
  name: Kakao Entertainment MCP Server
  slug: melon
modified: '2026-08-23'
name: Kakao Entertainment
nav: Providers
network: true
overview: 'Kakao Entertainment is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Entertainment, Music, Streaming, Webtoons, and Publishing.


  Kakao Entertainment''s developer surface includes engineering blog, authentication, and 17 more developer resources.'
plans:
- name: Kakao Entertainment Plans Pricing
  plan_count: 0
  slug: kakao-entertainment-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Kakao Entertainment Rate Limits
  slug: kakao-entertainment-rate-limits
scopes:
- name: Kakao Entertainment Scopes
  scope_count: 10
  slug: kakao-entertainment-scopes
  summary_line: 10 scopes
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 17.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.74
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.0
    discoverability: 68.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 18.7
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kakao-entertainment/kakao-entertainment-2026-09-02T150016.png
security:
- kind: authentication
  name: Kakao Entertainment Authentication
  slug: kakao-entertainment-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Kakao Entertainment Domain Security
  slug: kakao-entertainment-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: melon-chart-briefing
  slug: kakao-entertainment-melon-chart-briefing
  url: https://artifacts.apis.io/kakao-entertainment/skills/kakao-entertainment-melon-chart-briefing.md
- name: melon-personal-listening
  slug: kakao-entertainment-melon-personal-listening
  url: https://artifacts.apis.io/kakao-entertainment/skills/kakao-entertainment-melon-personal-listening.md
slug: kakao-entertainment
tags:
- Entertainment
- Music
- Streaming
- Webtoons
- Publishing
- Media
- MCP
- Agents
- South Korea
- Company
website: https://www.kakaoent.com/
---
