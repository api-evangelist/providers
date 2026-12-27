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
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
  score: 13.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Live Shopify-hosted storefront MCP endpoint for the Yeeps store, exposing catalog search, cart management, product details, and shop policy/FAQ tools over JSON-RPC (streamable HTTP). Probed live 2026-
  name: Yeeps Storefront MCP
  slug: yeeps-storefront-mcp
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/trass-games/security/trass-games-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trass-games-domain-security.yml
- group: company
  title: Trass Games Website
  type: Website
  url: https://trass.games
- group: company
  title: Yeeps - Hide and Seek (game site and store)
  type: Website
  url: https://yeeps.com
- group: build
  title: GitHub Organization
  type: GitHubOrganization
  url: https://github.com/trass-games
- group: operate
  title: Support
  type: Support
  url: https://yeeps.com/pages/support
- group: operate
  title: Discord Community
  type: Community
  url: https://discord.gg/yeeps
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://yeeps.com/policies/terms-of-service
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://yeeps.com/policies/privacy-policy
- group: other
  title: Trass Games Licensing Program
  type: Licensing
  url: https://yeeps.com/pages/trass-games-licensing
- group: agent
  href: https://artifacts.apis.io/trass-games/mcp/trass-games-mcp.yml
  title: MCP Server
  type: MCPServer
  url: mcp/trass-games-mcp.yml
- group: agent
  href: https://artifacts.apis.io/trass-games/llms/trass-games-llms.txt
  title: LLMs.txt
  type: LLMsTxt
  url: llms/trass-games-llms.txt
- group: agent
  href: https://artifacts.apis.io/trass-games/well-known/trass-games-well-known.yml
  title: Well-Known Discovery Surface
  type: WellKnown
  url: well-known/trass-games-well-known.yml
- group: design
  href: https://artifacts.apis.io/trass-games/conformance/trass-games-conformance.yml
  title: Conformance
  type: Conformance
  url: conformance/trass-games-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/trass-games/terms/trass-games-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/trass-games-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/trass-games/privacy/trass-games-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/trass-games-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/trass-games/eligibility/trass-games-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/trass-games-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/trass-games/ai-preferences/trass-games-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/trass-games-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/trass-games/data-license/trass-games-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/trass-games-data-license.yml
created: '2026-07-17'
description: Trass Games is an a16z-backed independent VR game studio best known for Yeeps - Hide and Seek, a free-to-play social hide-and-seek and building game on Meta Quest, and Gods of Gravity, an arcade space RTS. The studio ships a Yeeps companion app for iOS and Android, sells plush, maker-kit, and apparel merchandise through Shopify storefronts at yeeps.com and godsofgravityvr.com, and runs a community licensing program for creators. Trass Games publishes no first-party developer API, but its storefronts expose agent-ready commerce surfaces including llms.txt, agents.md, a Universal Commerce Protocol (UCP) merchant profile, and a live storefront MCP endpoint.
image: https://yeeps.com/cdn/shop/files/yeeps-head-full-color.png
layout: provider
mcp_servers:
- description: Trass Games publishes no first-party MCP server, but both of its Shopify storefronts expose the live Shopify-hosted storefront MCP endpoint. The tool list below was captured verbatim from a tools/list
  name: Trass Games MCP Server
  slug: yeeps-storefront
modified: '2026-07-21'
name: Trass Games
nav: Providers
network: true
overview: 'Trass Games is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Gaming, Virtual Reality, VR Games, Meta Quest, and Social Games.


  Trass Games'' developer surface includes support and 17 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 17.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.0
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 18.0
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trass-games/trass-games-2026-09-02T164145.png
security:
- kind: domain-security
  name: Trass Games Domain Security
  slug: trass-games-domain-security
  summary_line: TLSv1.3 · HSTS
slug: trass-games
tags:
- Gaming
- Virtual Reality
- VR Games
- Meta Quest
- Social Games
- E-Commerce
- Entertainment
website: https://trass.games
---
