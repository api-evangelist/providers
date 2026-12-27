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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MCP server hosted inside the Unity Editor by the jp.shiranui-isuzu.unity-mcp package (Streamable HTTP on 127.0.0.1:<port>/mcp, bearer token, stateless), with a stdio bridge in isuzu-unity-cli. Tools c
  name: Unity MCP Server
  slug: unity-mcp-server
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/shiranui-isuzu-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/shiranui-isuzu-dev/cli/shiranui-isuzu-dev-cli.yml
  title: ''
  type: CLI
  url: cli/shiranui-isuzu-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/shiranui-isuzu-dev/conventions/shiranui-isuzu-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shiranui-isuzu-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/shiranui-isuzu-dev/authentication/shiranui-isuzu-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shiranui-isuzu-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/shiranui-isuzu-dev/lifecycle/shiranui-isuzu-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/shiranui-isuzu-dev-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/shiranui-isuzu-dev/mcp/shiranui-isuzu-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/shiranui-isuzu-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/shiranui-isuzu-dev/hosts/shiranui-isuzu-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/shiranui-isuzu-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/shiranui-isuzu-dev/integrations/shiranui-isuzu-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/shiranui-isuzu-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/shiranui-isuzu-dev/vendors/shiranui-isuzu-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/shiranui-isuzu-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/shiranui-isuzu-dev/packages/shiranui-isuzu-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/shiranui-isuzu-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/shiranui-isuzu-dev/packages/shiranui-isuzu-dev-packages.yml
  title: ''
  type: Packages
  url: packages/shiranui-isuzu-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/shiranui-isuzu-dev/security/shiranui-isuzu-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shiranui-isuzu-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unity-mcp.shiranui-isuzu.dev/en/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/isuzu-shiranui/UnityMCP/blob/main/README.en.md
- group: start
  title: ''
  type: GettingStarted
  url: https://unity-mcp.shiranui-isuzu.dev/en/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/isuzu-shiranui/UnityMCP
- group: operate
  title: ''
  type: Releases
  url: https://github.com/isuzu-shiranui/UnityMCP/releases
- group: operate
  title: Troubleshooting
  type: Support
  url: https://github.com/isuzu-shiranui/UnityMCP/blob/main/docs/en/troubleshooting.md
- group: build
  title: ''
  type: GitHubIssues
  url: https://github.com/isuzu-shiranui/UnityMCP/issues
- group: commercial
  title: ''
  type: License
  url: https://github.com/isuzu-shiranui/UnityMCP/blob/main/LICENSE
- group: other
  title: ''
  type: X
  url: https://x.com/Shiranui_Isuzu_
created: '2026-12-24'
description: 'Unity MCP is an open-source (MIT) Unity Editor package and native command line, published by the Japanese independent developer isuzu-shiranui (Shiranui Isuzu), that lets AI agents drive a running Unity Editor: read the Console, compile, run tests, browse and edit scenes, GameObjects, prefabs, assets, materials, shaders, Animator, Timeline and Recorder, and run builds. The Editor serves the Model Context Protocol itself over Streamable HTTP on 127.0.0.1 behind a bearer token, and the isuzu-unity-cli binary (NuGet, winget, GitHub releases, Claude Desktop extension) bridges stdio to it. It is a local developer tool listed in the MCP Registry as dev.shiranui-isuzu/unity-mcp, not a hosted API.'
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 111 tools listed.
  name: Unity MCP MCP Server
  slug: dev-shiranui-isuzu-unity-mcp
modified: '2026-12-24'
name: Unity MCP
nav: Providers
network: true
overview: 'Unity MCP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include MCP, Unity, Game Development, Developer Tools, and CLI.


  Unity MCP''s developer surface includes CLI, authentication, documentation, getting-started guide, support, and 16 more developer resources.'
plans:
- name: Unity MCP Plans Pricing
  plan_count: 0
  slug: shiranui-isuzu-dev-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Unity MCP Rate Limits
  slug: shiranui-isuzu-dev-rate-limits
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.6
      facet: regulatory
      mean: 15.1
      score: 11.1
      weight: 0.15
    base: 21.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.55
  coverage:
    artifact_dirs: 17
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 60.5
    discoverability: 53.3
    operational_transparency: 28.6
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Unity MCP Authentication
  slug: shiranui-isuzu-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Unity MCP Domain Security
  slug: shiranui-isuzu-dev-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: isuzu-unity-cli
  slug: shiranui-isuzu-dev-isuzu-unity-cli
  url: https://artifacts.apis.io/shiranui-isuzu-dev/skills/shiranui-isuzu-dev-isuzu-unity-cli.md
slug: shiranui-isuzu-dev
tags:
- MCP
- Unity
- Game Development
- Developer Tools
- CLI
- AI Agents
- Open Source
website: https://unity-mcp.shiranui-isuzu.dev/en/
---
