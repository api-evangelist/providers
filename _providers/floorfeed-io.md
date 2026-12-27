---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 47
  human_in_the_loop: 5
  name: FloorFeed Agentic Access
  operation_count: 71
  slug: floorfeed-io-agentic-access
  summary_line: 71 operations · 47 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://floorfeed.io/api
  baseurl_source: declared
  description: The Badges API from FloorFeed, for badges.
  name: FloorFeed Badges API
  slug: floorfeed-io-badges-api
- baseURL: https://floorfeed.io/api
  baseurl_source: declared
  description: The Moments API from FloorFeed, for moments.
  name: FloorFeed Moments API
  slug: floorfeed-io-moments-api
- baseURL: https://floorfeed.io/api
  baseurl_source: declared
  description: The Soulbound API from FloorFeed, for soulbound.
  name: FloorFeed Soulbound API
  slug: floorfeed-io-soulbound-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/floorfeed-io/agentic-access/floorfeed-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/floorfeed-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/floorfeed-io/rate-limits/floorfeed-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/floorfeed-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/floorfeed-io/plans/floorfeed-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/floorfeed-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/floorfeed-io/rules/floorfeed-io-rules.yml
  title: ''
  type: Spectral
  url: rules/floorfeed-io-rules.yml
- group: design
  href: https://artifacts.apis.io/floorfeed-io/conventions/floorfeed-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/floorfeed-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/floorfeed-io/sandbox/floorfeed-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/floorfeed-io-sandbox.yml
- group: design
  href: https://artifacts.apis.io/floorfeed-io/lifecycle/floorfeed-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/floorfeed-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/floorfeed-io/errors/floorfeed-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/floorfeed-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/floorfeed-io/conformance/floorfeed-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/floorfeed-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/floorfeed-io/overlays/floorfeed-io-badges-soulbound-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/floorfeed-io-badges-soulbound-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/floorfeed-io/llms/floorfeed-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/floorfeed-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/floorfeed-io/llms/floorfeed-io-badges-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/floorfeed-io-badges-llms.txt
- group: build
  href: https://artifacts.apis.io/floorfeed-io/mcp/floorfeed-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/floorfeed-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/floorfeed-io/mcp/floorfeed-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/floorfeed-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/floorfeed-io/well-known/floorfeed-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/floorfeed-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/floorfeed-io/hosts/floorfeed-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/floorfeed-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/floorfeed-io/integrations/floorfeed-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/floorfeed-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/floorfeed-io/vendors/floorfeed-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/floorfeed-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/floorfeed-io/packages/floorfeed-io-packages.yml
  title: ''
  type: SDKs
  url: packages/floorfeed-io-packages.yml
- group: build
  href: https://artifacts.apis.io/floorfeed-io/packages/floorfeed-io-packages.yml
  title: ''
  type: Packages
  url: packages/floorfeed-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/floorfeed-io/authentication/floorfeed-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/floorfeed-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://floorfeed.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://floorfeed.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://badges.floorfeed.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://badges.floorfeed.io/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://badges.floorfeed.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://floorfeed.io/contact
- group: company
  title: ''
  type: Newsroom
  url: https://floorfeed.io/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://floorfeed.io/guides/whats-new
- group: commercial
  title: ''
  type: TermsOfService
  url: https://floorfeed.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://floorfeed.io/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://floorfeed.io/llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/floorfeed
- group: other
  title: ''
  type: X
  url: https://x.com/FloorFeed
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/BA2x8Fk9GM
- group: auth
  href: https://artifacts.apis.io/floorfeed-io/security/floorfeed-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/floorfeed-io-domain-security.yml
created: '2026-12-25'
description: 'FloorFeed (floorfeed.io), run by FloorFeed LLC, a Florida limited liability company, is a non-custodial, multi-chain NFT launchpad and live market: live floor prices, real sales, NFT traders'' realized profit and win rates, free NFT prize pools (Feeding Frenzy, drawn by Chainlink VRF), tokenized trading card prices by grade, and a launchpad for collections. Users sign every trade in their own wallet. For developers it offers FloorFeed Badges, a soulbound achievement badges API with a JavaScript SDK, webhooks and game-engine integrations, and a remote MCP server (floorfeed.io/api/mcp, io.floorfeed/floorfeed in the MCP Registry) exposing NFT market data to AI assistants.'
image: https://floorfeed.io/og.jpg?v=3
layout: provider
mcp_servers:
- description: Remote MCP server at floorfeed.io over streamable HTTP requiring OAuth; 92 tools listed.
  name: FloorFeed MCP server
  slug: io-floorfeed-floorfeed
modified: '2026-12-25'
name: FloorFeed
nav: Providers
network: true
overview: 'FloorFeed publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Badges API, Moments API, and Soulbound API. Tagged areas include Company, NFT, Blockchain, Web3, and Marketplace.


  The FloorFeed catalog on APIs.io includes 1 Spectral governance ruleset.


  FloorFeed''s developer surface includes sandbox, authentication, documentation, getting-started guide, pricing, support, changelog, and 29 more developer resources.'
plans:
- name: FloorFeed Plans Pricing
  plan_count: 4
  slug: floorfeed-io-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 3
  name: FloorFeed Rate Limits
  slug: floorfeed-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: FloorFeed API Rules
  rule_count: 40
  severity_counts:
    error: 35
    hint: 0
    info: 2
    warn: 3
  slug: floorfeed-io-rules
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 50.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.65
  coverage:
    artifact_dirs: 23
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 47.7
    developer_ergonomics: 60.5
    discoverability: 76.7
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: FloorFeed Authentication
  slug: floorfeed-io-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: FloorFeed Domain Security
  slug: floorfeed-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: floorfeed-io
tags:
- Company
- NFT
- Blockchain
- Web3
- Marketplace
- Achievements
- MCP
- Cryptocurrency
website: https://floorfeed.io/
---
