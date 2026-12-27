---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    consent_identity: signal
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
  score: 13.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public remote MCP server (Streamable HTTP, JSON-RPC) giving AI agents citable, SHA-pinned access to ECMA-262 and ECMA-402 clauses, edition diffs, test262 and TC39 proposals. A live anonymous tools/lis
  name: tc39-mcp
  slug: tc39-mcp
- description: Public remote MCP server giving AI agents citable access to WebAssembly instructions, sections, types, proposals and versioned specifications. A live anonymous tools/list on 2026-12-24 returned 9 tool
  name: wasm-mcp
  slug: wasm-mcp
artifact_total: 14
common:
- group: operate
  href: https://artifacts.apis.io/xyzzylabs-ai/rate-limits/xyzzylabs-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/xyzzylabs-ai-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/xyzzylabs-ai/changelog/xyzzylabs-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/xyzzylabs-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/xyzzylabs-ai/conventions/xyzzylabs-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/xyzzylabs-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/xyzzylabs-ai/security/xyzzylabs-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/xyzzylabs-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/xyzzylabs-ai/authentication/xyzzylabs-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xyzzylabs-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/xyzzylabs-ai/lifecycle/xyzzylabs-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/xyzzylabs-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/xyzzylabs-ai/conformance/xyzzylabs-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xyzzylabs-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/xyzzylabs-ai/llms/xyzzylabs-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xyzzylabs-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/xyzzylabs-ai/mcp/xyzzylabs-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/xyzzylabs-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/xyzzylabs-ai/well-known/xyzzylabs-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/xyzzylabs-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/xyzzylabs-ai/well-known/xyzzylabs-ai-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/xyzzylabs-ai-mcp-security.txt
- group: agent
  href: https://artifacts.apis.io/xyzzylabs-ai/well-known/xyzzylabs-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xyzzylabs-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/xyzzylabs-ai/hosts/xyzzylabs-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/xyzzylabs-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/xyzzylabs-ai/vendors/xyzzylabs-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/xyzzylabs-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/xyzzylabs-ai/packages/xyzzylabs-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/xyzzylabs-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/xyzzylabs-ai/packages/xyzzylabs-ai-packages.yml
  title: ''
  type: Packages
  url: packages/xyzzylabs-ai-packages.yml
- group: company
  title: ''
  type: Website
  url: https://xyzzylabs.ai/
- group: auth
  href: https://artifacts.apis.io/xyzzylabs-ai/security/xyzzylabs-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/xyzzylabs-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/xyzzylabs-ai/security/xyzzylabs-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xyzzylabs-ai-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mcp.xyzzylabs.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://mcp.xyzzylabs.ai/tc39/
- group: start
  title: ''
  type: GettingStarted
  url: https://mcp.xyzzylabs.ai/tc39/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://mcp.xyzzylabs.ai/tc39/tools
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/xyzzylabs
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/xyzzylabs/tc39-mcp
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xyzzylabs.ai/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xyzzylabs.ai/privacy/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://xyzzylabs.ai/llms.txt
created: '2026-12-24'
description: xyzzy_labs is an independent AI lab in Barcelona, founded by Sergei Rubanov, that builds open-source infrastructure and applied research around agents, memory and citable data. Its public MCP catalog at mcp.xyzzylabs.ai hosts tc39-mcp, a Model Context Protocol server giving AI agents structural, SHA-pinned lookup of the ECMA-262 and ECMA-402 (TC39) specifications with clause search, cross-references, edition diffs, test262 and proposal lookup, available locally over stdio or hosted on a Cloudflare Worker, plus a companion WebAssembly reference MCP server.
examples:
- key_count: 3
  name: xyzzy_labs Mcp Catalog
  slug: xyzzylabs-ai-mcp-catalog
- key_count: 3
  name: xyzzy_labs Tc39 Mcp Initialize
  slug: xyzzylabs-ai-tc39-mcp-initialize
- key_count: 3
  name: xyzzy_labs Tc39 Mcp Tools List
  slug: xyzzylabs-ai-tc39-mcp-tools-list
- key_count: 3
  name: xyzzy_labs Wasm Mcp Initialize
  slug: xyzzylabs-ai-wasm-mcp-initialize
- key_count: 3
  name: xyzzy_labs Wasm Mcp Tools List
  slug: xyzzylabs-ai-wasm-mcp-tools-list
image: https://xyzzylabs.ai/og/default.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.xyzzylabs.ai over streamable HTTP; 17 tools listed.
  name: xyzzy_labs tc39-mcp MCP server
  slug: tc39-mcp
- description: Remote MCP server at mcp.xyzzylabs.ai over streamable HTTP; 9 tools listed.
  name: xyzzy_labs wasm-mcp MCP server
  slug: wasm-mcp
modified: '2026-12-24'
name: xyzzy_labs
nav: Providers
network: true
overview: 'xyzzy_labs is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Research, MCP, MCP Server, and Open Source.


  xyzzy_labs'' developer surface includes changelog, authentication, documentation, getting-started guide, API reference, and 23 more developer resources.'
plans:
- name: xyzzy_labs Plans Pricing
  plan_count: 0
  slug: xyzzylabs-ai-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 2
  name: xyzzy_labs Rate Limits
  slug: xyzzylabs-ai-rate-limits
score:
  band: thin
  composite: 33.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 31.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.64
  coverage:
    artifact_dirs: 18
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 85.0
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: xyzzy_labs Authentication
  slug: xyzzylabs-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: xyzzy_labs Domain Security
  slug: xyzzylabs-ai-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: xyzzy_labs Vulnerability Disclosure
  slug: xyzzylabs-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: xyzzylabs-ai
tags:
- Company
- AI Research
- MCP
- MCP Server
- Open Source
- JavaScript
- ECMAScript
- TC39
- WebAssembly
- AI Agents
website: https://xyzzylabs.ai/
---
