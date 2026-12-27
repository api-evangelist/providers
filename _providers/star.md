---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Star's developer surface for coding agents and creators. The star-sdk browser game SDK adds leaderboards, audio and deploy, and the star-sdk-cli connects a Star account, uploads or imports games, runs
  name: Star SDK and CLI
  slug: star-sdk
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/star/plans/star-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/star-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/star/cli/star-cli.yml
  title: ''
  type: CLI
  url: cli/star-cli.yml
- group: operate
  href: https://artifacts.apis.io/star/changelog/star-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/star-changelog.yml
- group: design
  href: https://artifacts.apis.io/star/conventions/star-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/star-conventions.yml
- group: design
  href: https://artifacts.apis.io/star/conventions/star-conventions.yml
  title: ''
  type: Conventions
  url: conventions/star-conventions.yml
- group: auth
  href: https://artifacts.apis.io/star/authentication/star-authentication.yml
  title: ''
  type: Authentication
  url: authentication/star-authentication.yml
- group: design
  href: https://artifacts.apis.io/star/lifecycle/star-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/star-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/star/llms/star-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/star-llms.txt
- group: agent
  href: https://artifacts.apis.io/star/well-known/star-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/star-well-known.yml
- group: other
  href: https://artifacts.apis.io/star/hosts/star-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/star-hosts.yml
- group: build
  href: https://artifacts.apis.io/star/integrations/star-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/star-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/star/vendors/star-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/star-vendors.yml
- group: build
  href: https://artifacts.apis.io/star/packages/star-packages.yml
  title: ''
  type: SDKs
  url: packages/star-packages.yml
- group: build
  href: https://artifacts.apis.io/star/packages/star-packages.yml
  title: ''
  type: Packages
  url: packages/star-packages.yml
- group: auth
  href: https://artifacts.apis.io/star/security/star-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/star-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://buildwithstar.com
- group: docs
  title: ''
  type: Documentation
  url: https://buildwithstar.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://buildwithstar.com/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://buildwithstar.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://buildwithstar.com/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://buildwithstar.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://buildwithstar.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://buildwithstar.com/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/buildwithstar
- group: company
  title: ''
  type: Twitter
  url: https://x.com/BuildWithStar
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/Wt2tuy5Rzh
coverage:
  checked: '2026-12-23'
  detail: Star documents its platform only as an npm SDK and CLI (docs/sdk, llms.txt, working-with-star SKILL.md) and publishes no OpenAPI, GraphQL or AsyncAPI contract; its /mcp endpoint answers 401 and is not documented.
  evidence:
  - status: 200
    url: https://buildwithstar.com/docs/sdk
  - status: 200
    url: https://buildwithstar.com/llms.txt
  - status: 401
    url: https://buildwithstar.com/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Star (operated by SolStar Inc., backed by Y Combinator) is an AI game-creation platform at buildwithstar.com that builds real, playable games from a text description. Star hosts each game, runs its multiplayer servers and leaderboards, and gives creators a shareable link anyone can play; games can be exported to itch.io or Windows. Creators can prompt in the browser or connect a coding agent (Claude Code, Cursor, Codex, Gemini CLI) through a published Star skill and SDK.
image: https://buildwithstar.com/socialpreview.png
layout: provider
mcp_servers:
- description: 'Star runs an OAuth-protected remote MCP endpoint (it calls it a "connector"). Star''s published OAuth Protected Resource Metadata names it. Star''s docs, llms.txt and published SKILL.md do not document '
  name: Star MCP server
  slug: star-mcp-server
modified: '2026-12-23'
name: Star
nav: Providers
network: true
overview: 'Star is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Games, Game Development, Artificial Intelligence, and Multiplayer.


  Star''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, engineering blog, pricing, and 19 more developer resources.'
plans:
- name: Star Plans Pricing
  plan_count: 4
  slug: star-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: Star Rate Limits
  slug: star-rate-limits
score:
  band: thin
  composite: 31.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 15.1
      score: 12.1
      weight: 0.15
    base: 31.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.47
  coverage:
    artifact_dirs: 18
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 66.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Star Authentication
  slug: star-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Star Domain Security
  slug: star-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: working-with-star
  slug: star-working-with-star
  url: https://artifacts.apis.io/star/skills/star-working-with-star.md
slug: star
tags:
- Company
- Games
- Game Development
- Artificial Intelligence
- Multiplayer
- Hosting
- Leaderboards
- AI Agents
- SDK
website: https://buildwithstar.com
---
