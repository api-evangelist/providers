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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 14.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Read-only, keyless MCP server (Streamable HTTP) for coding agents, documented in components.dryl.dev/llms.txt. It exposes four tools: search_components, get_component, get_tokens and validate_markup ('
  name: DRYL Components MCP Server
  slug: dryl-components-mcp-server
- description: Remote MCP server (Streamable HTTP) for DRYL Bot, the same maintainer's Discord bot, listed in the official MCP Registry as io.github.Zimpi/dryl-bot. It requires a per-Discord-server Bearer access key
  name: DRYL Bot MCP Server
  slug: dryl-bot-mcp-server
artifact_total: 14
common:
- group: design
  href: https://artifacts.apis.io/dryl-dev/components/dryl-dev-components.yml
  title: ''
  type: Components
  url: components/dryl-dev-components.yml
- group: operate
  href: https://artifacts.apis.io/dryl-dev/changelog/dryl-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dryl-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/dryl-dev/conventions/dryl-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dryl-dev-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/Zimpi/DRYL.Components/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/dryl-dev/security/dryl-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dryl-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dryl-dev/authentication/dryl-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dryl-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/dryl-dev/lifecycle/dryl-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dryl-dev-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/dryl-dev/llms/dryl-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dryl-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/dryl-dev/mcp/dryl-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dryl-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/dryl-dev/hosts/dryl-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dryl-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/dryl-dev/vendors/dryl-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dryl-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dryl-dev/security/dryl-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dryl-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://components.dryl.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://components.dryl.dev/components
- group: start
  title: ''
  type: GettingStarted
  url: https://components.dryl.dev/components/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Zimpi
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/Zimpi/DRYL.Components
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/cs8XNJw2gH
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://components.dryl.dev/datenschutz
- group: other
  title: ''
  type: Imprint
  url: https://components.dryl.dev/impressum
created: '2026-12-24'
description: 'DRYL Components is an open-source (MIT) Blazor Server and WebAssembly UI component library built by developer Jan Zimprich, distributed on NuGet as DRYL.Components. It targets .NET 8, 9 and 10 with zero JavaScript dependencies, glassy animated surfaces and two color modes, and treats AI as a first-class UI state: a DrylAiScope wrapper lets AI-aware components show thinking, streaming, generated and proposed states. The companion DRYL.Components.Agents package connects the Microsoft Agent Framework to the interface, rendering tool calls, UI tools, an AI Canvas and voice mode as components.'
examples:
- key_count: 3
  name: DRYL Components Mcp Initialize
  slug: dryl-dev-mcp-initialize
- key_count: 3
  name: DRYL Components Mcp Tools List
  slug: dryl-dev-mcp-tools-list
image: https://components.dryl.dev/favicon.png
json_schemas:
- name: get_component input
  property_count: 1
  slug: dryl-dev-mcp-get-component-input
- name: get_tokens input
  property_count: 1
  slug: dryl-dev-mcp-get-tokens-input
- name: search_components input
  property_count: 2
  slug: dryl-dev-mcp-search-components-input
- name: validate_markup input
  property_count: 1
  slug: dryl-dev-mcp-validate-markup-input
layout: provider
mcp_servers:
- description: Remote MCP server at components.dryl.dev over streamable HTTP; 4 tools listed.
  name: DRYL Components MCP Server
  slug: dryl-components
modified: '2026-12-24'
name: DRYL Components
nav: Providers
network: true
overview: 'DRYL Components is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Blazor, UI Components, .NET, and Open Source.


  DRYL Components'' developer surface includes changelog, authentication, documentation, getting-started guide, and 16 more developer resources.'
plans:
- name: DRYL Components Plans Pricing
  plan_count: 0
  slug: dryl-dev-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: DRYL Components Rate Limits
  slug: dryl-dev-rate-limits
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.89
      facet: regulatory
      mean: 15.1
      score: 21.0
      weight: 0.15
    base: 27.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.17
  coverage:
    artifact_dirs: 19
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 22.1
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: DRYL Components Authentication
  slug: dryl-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: DRYL Components Domain Security
  slug: dryl-dev-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: DRYL Components Vulnerability Disclosure
  slug: dryl-dev-vulnerability-disclosure
  summary_line: contact published
slug: dryl-dev
tags:
- Company
- Blazor
- UI Components
- .NET
- Open Source
- Artificial Intelligence
- AI Agents
website: https://components.dryl.dev/
---
