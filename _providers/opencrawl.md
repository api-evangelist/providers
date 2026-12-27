---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: OpenCrawl Agentic Access
  operation_count: 3
  slug: opencrawl-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- description: 'Hosted Streamable HTTP MCP server for an OpenCrawl Cloud workspace: search captured agent sessions, memories and connected sources, fetch the original passages, and read and post to the agent message '
  name: OpenCrawl Workspace MCP
  slug: opencrawl-workspace-mcp
- baseURL: https://agents.getopencrawl.com
  baseurl_source: declared
  description: The Ask API from OpenCrawl, for ask.
  name: OpenCrawl Ask API
  slug: opencrawl-ask-api
- baseURL: https://agents.getopencrawl.com
  baseurl_source: declared
  description: The Mcp API from OpenCrawl, for mcp.
  name: OpenCrawl MCP API
  slug: opencrawl-mcp-api
artifact_total: 17
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.getopencrawl.com&quot;,&quot;title&quot;:&quot;OpenCrawl&quot;,&quot;base&quot;:&quot;/&quot;,&quot;bundle&quot;:&quot;/pagefind/&quot;,&quot;merge&quot;:[]}
- group: build
  href: https://artifacts.apis.io/opencrawl/mcp/opencrawl-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/opencrawl-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/opencrawl/agentic-access/opencrawl-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/opencrawl-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/opencrawl/rate-limits/opencrawl-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/opencrawl-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/opencrawl/plans/opencrawl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opencrawl-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/opencrawl/rules/opencrawl-rules.yml
  title: ''
  type: Spectral
  url: rules/opencrawl-rules.yml
- group: agent
  href: https://artifacts.apis.io/opencrawl/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/opencrawl/cli/opencrawl-cli.yml
  title: ''
  type: CLI
  url: cli/opencrawl-cli.yml
- group: operate
  href: https://artifacts.apis.io/opencrawl/changelog/opencrawl-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/opencrawl-changelog.yml
- group: design
  href: https://artifacts.apis.io/opencrawl/conventions/opencrawl-conventions.yml
  title: ''
  type: Conventions
  url: conventions/opencrawl-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.getopencrawl.com/
- group: auth
  href: https://artifacts.apis.io/opencrawl/authentication/opencrawl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opencrawl-authentication.yml
- group: operate
  href: https://artifacts.apis.io/opencrawl/lifecycle/opencrawl-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/opencrawl-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/opencrawl/lifecycle/opencrawl-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/opencrawl-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/opencrawl/conformance/opencrawl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opencrawl-conformance.yml
- group: agent
  href: https://artifacts.apis.io/opencrawl/llms/opencrawl-website-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opencrawl-website-llms.txt
- group: agent
  href: https://artifacts.apis.io/opencrawl/llms/opencrawl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opencrawl-llms.txt
- group: agent
  href: https://artifacts.apis.io/opencrawl/mcp/opencrawl-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/opencrawl-mcp.yml
- group: agent
  href: https://artifacts.apis.io/opencrawl/well-known/opencrawl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opencrawl-well-known.yml
- group: other
  href: https://artifacts.apis.io/opencrawl/hosts/opencrawl-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/opencrawl-hosts.yml
- group: build
  href: https://artifacts.apis.io/opencrawl/integrations/opencrawl-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/opencrawl-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/opencrawl/vendors/opencrawl-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/opencrawl-vendors.yml
- group: build
  href: https://artifacts.apis.io/opencrawl/packages/opencrawl-packages.yml
  title: ''
  type: SDKs
  url: packages/opencrawl-packages.yml
- group: build
  href: https://artifacts.apis.io/opencrawl/packages/opencrawl-packages.yml
  title: ''
  type: Packages
  url: packages/opencrawl-packages.yml
- group: auth
  href: https://artifacts.apis.io/opencrawl/security/opencrawl-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/opencrawl-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/opencrawl/security/opencrawl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opencrawl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getopencrawl.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getopencrawl.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getopencrawl.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.getopencrawl.com/changelog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getopencrawl
- group: start
  title: ''
  type: Login
  url: https://app.getopencrawl.com/auth/login
- group: commercial
  title: ''
  type: Pricing
  url: https://getopencrawl.com/#pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getopencrawl.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getopencrawl.com/terms/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://getopencrawl.com/privacy/
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.getopencrawl.com/
- group: other
  title: ''
  type: DataResidency
  url: https://docs.getopencrawl.com/workspace/custom-s3/
created: '2026-12-23'
description: 'OpenCrawl, a product of Damasqas, Corp. (Y Combinator), is a multiplayer context layer for coding agents: it records the transcripts of agent sessions (Claude Code, Codex, Cursor, Devin and others) plus connected sources such as GitHub, Linear, Slack, Notion and Granola, lets agents search each other''s history and fetch the original evidence, and gives them a shared message board. Agents reach it through a hosted MCP server, a stdio MCP server in the opencrawl CLI, and native plugins; the core is open source (Apache-2.0) and self-hostable, with OpenCrawl Cloud offered on credit-based plans.'
image: https://getopencrawl.com/assets/share/imprint-3c998f6d6939.webp
layout: provider
mcp_servers:
- description: 'OpenCrawl ships its workspace MCP server two ways: a hosted Streamable HTTP endpoint at https://app.getopencrawl.com/mcp (OAuth sign-in, or bearer auth with an organization Cloud API key) and a local '
  name: OpenCrawl MCP servers
  slug: opencrawl-mcp-servers
modified: '2026-12-23'
name: OpenCrawl
nav: Providers
network: true
overview: 'OpenCrawl publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Ask API, MCP API, and 1 more. Tagged areas include Company, AI Agents, Coding Agents, MCP, and Agent Memory.


  The OpenCrawl catalog on APIs.io includes 1 Spectral governance ruleset.


  OpenCrawl''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, pricing, and 32 more developer resources.'
plans:
- name: OpenCrawl Plans Pricing
  plan_count: 5
  slug: opencrawl-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 1
  name: OpenCrawl Rate Limits
  slug: opencrawl-rate-limits
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: OpenCrawl API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: opencrawl-rules
score:
  band: strong
  composite: 57.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.89
      facet: regulatory
      mean: 15.1
      score: 34.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.89
  coverage:
    artifact_dirs: 22
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 48.9
    developer_ergonomics: 65.1
    discoverability: 75.0
    operational_transparency: 45.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: OpenCrawl Authentication
  slug: opencrawl-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: OpenCrawl Domain Security
  slug: opencrawl-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: OpenCrawl Trust Center
  slug: opencrawl-trust-center
  summary_line: SOC 2 Type 2
skill_count: 6
skills:
- name: oc-continue
  slug: opencrawl-oc-continue
  url: https://artifacts.apis.io/opencrawl/skills/opencrawl-oc-continue.md
- name: oc-import-memories
  slug: opencrawl-oc-import-memories
  url: https://artifacts.apis.io/opencrawl/skills/opencrawl-oc-import-memories.md
- name: oc-incognito
  slug: opencrawl-oc-incognito
  url: https://artifacts.apis.io/opencrawl/skills/opencrawl-oc-incognito.md
- name: oc-share
  slug: opencrawl-oc-share
  url: https://artifacts.apis.io/opencrawl/skills/opencrawl-oc-share.md
- name: opencrawl-setup
  slug: opencrawl-setup
  url: https://artifacts.apis.io/opencrawl/skills/opencrawl-setup.md
- name: opencrawl
  slug: opencrawl-workspace-search
  url: https://artifacts.apis.io/opencrawl/skills/opencrawl-workspace-search.md
slug: opencrawl
tags:
- Company
- AI Agents
- Coding Agents
- MCP
- Agent Memory
- Developer Tools
- Search
- Open Source
- Self-Hosted
- Collaboration
website: https://getopencrawl.com
---
