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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Pinata API provides endpoints for IPFS file storage and management as documented in the API Reference.
  name: Pinata API
  slug: pinata-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/go-pinata/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/go-pinata/plans/go-pinata-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/go-pinata-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/go-pinata/authentication/go-pinata-authentication.yml
  title: ''
  type: Authentication
  url: authentication/go-pinata-authentication.yml
- group: agent
  href: https://artifacts.apis.io/go-pinata/llms/go-pinata-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/go-pinata-llms.txt
- group: other
  href: https://artifacts.apis.io/go-pinata/a2a/go-pinata-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/go-pinata-a2a.yml
- group: agent
  href: https://artifacts.apis.io/go-pinata/mcp/go-pinata-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/go-pinata-mcp.yml
- group: auth
  href: https://artifacts.apis.io/go-pinata/well-known/go-pinata-knowledge-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/go-pinata-knowledge-security.txt
- group: auth
  href: https://artifacts.apis.io/go-pinata/well-known/go-pinata-event-types-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/go-pinata-event-types-security.txt
- group: agent
  href: https://artifacts.apis.io/go-pinata/well-known/go-pinata-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/go-pinata-well-known.yml
- group: other
  href: https://artifacts.apis.io/go-pinata/hosts/go-pinata-hosts.yml
  title: ''
  type: Hosts
  url: hosts/go-pinata-hosts.yml
- group: other
  href: https://artifacts.apis.io/go-pinata/vendors/go-pinata-vendors.yml
  title: ''
  type: Vendors
  url: vendors/go-pinata-vendors.yml
- group: build
  href: https://artifacts.apis.io/go-pinata/packages/go-pinata-packages.yml
  title: ''
  type: SDKs
  url: packages/go-pinata-packages.yml
- group: build
  href: https://artifacts.apis.io/go-pinata/packages/go-pinata-packages.yml
  title: ''
  type: Packages
  url: packages/go-pinata-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pinata.cloud/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://pinata.statuspage.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://pinata.cloud/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PinataCloud
- group: company
  title: ''
  type: Blog
  url: https://pinata.cloud/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.pinata.cloud/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.pinata.cloud/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pinata.cloud/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.mypinata.cloud/ipfs/bafkreig535s7dg4gokb37cl3khns7uaq5sqauyzdur2picd76xfzowd5m4
- group: auth
  href: https://artifacts.apis.io/go-pinata/security/go-pinata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/go-pinata-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pinata.cloud/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.pinata.cloud/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.pinata.cloud/.well-known/skills/index.json
coverage:
  checked: '2026-12-02'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the API host or docs host.
  evidence:
  - status: 404
    url: https://api.pinata.cloud/openapi.json
  - status: 404
    url: https://api.pinata.cloud/openapi.yaml
  - status: 404
    url: https://api.pinata.cloud/swagger.json
  - status: 404
    url: https://api.pinata.cloud/v1/openapi.json
  - status: 404
    url: https://api.pinata.cloud/api-docs
  - status: 404
    url: https://api.pinata.cloud/docs
  - status: 404
    url: https://api.pinata.cloud/redoc
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Pinata provides developers with tools to store, manage, and retrieve files on the decentralized IPFS network. Since 2018, Pinata offers a suite of services including private IPFS storage, file uploads, KV storage, access control, analytics, workspaces, and dedicated gateways, empowering developers to build scalable, secure applications without managing infrastructure.
image: https://framerusercontent.com/assets/cTpX2tRRi82714xgNek1a8114Jk.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.pinata.cloud.
  name: Pinata MCP Server
  slug: go-pinata-mcp-yml
modified: '2026-12-02'
name: Pinata
nav: Providers
network: true
overview: 'Pinata is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include IPFS, Decentralized Storage, File Uploads, Developer Tools, and Private IPFS.


  Pinata''s developer surface includes authentication, pricing, engineering blog, API reference, getting-started guide, documentation, and 20 more developer resources.'
plans:
- name: Pinata Plans Pricing
  plan_count: 4
  slug: go-pinata-plans-pricing
random_paper: 16
score:
  band: thin
  composite: 33.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    base: 33.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.9
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 64.4
    discoverability: 85.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.9
  provenance:
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/go-pinata/go-pinata-2026-12-08T212619.png
security:
- kind: authentication
  name: Pinata Authentication
  slug: go-pinata-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Pinata Domain Security
  slug: go-pinata-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: go-pinata
tags:
- IPFS
- Decentralized Storage
- File Uploads
- Developer Tools
- Private IPFS
website: https://pinata.cloud/
---
