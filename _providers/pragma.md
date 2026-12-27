---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    auth_clarity: bearer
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
    rate_limit_signal: false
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
- description: Public external REST API for FirstLook, Pragma's playtest and community platform. Uses scoped API tokens to query players, look up or find-or-create a player, record analytics events (sessions, counte
  name: FirstLook External API
  slug: firstlook-external-api
- description: Pragma Connect is a suite of backend game-development tools — player accounts, social, economy/commerce, and Limited Access Mode — that integrate with Steam, Twitch, Discord and more, with an API refe
  name: Pragma Connect
  slug: pragma-connect
artifact_total: 6
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://pragma.gg/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://pragma.gg/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cloud-docs.pragma.gg/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.firstlook.gg/
- group: docs
  title: ''
  type: APIReference
  url: https://api.firstlook.gg/external/swagger-ui/
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud-docs.pragma.gg/get-started
- group: company
  title: ''
  type: Blog
  url: https://pragma.gg/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://pragma.gg/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.firstlook.gg/manage/~/signup
- group: operate
  title: ''
  type: Support
  url: https://pragma.gg/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pragma.gg/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pragma.gg/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pragmaplatform
- group: operate
  title: ''
  type: StatusPage
  url: https://status.firstlook.gg
- group: agent
  href: https://artifacts.apis.io/pragma/mcp/pragma-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pragma-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pragma/llms/pragma-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pragma-llms.txt
- group: auth
  href: https://artifacts.apis.io/pragma/authentication/pragma-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pragma-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pragma/scopes/pragma-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pragma-scopes.yml
- group: design
  href: https://artifacts.apis.io/pragma/conventions/pragma-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pragma-conventions.yml
- group: design
  href: https://artifacts.apis.io/pragma/lifecycle/pragma-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pragma-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pragma/conformance/pragma-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pragma-conformance.yml
- group: build
  href: https://artifacts.apis.io/pragma/packages/pragma-packages.yml
  title: ''
  type: Packages
  url: packages/pragma-packages.yml
- group: build
  href: https://artifacts.apis.io/pragma/packages/pragma-packages.yml
  title: ''
  type: SDKs
  url: packages/pragma-packages.yml
- group: auth
  href: https://artifacts.apis.io/pragma/security/pragma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pragma-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/pragma/terms/pragma-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pragma-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pragma/privacy/pragma-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pragma-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pragma/eligibility/pragma-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pragma-eligibility.yml
created: '2026-07-17'
description: Pragma is a backend infrastructure company for game developers, used by more than half of top PC and console studios (including studios such as Bungie, EA, and Remedy) to launch and operate live games. The Pragma Platform provides a game backend engine (game loops, player data, live operations, telemetry, and admin dashboards), plus social and commerce services (cross-platform authentication with Steam, Discord, Twitch, PlayStation, Xbox and more, virtual currency, entitlements, and order management). Pragma Connect packages these as a suite of backend tools for Unreal and Unity. Pragma also operates FirstLook, a playtest and community-management platform that runs onboarding, key management, surveys, rewards, creator programs, and player analytics — and exposes a public external REST API (scoped API tokens), Unity/Unreal SDKs, and a hosted MCP server for AI assistants. Added to the API Evangelist network from VC-portfolio signal (Greylock, Insight Partners) and enriched from
  Pragma's public developer surface.
image: https://pragma.gg/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.firstlook.gg over HTTP requiring OAuth; 5 tools listed.
  name: Pragma MCP Server
  slug: firstlook
modified: '2026-10-06'
name: Pragma
nav: Providers
network: true
overview: 'Pragma is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Infrastructure, Gaming, Game Backend, and Live Operations.


  Pragma''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, support, and 20 more developer resources.'
random_paper: 32
scopes:
- name: Pragma Scopes
  scope_count: 5
  slug: pragma-scopes
  summary_line: 5 scopes
score:
  band: thin
  composite: 33.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 31.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.61
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 33.6
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pragma/pragma-2026-09-02T151853.png
security:
- kind: authentication
  name: Pragma Authentication
  slug: pragma-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Pragma Domain Security
  slug: pragma-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pragma
tags:
- Company
- Infrastructure
- Gaming
- Game Backend
- Live Operations
- Player Accounts
- Authentication
- Commerce
- Playtesting
- Community
- Analytics
- Developer Tools
website: https://pragma.gg/
---
