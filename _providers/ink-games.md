---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The GraphQL contract served by INK Games' Strapi headless CMS, which supplies the content rendered on www.inkgames.com. Schema introspection is enabled and unauthenticated, so the complete type system
  name: INK Games Web Content GraphQL API
  slug: ink-games-web-content-graphql
artifact_total: 6
common:
- group: company
  title: ''
  type: Blog
  url: https://www.inkgames.com/blog/
- group: auth
  href: https://artifacts.apis.io/ink-games/security/ink-games-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ink-games-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.inkgames.com/
- group: operate
  title: ''
  type: Support
  url: https://www.inkgames.com/support/
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.inkgames.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://dashboard.inkgames.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.inkgames.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.inkgames.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Ink-Games
- group: docs
  href: https://artifacts.apis.io/ink-games/graphql/ink-games-graphql.yml
  title: ''
  type: GraphQL
  url: graphql/ink-games-graphql.yml
- group: auth
  href: https://artifacts.apis.io/ink-games/authentication/ink-games-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ink-games-authentication.yml
- group: design
  href: https://artifacts.apis.io/ink-games/data-model/ink-games-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ink-games-data-model.yml
- group: design
  href: https://artifacts.apis.io/ink-games/errors/ink-games-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ink-games-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ink-games/conventions/ink-games-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ink-games-conventions.yml
- group: design
  href: https://artifacts.apis.io/ink-games/conformance/ink-games-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ink-games-conformance.yml
- group: design
  href: https://artifacts.apis.io/ink-games/lifecycle/ink-games-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ink-games-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/ink-games/plans/ink-games-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ink-games-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ink-games/rate-limits/ink-games-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ink-games-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/ink-games/packages/ink-games-packages.yml
  title: ''
  type: Packages
  url: packages/ink-games-packages.yml
- group: agent
  href: https://artifacts.apis.io/ink-games/mcp/ink-games-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ink-games-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ink-games/llms/ink-games-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ink-games-llms.txt
- group: commercial
  href: https://artifacts.apis.io/ink-games/terms/ink-games-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ink-games-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ink-games/privacy/ink-games-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ink-games-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ink-games/eligibility/ink-games-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ink-games-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ink-games/ai-preferences/ink-games-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ink-games-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ink-games/data-license/ink-games-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ink-games-data-license.yml
created: '2026-08-23'
description: 'INK Games is an Austin, Texas gaming company building a free-to-earn mobile gaming and social platform under the banner "Play. Win. Earn." Its flagship title is Prize Kingdoms, a mobile kingdom-building game distributed through the Apple App Store and Google Play in which players compete and earn real cash prizes. Two platform services sit behind the games: Ink ID, the single account and passkey-based authentication layer, and InkPay, the payments and earnings system that pays players and influencers ongoing royalties tied to the reach of their personal INK referral code. The team is drawn from EA, Zynga, SciPlay and Buffalo Studios. INK Games operates no public developer program — it publishes no developer portal, API reference, SDK or specification, and its shares trade only on private secondary markets.'
image: https://www.inkgames.com/favicon.ico
layout: provider
mcp_servers:
- description: MCP posture for INK Games. No MCP server exists — not hosted, not packaged, not announced. No candidate tool list is derived because there is no reachable operation to derive one from.
  name: INK Games MCP Server
  slug: ink-games-mcp-yml
modified: '2026-10-06'
name: INK Games
nav: Providers
network: true
overview: 'INK Games is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Games, Gaming, Mobile Games, and Entertainment.


  INK Games'' developer surface includes engineering blog, support, signup flow, authentication, and 22 more developer resources.'
plans:
- name: INK Games Plans Pricing
  plan_count: 0
  slug: ink-games-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: INK Games Rate Limits
  slug: ink-games-rate-limits
score:
  band: emerging
  composite: 23.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 19.5
      score: 11.4
      weight: 0.15
    base: 24.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.45
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 20.2
    contract_governance: 4.5
    contract_quality: 40.2
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 23.4
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ink-games/ink-games-2026-10-11T190452.png
security:
- kind: authentication
  name: INK Games Authentication
  slug: ink-games-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: INK Games Domain Security
  slug: ink-games-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ink-games
tags:
- Company
- Games
- Gaming
- Mobile Games
- Entertainment
- Consumer
- Rewards
- Payments
- Loyalty
- Referrals
- GraphQL
- Content Management
website: https://www.inkgames.com/
---
