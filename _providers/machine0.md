---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The machine0 control plane for creating, managing, snapshotting and connecting to persistent cloud VMs. Exposed as a CLI (npm @machine0/cli) and a remote MCP server (Streamable HTTP, OAuth 2.0 + API k
  name: Machine0 Control Plane
  slug: machine0-control-plane
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/machine0/security/machine0-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/machine0-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://machine0.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.machine0.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.machine0.io/introduction/overview
- group: start
  title: ''
  type: Quickstart
  url: https://docs.machine0.io/introduction/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.machine0.io/introduction/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://machine0.io/changelog
- group: start
  title: ''
  type: Login
  url: https://app.machine0.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fdmtl
- group: commercial
  title: ''
  type: TermsOfService
  url: https://machine0.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://machine0.io/privacy
- group: build
  href: https://artifacts.apis.io/machine0/packages/machine0-packages.yml
  title: ''
  type: Packages
  url: packages/machine0-packages.yml
- group: build
  href: https://artifacts.apis.io/machine0/packages/machine0-packages.yml
  title: ''
  type: SDKs
  url: packages/machine0-packages.yml
- group: agent
  href: https://artifacts.apis.io/machine0/mcp/machine0-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/machine0-mcp.yml
- group: build
  href: https://artifacts.apis.io/machine0/cli/machine0-cli.yml
  title: ''
  type: CLI
  url: cli/machine0-cli.yml
- group: agent
  href: https://artifacts.apis.io/machine0/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/machine0/terms/machine0-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/machine0-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/machine0/privacy/machine0-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/machine0-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/machine0/eligibility/machine0-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/machine0-eligibility.yml
created: '2026-07-17'
description: Machine0 is a Y Combinator (S26)-backed infrastructure company, operated by Fundamental Software, that provides persistent, on-demand cloud virtual machines driven entirely from the command line and optimized for AI agents. The machine0 CLI ("Cloud VMs from the CLI") and a remote Model Context Protocol (MCP) server let you create, provision, snapshot, suspend and SSH into dedicated VMs — NixOS or Ubuntu, up to 60 vCPU / 240GB RAM with optional GPUs — across five regions (US East/West, UK, EU, Asia) with static IPs, HTTPS endpoints and per-minute billing. Suspend a VM to freeze its state and stop compute charges. Every CLI command supports JSON output and the MCP server exposes the same machine, image, SSH-key and remote-exec operations to agents.
image: https://machine0.io/opengraph-image?d0b124732c7005de
layout: provider
mcp_servers:
- description: Machine0 operates an official remote MCP server at https://app.machine0.io/mcp (Streamable HTTP transport, stateless, JSON responses) that gives AI agents the same infrastructure control as the CLI. A
  name: Machine0 MCP Server
  slug: machine0
modified: '2026-07-20'
name: Machine0
nav: Providers
network: true
overview: 'Machine0 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud, Infrastructure, Virtual Machines, and AI Agents.


  Machine0''s developer surface includes documentation, quickstart, pricing, changelog, CLI, and 14 more developer resources.'
random_paper: 13
scopes:
- name: Machine0 Scopes
  scope_count: 4
  slug: machine0-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    base: 31.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.79
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 59.9
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 33.8
  provenance:
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/machine0/machine0-2026-07-25T225816.png
security:
- kind: authentication
  name: Machine0 Authentication
  slug: machine0-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Machine0 Domain Security
  slug: machine0-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: machine0-provision-agent-vm
  slug: machine0-provision-agent-vm
  url: https://artifacts.apis.io/machine0/skills/machine0-provision-agent-vm.md
slug: machine0
tags:
- Company
- Cloud
- Infrastructure
- Virtual Machines
- AI Agents
- Developer Tools
- CLI
- MCP
website: https://machine0.io
---
