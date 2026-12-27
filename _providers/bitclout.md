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
- description: The HTTP API served by every DeSo node. It exposes transaction-construction endpoints (social, financial, NFT, DAO/token, associations, derived keys) and read/data endpoints (users, posts, profiles, N
  name: DeSo Backend API
  slug: deso-backend-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/bitclout/security/bitclout-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitclout-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.deso.org/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.deso.org/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.deso.org/deso-backend/api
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
- group: company
  title: ''
  type: Blog
  url: https://deso.org
- group: start
  title: ''
  type: SignUp
  url: https://identity.deso.org/
- group: agent
  href: https://artifacts.apis.io/bitclout/llms/bitclout-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bitclout-llms.txt
- group: build
  href: https://artifacts.apis.io/bitclout/packages/bitclout-packages.yml
  title: ''
  type: Packages
  url: packages/bitclout-packages.yml
- group: build
  href: https://artifacts.apis.io/bitclout/packages/bitclout-packages.yml
  title: ''
  type: SDKs
  url: packages/bitclout-packages.yml
- group: agent
  href: https://artifacts.apis.io/bitclout/mcp/bitclout-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bitclout-mcp.yml
- group: auth
  href: https://artifacts.apis.io/bitclout/authentication/bitclout-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bitclout-authentication.yml
- group: design
  href: https://artifacts.apis.io/bitclout/conventions/bitclout-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bitclout-conventions.yml
- group: design
  href: https://artifacts.apis.io/bitclout/lifecycle/bitclout-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bitclout-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bitclout/conformance/bitclout-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bitclout-conformance.yml
- group: design
  href: https://artifacts.apis.io/bitclout/data-model/bitclout-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bitclout-data-model.yml
created: '2026-07-17'
description: 'BitClout is the original social-token network that launched the DeSo (Decentralized Social) blockchain, an open, layer-1 chain purpose-built for storing social data — profiles, posts, follows, creator coins, NFTs, and messages — fully on-chain. Backed by a16z and other top venture firms, the project rebranded to DeSo and exposes everything through an API-first, permissionless developer surface: a JSON HTTP backend API served by every node (transaction construction plus read/data endpoints), the DeSo Identity Service for key management and transaction signing, a first-party TypeScript/JavaScript SDK (deso-protocol), a Rosetta API implementation for exchange integration, an open-source core node, and a hosted MCP server for agent-based development. Openfund, a fully on-chain order-book DEX, is the flagship application built on the stack.'
image: https://avatars.githubusercontent.com/u/72720753?v=4
layout: provider
mcp_servers:
- description: 'Official DeSo Protocol Model Context Protocol (MCP) server for DeSo blockchain development. Provides API documentation exploration, SDK guidance, code generation, architecture explanation, repository '
  name: BitClout MCP Server
  slug: deso-mcp
modified: '2026-07-18'
name: BitClout
nav: Providers
network: true
overview: 'BitClout is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Blockchain, Web3, Decentralized Social, and Social.


  BitClout''s developer surface includes documentation, API reference, getting-started guide, engineering blog, signup flow, authentication, and 12 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    base: 22.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.12
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 58.1
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 22.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bitclout/bitclout-2026-07-25T203135.png
security:
- kind: authentication
  name: BitClout Authentication
  slug: bitclout-authentication
  summary_line: derived-keys/transaction-signing · 3 schemes
- kind: domain-security
  name: BitClout Domain Security
  slug: bitclout-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bitclout
tags:
- Company
- Blockchain
- Web3
- Decentralized Social
- Social
- Cryptocurrency
- NFT
- Creator Economy
- Identity
- Developer Tools
website: https://docs.deso.org/
---
