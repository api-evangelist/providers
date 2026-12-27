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
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
  score: 12.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Local stdio MCP server (@mnemosyne_os/mcp) that lets Claude Desktop, Claude Code, Cursor and any MCP client query the user's local vaults, write decisions back, manage the human's backlog and calendar
  name: Mnemosyne OS MCP Server
  slug: mnemosyne-os-mcp-server
- description: Local WebSocket JSON-RPC interface served by the running desktop app on 127.0.0.1:7799 and wrapped by @mnemosyne_os/sdk. A separate program registers a manifest, the user grants rights in a system win
  name: Mnemosyne OS SDK (App Layer 2)
  slug: mnemosyne-os-sdk
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/mnemosyne-os-io/rate-limits/mnemosyne-os-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mnemosyne-os-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mnemosyne-os-io/plans/mnemosyne-os-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mnemosyne-os-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/mnemosyne-os-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/mnemosyne-os-io/cli/mnemosyne-os-io-cli.yml
  title: ''
  type: CLI
  url: cli/mnemosyne-os-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/mnemosyne-os-io/changelog/mnemosyne-os-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mnemosyne-os-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/mnemosyne-os-io/conventions/mnemosyne-os-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mnemosyne-os-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mnemosyne-os-io/security/mnemosyne-os-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/mnemosyne-os-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mnemosyne-os-io/authentication/mnemosyne-os-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mnemosyne-os-io-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://mnemosyne-os.io/dev
- group: design
  href: https://artifacts.apis.io/mnemosyne-os-io/lifecycle/mnemosyne-os-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mnemosyne-os-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mnemosyne-os-io/conformance/mnemosyne-os-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mnemosyne-os-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mnemosyne-os-io/llms/mnemosyne-os-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mnemosyne-os-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/mnemosyne-os-io/llms/mnemosyne-os-io-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mnemosyne-os-io-docs-llms.txt
- group: agent
  href: https://artifacts.apis.io/mnemosyne-os-io/mcp/mnemosyne-os-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mnemosyne-os-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/mnemosyne-os-io/well-known/mnemosyne-os-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mnemosyne-os-io-security.txt
- group: agent
  href: https://artifacts.apis.io/mnemosyne-os-io/well-known/mnemosyne-os-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mnemosyne-os-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/mnemosyne-os-io/hosts/mnemosyne-os-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mnemosyne-os-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/mnemosyne-os-io/integrations/mnemosyne-os-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/mnemosyne-os-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mnemosyne-os-io/vendors/mnemosyne-os-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mnemosyne-os-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/mnemosyne-os-io/packages/mnemosyne-os-io-packages.yml
  title: ''
  type: SDKs
  url: packages/mnemosyne-os-io-packages.yml
- group: build
  href: https://artifacts.apis.io/mnemosyne-os-io/packages/mnemosyne-os-io-packages.yml
  title: ''
  type: Packages
  url: packages/mnemosyne-os-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/mnemosyne-os-io/security/mnemosyne-os-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mnemosyne-os-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mnemosyne-os-io/security/mnemosyne-os-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mnemosyne-os-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mnemosyne-os.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mnemosyne-os.io/dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mnemosyne-os.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mnemosyne-os.io/category/getting-started
- group: company
  title: ''
  type: Blog
  url: https://mnemosyne-os.io/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://mnemosyne-os.io/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Mnemosyne-OS
- group: operate
  title: ''
  type: Roadmap
  url: https://mnemosyne-os.io/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://mnemosyne-os.io/licence
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mnemosyne-os.io/cgv
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mnemosyne-os.io/confidentialite
- group: operate
  title: ''
  type: Support
  url: https://mnemosyne-os.io/contact
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/Mnemosyne-OS/Mnemosyne-Neural-OS/releases
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@MNEMOSYNE-OS
- group: other
  title: ''
  type: X
  url: https://x.com/MNEMOSYNE_OS
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://mnemosyne-os.io/confidentialite
- group: other
  title: ''
  type: DataResidency
  url: https://mnemosyne-os.io/local-first
created: '2026-12-25'
description: 'Mnemosyne OS (Infinity Edition) is a sovereign, local-first memory operating system for Windows, macOS and Linux, published by XPACEGEMS LLC (Miami). It indexes a person''s documents, notes, code and agent conversations into encrypted vaults on their own machine and recalls them by meaning, with local or user-chosen cloud models. Developers build on it through open MIT packages under the @mnemosyne_os npm scope: a local MCP server that gives Claude Code, Cursor and other agents governed memory, a Layer 2 SDK speaking WebSocket JSON-RPC on 127.0.0.1:7799, a cartridge SDK for in-app iframe apps, and the MnemoForge CLI. The desktop app and memory engine are closed source.'
image: https://mnemosyne-os.io/og/default.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 40 tools listed.
  name: Mnemosyne OS MCP server
  slug: io-github-mnemosyne-os-mcp
modified: '2026-12-25'
name: Mnemosyne OS
nav: Providers
network: true
overview: 'Mnemosyne OS is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Memory, Local-First, AI Agents, and MCP.


  Mnemosyne OS''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, engineering blog, pricing, and 33 more developer resources.'
plans:
- name: Mnemosyne OS Plans Pricing
  plan_count: 3
  slug: mnemosyne-os-io-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 3
  name: Mnemosyne OS Rate Limits
  slug: mnemosyne-os-io-rate-limits
score:
  band: developing
  composite: 46.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.83
      facet: regulatory
      mean: 15.1
      score: 40.6
      weight: 0.15
    base: 43.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.95
  coverage:
    artifact_dirs: 18
    catalog_earned: 56.0
    catalog_earned_first_party: 24.0
    catalog_gap: 59.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 72.1
    discoverability: 73.3
    operational_transparency: 69.0
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Mnemosyne OS Authentication
  slug: mnemosyne-os-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Mnemosyne OS Domain Security
  slug: mnemosyne-os-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mnemosyne OS Vulnerability Disclosure
  slug: mnemosyne-os-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: mnemosyne-memory
  slug: mnemosyne-os-io-mnemosyne-memory
  url: https://artifacts.apis.io/mnemosyne-os-io/skills/mnemosyne-os-io-mnemosyne-memory.md
slug: mnemosyne-os-io
tags:
- Company
- Memory
- Local-First
- AI Agents
- MCP
- Knowledge Management
- Desktop Software
- SDK
- Personal Knowledge Base
website: https://mnemosyne-os.io/
---
