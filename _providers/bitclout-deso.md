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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The HTTP JSON API served by every DeSo node — data endpoints (profiles, posts, users, NFTs, creator/DAO coins, messages) plus transaction-construction endpoints. The public node is node.deso.org; tran
  name: DeSo Backend API
  slug: deso-backend-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.deso.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.deso.org/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.deso.org/deso-backend/api
- group: docs
  title: ''
  type: APIReference
  url: https://docs.deso.org/deso-backend/construct-transactions
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.deso.org/deso-tutorial-build-apps
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/deso-protocol
- group: operate
  title: ''
  type: Roadmap
  url: https://docs.deso.org/deso-roadmap
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/HFxzBkW5BJ
- group: docs
  title: ''
  type: GraphQL
  url: https://graphql-prod.deso.com/graphql
- group: build
  href: https://artifacts.apis.io/bitclout-deso/packages/bitclout-deso-packages.yml
  title: ''
  type: Packages
  url: packages/bitclout-deso-packages.yml
- group: build
  href: https://artifacts.apis.io/bitclout-deso/packages/bitclout-deso-packages.yml
  title: ''
  type: SDKs
  url: packages/bitclout-deso-packages.yml
- group: agent
  href: https://artifacts.apis.io/bitclout-deso/mcp/bitclout-deso-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bitclout-deso-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bitclout-deso/llms/bitclout-deso-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bitclout-deso-llms.txt
- group: auth
  href: https://artifacts.apis.io/bitclout-deso/authentication/bitclout-deso-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bitclout-deso-authentication.yml
- group: design
  href: https://artifacts.apis.io/bitclout-deso/conventions/bitclout-deso-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bitclout-deso-conventions.yml
- group: design
  href: https://artifacts.apis.io/bitclout-deso/conformance/bitclout-deso-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bitclout-deso-conformance.yml
- group: design
  href: https://artifacts.apis.io/bitclout-deso/lifecycle/bitclout-deso-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bitclout-deso-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/bitclout-deso/changelog/bitclout-deso-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bitclout-deso-changelog.yml
- group: start
  href: https://artifacts.apis.io/bitclout-deso/sandbox/bitclout-deso-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/bitclout-deso-sandbox.yml
- group: design
  href: https://artifacts.apis.io/bitclout-deso/components/bitclout-deso-components.yml
  title: ''
  type: Components
  url: components/bitclout-deso-components.yml
- group: design
  href: https://artifacts.apis.io/bitclout-deso/data-model/bitclout-deso-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bitclout-deso-data-model.yml
- group: auth
  href: https://artifacts.apis.io/bitclout-deso/security/bitclout-deso-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitclout-deso-domain-security.yml
created: '2026-07-17'
description: DeSo (Decentralized Social, formerly BitClout) is an open-source layer-1 blockchain purpose-built for storage-heavy applications such as social media, NFTs, creator coins, and on-chain financial primitives. It exposes a permissionless HTTP JSON API served by any DeSo node (the public node runs at node.deso.org/api/v0), a GraphQL endpoint, the DeSo Identity service for derived-key authentication and transaction signing, a client-side TypeScript SDK (deso-protocol), a Python SDK, a Rosetta API implementation for exchange integrations, and an official MCP server for AI-assisted development. Originally launched as the BitClout prototype and backed by Pantera Capital, the project rebranded to DeSo and now powers a broad ecosystem of decentralized social apps.
image: https://node.deso.org/assets/deso/camelcase_logo_og.jpg
layout: provider
mcp_servers:
- description: Official Model Context Protocol server for DeSo blockchain development — exposes DeSo API documentation, SDK guidance, code generation, architecture, and UI/GraphQL helpers to AI coding agents.
  name: BitClout (DeSo) MCP Server
  slug: deso-mcp
modified: '2026-07-18'
name: BitClout (DeSo)
nav: Providers
network: true
overview: 'BitClout (DeSo) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Blockchain, Decentralized Social, and Web3.


  BitClout (DeSo)''s developer surface includes documentation, API reference, getting-started guide, support, authentication, changelog, sandbox, and 15 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 25.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 26.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.51
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 67.4
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 25.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bitclout-deso/bitclout-deso-2026-07-25T203136.png
security:
- kind: authentication
  name: BitClout (DeSo) Authentication
  slug: bitclout-deso-authentication
  summary_line: derived-keys/message-signing · 3 schemes
- kind: domain-security
  name: BitClout (DeSo) Domain Security
  slug: bitclout-deso-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bitclout-deso
tags:
- Company
- Cryptocurrency
- Blockchain
- Decentralized Social
- Web3
- Social Media
- NFT
- Creator Economy
website: https://www.deso.com/
---
