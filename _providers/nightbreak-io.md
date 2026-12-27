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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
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
    mcp_registry_listing: hosted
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Read-only, signed-out JSON endpoints on nightbreak.io for the content catalogue (items with plugin, kind, requirements, Minecraft versions, media and commerce - one-time euro price, including tier, it
  name: Nightbreak Public JSON API
  slug: nightbreak-public-json-api
- description: 'A public remote MCP server (Streamable HTTP) behind Nightbreak Forge, the browser editor for Nightbreak plugin content. It needs no account or key and is read-only: it exposes authoring notes, config '
  name: Nightbreak Forge MCP Server
  slug: nightbreak-forge-mcp-server
artifact_total: 7
common:
- group: build
  href: https://artifacts.apis.io/nightbreak-io/integrations/nightbreak-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/nightbreak-io-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/nightbreak-io/plans/nightbreak-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nightbreak-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nightbreak-io/changelog/nightbreak-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nightbreak-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/nightbreak-io/conventions/nightbreak-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nightbreak-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/nightbreak-io/authentication/nightbreak-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nightbreak-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/nightbreak-io/errors/nightbreak-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nightbreak-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nightbreak-io/conformance/nightbreak-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nightbreak-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nightbreak-io/llms/nightbreak-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nightbreak-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/nightbreak-io/llms/nightbreak-io-forge-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nightbreak-io-forge-llms.txt
- group: agent
  href: https://artifacts.apis.io/nightbreak-io/mcp/nightbreak-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nightbreak-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/nightbreak-io/hosts/nightbreak-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nightbreak-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/nightbreak-io/vendors/nightbreak-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nightbreak-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/nightbreak-io/packages/nightbreak-io-packages.yml
  title: ''
  type: SDKs
  url: packages/nightbreak-io-packages.yml
- group: build
  href: https://artifacts.apis.io/nightbreak-io/packages/nightbreak-io-packages.yml
  title: ''
  type: Packages
  url: packages/nightbreak-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/nightbreak-io/security/nightbreak-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nightbreak-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nightbreak.io/
- group: docs
  title: ''
  type: Documentation
  url: https://wiki.nightbreak.io/
- group: docs
  title: ''
  type: APIReference
  url: https://wiki.nightbreak.io/developers/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MagmaGuy
- group: commercial
  title: ''
  type: Pricing
  url: https://nightbreak.io/subscriptions/
- group: start
  title: ''
  type: GettingStarted
  url: https://nightbreak.io/install/
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/GKyzTgT
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nightbreak.io/site/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nightbreak.io/site/privacy/
- group: start
  title: ''
  type: SignUp
  url: https://nightbreak.io/account/
- group: start
  title: ''
  type: Portal
  url: https://forge.nightbreak.io/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://nightbreak.io/site/privacy/
created: '2026-12-25'
description: Nightbreak (nightbreak.io) is MagmaGuy's home for free Minecraft server plugins for Paper and Spigot - EliteMobs, BetterStructures, FreeMinecraftModels, ResourcePackManager, CannonRTP, ResurrectionChest, BetterFood and EternalTD - and a store of premade worlds, dungeons, structures and models for them, sold once or through Supporter, Adventurer and Elite subscriptions. Developers get a signed-out, read-only public JSON API over the content catalogue, package versions and changelogs, Java plugin APIs published to MagmaGuy's Maven repository, and Nightbreak Forge, a browser content editor whose plugin knowledge is exposed as a public, keyless, read-only remote MCP server.
image: https://nightbreak.io/site/img/og/home.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at forge.nightbreak.io over streamable HTTP; 10 tools listed.
  name: Nightbreak Forge MCP Server
  slug: nightbreak-forge-mcp-server
modified: '2026-12-25'
name: Nightbreak
nav: Providers
network: true
overview: 'Nightbreak is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Minecraft, Gaming, Plugins, and Game Modding.


  Nightbreak''s developer surface includes changelog, authentication, documentation, API reference, pricing, getting-started guide, support, and 20 more developer resources.'
plans:
- name: Nightbreak Plans Pricing
  plan_count: 4
  slug: nightbreak-io-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Nightbreak Rate Limits
  slug: nightbreak-io-rate-limits
score:
  band: thin
  composite: 37.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    base: 36.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.85
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 60.5
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Nightbreak Authentication
  slug: nightbreak-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Nightbreak Domain Security
  slug: nightbreak-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nightbreak-io
tags:
- Company
- Minecraft
- Gaming
- Plugins
- Game Modding
- MCP
- Content Marketplace
- Java
- Open Source
website: https://nightbreak.io/
---
