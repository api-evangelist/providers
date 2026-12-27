---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 66.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Art Blocks Agentic Access
  operation_count: 3
  slug: art-blocks-agentic-access
  summary_line: 3 operations
api_count: 3
apis:
- description: Hasura-backed GraphQL API providing structured access to on-chain and off-chain Art Blocks data including projects, tokens, artists, contracts, minter configurations, features, tags, and ownership. Al
  name: Art Blocks GraphQL API (Hasura)
  slug: graphql-api
- description: Decentralised subgraph on The Graph Network providing on-chain-only data for Art Blocks tokens, projects, and ownership on Ethereum mainnet. Uses camelCase field names and the base entity names (witho
  name: Art Blocks Subgraph — Ethereum
  slug: subgraph-ethereum
- description: Decentralised subgraph on The Graph Network providing on-chain-only data for Art Blocks tokens, projects, and ownership on Arbitrum One. Requires a developer API key from The Graph Studio.
  name: Art Blocks Subgraph — Arbitrum One
  slug: subgraph-arbitrum
- description: Decentralised subgraph on The Graph Network providing on-chain-only data for Art Blocks tokens, projects, and ownership on Base. Requires a developer API key from The Graph Studio.
  name: Art Blocks Subgraph — Base
  slug: subgraph-base
- description: Model Context Protocol server exposing 21 tools for AI agents to interact with the Art Blocks ecosystem across Ethereum, Arbitrum, and Base. Tools cover discovering projects, exploring artist portfoli
  name: Art Blocks MCP Server
  slug: mcp-server
- baseURL: https://token.artblocks.io
  baseurl_source: declared
  description: Live generative artwork view endpoints.
  name: Art Blocks Generator API
  slug: art-blocks-generator-api
- baseURL: https://token.artblocks.io
  baseurl_source: declared
  description: Static image media proxy endpoints.
  name: Art Blocks Media API
  slug: art-blocks-media-api
artifact_total: 18
collections:
- collection_type: open
  name: Art Blocks Generator API
  slug: open-art-blocks-generator-api
- collection_type: open
  name: Art Blocks Generator Media API
  slug: open-art-blocks-media-api
- collection_type: open
  name: Art Blocks Generator Token Metadata API
  slug: open-art-blocks-token-metadata-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.artblocks.io/articles
- group: other
  href: https://artifacts.apis.io/art-blocks/a2a/art-blocks-a2a.yml
  title: A2A Agent Card
  type: AgentCard
  url: a2a/art-blocks-a2a.yml
- group: agent
  href: https://artifacts.apis.io/art-blocks/agentic-access/art-blocks-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/art-blocks-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/art-blocks/security/art-blocks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/art-blocks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.artblocks.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.artblocks.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ArtBlocks
- group: company
  title: ''
  type: Twitter
  url: https://x.com/artblocks_io
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/artblocks
- group: commercial
  href: https://artifacts.apis.io/art-blocks/plans/art-blocks-plans.yml
  title: ''
  type: Plans
  url: plans/art-blocks-plans.yml
- group: operate
  href: https://artifacts.apis.io/art-blocks/rate-limits/art-blocks-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/art-blocks-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/art-blocks/finops/art-blocks-finops.yml
  title: ''
  type: FinOps
  url: finops/art-blocks-finops.yml
- group: design
  href: https://artifacts.apis.io/art-blocks/json-ld/art-blocks.json
  title: ''
  type: JSONLD
  url: json-ld/art-blocks.json
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/artblocks/skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.artblocks.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://artblocks.io/.well-known/agent-skills/index.json
created: '2026-06-13'
description: 'Art Blocks is the leading on-chain generative art platform where artists deploy deterministic code to Ethereum, Arbitrum One, and Base; each token is minted by invoking the script with a unique hash, producing a one-of-a-kind artwork stored permanently on-chain. The platform exposes four public API surfaces: a Token API that returns ERC-721 metadata conforming to the OpenSea standard, a Generator API that serves an iframe-able live view of each artwork, a Media Proxy API that provides static PNG renders, and a Hasura GraphQL API (data.artblocks.io) that gives structured access to on-chain and off-chain data including projects, tokens, artists, features, minting configuration, and ownership. Decentralised access is available through The Graph subgraph for on-chain-only data across all three networks. An MCP Server with 21 tools enables AI-agent integration for querying, minting, and generative script scaffolding.'
finops:
- has_sources: false
  method: generated
  name: Art Blocks Finops
  primary_unit: ''
  service_category: ''
  slug: art-blocks-finops
  template: true
graphqls:
- description: The Art Blocks Hasura GraphQL API provides structured access to on-chain and off-chain data for the Art Blocks generative art platform. It exposes projects, tokens, artists, contracts, minter configur
  name: Art Blocks GraphQL API
  slug: art-blocks-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
mcp_servers:
- description: ''
  name: Art Blocks MCP Server
  slug: mcp
modified: '2026-10-06'
name: Art Blocks
nav: Providers
network: true
overview: 'Art Blocks publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Generator API, Media API, and 5 more. Tagged areas include Generative Art, NFT, On-Chain Art, Blockchain, and Ethereum.


  The Art Blocks catalog on APIs.io includes 1 Spectral governance ruleset.


  Art Blocks'' developer surface includes engineering blog, documentation, and 14 more developer resources.'
plans:
- name: Art Blocks Plans
  plan_count: 4
  slug: art-blocks-plans
random_paper: 10
rate_limits:
- limit_count: 0
  name: Art Blocks Rate Limits
  slug: art-blocks-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Art Blocks API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: art-blocks-rules
score:
  band: thin
  composite: 31.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 32.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.21
  coverage:
    artifact_dirs: 20
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 58.8
    developer_ergonomics: 29.5
    discoverability: 80.0
    operational_transparency: 4.8
  previous_composite: 31.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/art-blocks/art-blocks-2026-06-20T172442.png
security:
- kind: domain-security
  name: Art Blocks Domain Security
  slug: art-blocks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: art-blocks
tags:
- Generative Art
- NFT
- On-Chain Art
- Blockchain
- Ethereum
- Arbitrum
- Base
- GraphQL
- Token Metadata
- Web3
- Smart Contracts
- The Graph
- MCP
- A2A
website: https://www.artblocks.io
---
