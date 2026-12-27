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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Programmatic trading and market-data API for global markets, options, futures, crypto and event contracts. Proprietary Protocol Buffers protocol spoken over TCP to a locally run OpenD gateway (default
  name: Futu OpenAPI
  slug: futu-openapi
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/futu/grpc/futu-Trd_PlaceOrder.proto
  title: ''
  type: Protobuf
  url: grpc/futu-Trd_PlaceOrder.proto
- group: other
  href: https://artifacts.apis.io/futu/grpc/futu-Trd_Common.proto
  title: ''
  type: Protobuf
  url: grpc/futu-Trd_Common.proto
- group: other
  href: https://artifacts.apis.io/futu/grpc/futu-Qot_GetSecuritySnapshot.proto
  title: ''
  type: Protobuf
  url: grpc/futu-Qot_GetSecuritySnapshot.proto
- group: other
  href: https://artifacts.apis.io/futu/grpc/futu-Qot_GetBasicQot.proto
  title: ''
  type: Protobuf
  url: grpc/futu-Qot_GetBasicQot.proto
- group: other
  href: https://artifacts.apis.io/futu/grpc/futu-Qot_Common.proto
  title: ''
  type: Protobuf
  url: grpc/futu-Qot_Common.proto
- group: other
  href: https://artifacts.apis.io/futu/grpc/futu-KeepAlive.proto
  title: ''
  type: Protobuf
  url: grpc/futu-KeepAlive.proto
- group: other
  href: https://artifacts.apis.io/futu/grpc/futu-InitConnect.proto
  title: ''
  type: Protobuf
  url: grpc/futu-InitConnect.proto
- group: other
  href: https://artifacts.apis.io/futu/grpc/futu-Common.proto
  title: ''
  type: Protobuf
  url: grpc/futu-Common.proto
- group: agent
  href: https://artifacts.apis.io/futu/mcp/futu-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/futu-mcp.yml
- group: other
  href: https://artifacts.apis.io/futu/hosts/futu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/futu-hosts.yml
- group: build
  href: https://artifacts.apis.io/futu/integrations/futu-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/futu-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/futu/vendors/futu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/futu-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://futuholdings.com/en-us/news
- group: company
  title: ''
  type: Blog
  url: https://futuholdings.com/en-us/news
- group: company
  title: ''
  type: Website
  url: https://futuholdings.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://openapi.futunn.com/futu-api-doc/en/
- group: docs
  title: ''
  type: Documentation
  url: https://openapi.futunn.com/futu-api-doc/en/
- group: docs
  title: ''
  type: APIReference
  url: https://static.futunn.com/upload/futu-api/Futu-API-Doc-en-Python.pdf
- group: start
  title: ''
  type: GettingStarted
  url: https://openapi.futunn.com/futu-api-doc/en/quick/opend-base.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FutunnOpen
- group: build
  href: https://artifacts.apis.io/futu/packages/futu-packages.yml
  title: ''
  type: Packages
  url: packages/futu-packages.yml
- group: build
  href: https://artifacts.apis.io/futu/packages/futu-packages.yml
  title: ''
  type: SDKs
  url: packages/futu-packages.yml
- group: other
  href: https://artifacts.apis.io/futu/grpc/futu-protobuf-index.yml
  title: ''
  type: Protobuf
  url: grpc/futu-protobuf-index.yml
- group: agent
  href: https://artifacts.apis.io/futu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/futu/mcp/futu-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/futu-mcp.yml
- group: design
  href: https://artifacts.apis.io/futu/conventions/futu-conventions.yml
  title: ''
  type: Conventions
  url: conventions/futu-conventions.yml
- group: design
  href: https://artifacts.apis.io/futu/conventions/futu-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/futu-conventions.yml
- group: auth
  href: https://artifacts.apis.io/futu/security/futu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/futu-domain-security.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/futunnopen/futu-agent-hub
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/futunnopen/futu-agent-plugin
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://futuholdings.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: 'Futu Holdings Limited (NASDAQ: FUTU), operator of the Futubull and moomoo platforms, is a digital brokerage and wealth-management technology company. Its Futu OpenAPI gives developers programmatic access to real-time and historical market data and to trading across Hong Kong, US, China A-share, Singapore, Malaysia and Japan markets, plus options, futures, cryptocurrency and event (prediction) contracts. Rather than an HTTP/REST API, Futu exposes a proprietary Protocol Buffers (proto2) protocol over TCP through a locally run OpenD gateway, with official Python, Java, C#, C++ and JavaScript SDKs and an official MCP-compatible Agent Skill hub. Backed by Hongshan and Ribbit Capital. The platform supports multi‑asset trading, real‑time analytics, and offers extensive API documentation for developers.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/futu.png
layout: provider
modified: '2026-10-06'
name: Futu
nav: Providers
network: true
overview: 'Futu is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, Fintech, Brokerage, and Trading.


  Futu''s developer surface includes engineering blog, documentation, API reference, getting-started guide, and 26 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 20.6
      score: 2.1
      weight: 0.15
    base: 25.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.2
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 53.5
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 23.2
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/futu/futu-2026-07-25T215329.png
security:
- kind: domain-security
  name: Futu Domain Security
  slug: futu-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: futuapi
  slug: futu-futuapi
  url: https://artifacts.apis.io/futu/skills/futu-futuapi.md
- name: install-futu-opend
  slug: futu-install-opend
  url: https://artifacts.apis.io/futu/skills/futu-install-opend.md
slug: futu
tags:
- Company
- Technology
- Fintech
- Brokerage
- Trading
- Market Data
- Stocks
- Options
- Investing
- Financial Services
website: https://futuholdings.com
---
