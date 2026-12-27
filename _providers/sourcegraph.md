---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    auth_clarity: served
    cli: quarter
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.4
  scored_at: '2026-12-26'
api_count: 10
apis:
- description: Versioned external REST API introduced in Sourcegraph 7.0 and intended as the stable integration surface going forward. Each Sourcegraph instance exposes its own /api-reference path where the live Ope
  name: Sourcegraph REST API
  slug: sourcegraph-rest-api
- description: The historical GraphQL API used by most Sourcegraph integrations to date. It is still available but Sourcegraph now recommends migrating to the versioned REST API for compatibility guarantees. Also ex
  name: Sourcegraph GraphQL API
  slug: sourcegraph-graphql-api
- description: Server-sent-event API that streams search results as they are produced, used by the Sourcegraph UI and by integrations that want incremental result delivery instead of batched responses. Exposed per-i
  name: Sourcegraph Streaming Search API
  slug: sourcegraph-streaming-search-api
- description: API surface for pulling usage and search analytics from a Sourcegraph instance.
  name: Sourcegraph Analytics API
  slug: sourcegraph-analytics-api
- description: Sourcegraph instances expose three distinct webhook surfaces. Outgoing webhooks (Site Admin > Configuration > Outgoing webhooks) push batch_change, changeset, and user:create events to external HTTP e
  name: Sourcegraph Webhooks
  slug: sourcegraph-webhooks
- description: Model Context Protocol server exposed by Sourcegraph so MCP-compatible AI agents can use Sourcegraph search and code intelligence as tools.
  name: Sourcegraph MCP Server
  slug: sourcegraph-mcp-server
- description: Cody is Sourcegraph's AI coding assistant. It runs inside VS Code and JetBrains IDEs, uses Sourcegraph code intelligence for codebase-aware context, and can write, explain, and fix code grounded in th
  name: Cody by Sourcegraph
  slug: cody
- description: Amp is Sourcegraph's frontier coding agent, designed for pay-as-you-go use against leading AI models. It ships a CLI for macOS, Linux, WSL, and Windows, supports plugins (slash commands in .agents/com
  name: Amp Coding Agent
  slug: amp
- description: Deep Search is a natural-language code research agent that answers complex questions about a codebase by combining Sourcegraph search, code intelligence, and AI.
  name: Sourcegraph Deep Search
  slug: deep-search
- description: src is Sourcegraph's command-line client for code search, code intelligence, batch changes, and administrative operations against a Sourcegraph instance.
  name: src CLI
  slug: src-cli
artifact_total: 37
common:
- group: commercial
  href: https://artifacts.apis.io/sourcegraph/plans/sourcegraph-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sourcegraph-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sourcegraph/rate-limits/sourcegraph-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sourcegraph-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sourcegraph/finops/sourcegraph-finops.yml
  title: ''
  type: FinOps
  url: finops/sourcegraph-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.sourcegraph.com/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/sourcegraph/cody-public-snapshot/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/sourcegraph/cody-public-snapshot/releases
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/sourcegraph/cody-public-snapshot/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/sourcegraph/security/sourcegraph-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sourcegraph-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sourcegraph/security/sourcegraph-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sourcegraph-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sourcegraph/security/sourcegraph-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sourcegraph-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://sourcegraph.com
- group: docs
  title: ''
  type: Documentation
  url: https://sourcegraph.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://sourcegraph.com/docs/api
- group: company
  title: ''
  type: Blog
  url: https://sourcegraph.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sourcegraph
- group: build
  title: Sourcegraph (public snapshot)
  type: GitHubRepository
  url: https://github.com/sourcegraph/sourcegraph-public-snapshot
- group: build
  title: Cody (public snapshot)
  type: GitHubRepository
  url: https://github.com/sourcegraph/cody-public-snapshot
- group: build
  title: amp-contrib (Amp slash commands and tool templates)
  type: GitHubRepository
  url: https://github.com/sourcegraph/amp-contrib
- group: build
  title: src CLI
  type: GitHubRepository
  url: https://github.com/sourcegraph/src-cli
- group: build
  title: src CLI
  type: CLI
  url: https://sourcegraph.com/docs
- group: build
  title: Amp CLI
  type: CLI
  url: https://ampcode.com
- group: agent
  title: Sourcegraph MCP Server
  type: MCPServer
  url: https://sourcegraph.com/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://ampcode.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://sourcegraph.com/docs
- group: commercial
  href: https://artifacts.apis.io/sourcegraph/data-license/sourcegraph-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sourcegraph-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sourcegraph/codeprobe
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sourcegraph/sourcegraph-mcp-library
created: '2026-05-23'
description: Sourcegraph is a code intelligence platform that lets developers and AI agents search, navigate, understand, and modify code across very large, multi-repo codebases. The platform pairs classic code search and code intelligence (jump-to-definition, references, batch changes) with AI products — Cody (in-IDE AI coding assistant), Amp (frontier coding agent with its own CLI and plugin system), and Deep Search (a natural-language code research agent). Sourcegraph instances expose a versioned external REST API introduced in v7.0, a streaming search API, an analytics API, webhooks, an MCP server, and the historical GraphQL API kept available for migration. The src CLI is the long-standing command-line client.
features:
- description: Search across every branch of every repository on every code host connected to Sourcegraph.
  name: Multi-Repo Code Search
- description: Jump-to-definition, find references, hover documentation, and dependency graphs powered by SCIP indexes.
  name: Code Intelligence
- description: Apply large-scale code modifications across many repositories from a single specification.
  name: Batch Changes
- description: Codebase-aware AI assistant for writing, explaining, and fixing code inside VS Code and JetBrains.
  name: Cody AI Assistant
- description: Frontier coding agent with its own CLI, plugin model, and pay-as-you-go pricing.
  name: Amp Coding Agent
- description: Natural-language code research agent for complex questions about large codebases.
  name: Deep Search
- description: Stable, backwards-compatible REST API introduced in v7.0 with per-instance OpenAPI schema.
  name: Versioned REST API
- description: SSE streaming search and an analytics API for pulling usage data.
  name: Streaming Search and Analytics
- description: Push events to external systems and expose Sourcegraph as a tool surface to AI agents via MCP.
  name: Webhooks and MCP Server
finops:
- has_sources: false
  method: generated
  name: Sourcegraph Finops
  primary_unit: ''
  service_category: API
  slug: sourcegraph-finops
  template: true
graphqls:
- description: The historical GraphQL API used by most Sourcegraph integrations to date. It is still available but Sourcegraph now recommends migrating to the versioned REST API for compatibility guarantees. Also ex
  name: Sourcegraph GraphQL API
  slug: sourcegraph-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sourcegraph.png
integrations:
- description: Cody and Amp IDE integration for Visual Studio Code.
  name: VS Code
- description: Cody plugin for JetBrains IDEs.
  name: JetBrains
- description: Connects to all major code hosts.
  name: GitHub, GitLab, Bitbucket
- description: Exposes Sourcegraph as a tool to MCP-compatible AI agents.
  name: MCP Server
- description: Event push to CI, chat, and ticketing systems.
  name: Webhooks
layout: provider
mcp_servers:
- description: ''
  name: Sourcegraph MCP Server
  slug: api
modified: '2026-05-30'
name: Sourcegraph
nav: Providers
network: true
overview: 'Sourcegraph is listed with 10 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Code Intelligence, Code Search, Cody, AMP, and AI Coding Agents.


  Sourcegraph''s developer surface includes developer portal, documentation, API reference, engineering blog, CLI, pricing, support, and 20 more developer resources.'
plans:
- name: Sourcegraph Plans Pricing
  plan_count: 1
  slug: sourcegraph-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 2
  name: Sourcegraph Rate Limits
  slug: sourcegraph-rate-limits
score:
  band: thin
  composite: 27.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    - against: base
      contribution: -0.17
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 26.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.31
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 59.8
    discoverability: 61.7
    operational_transparency: 33.3
  open_source:
    applies: true
    score: 25.0
  previous_composite: 27.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sourcegraph/sourcegraph-2026-06-20T194223.png
security:
- kind: domain-security
  name: Sourcegraph Domain Security
  slug: sourcegraph-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Sourcegraph Vulnerability Disclosure
  slug: sourcegraph-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Sourcegraph Trust Center
  slug: sourcegraph-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: sourcegraph
tags:
- Code Intelligence
- Code Search
- Cody
- AMP
- AI Coding Agents
- GraphQL
- REST API
- MCP
use_cases:
- description: Find anything across millions of lines of code across many repositories.
  name: Code Search at Scale
- description: Use Cody and Amp to write, refactor, and fix code with codebase context.
  name: AI-Assisted Coding
- description: Apply consistent changes across hundreds of repositories with Batch Changes.
  name: Large-Scale Refactors
- description: Use Deep Search to answer architectural questions about an unfamiliar codebase.
  name: Codebase Research
- description: Expose Sourcegraph code intelligence as MCP tools for AI agents.
  name: Agentic Code Tooling
website: https://www.sourcegraph.com/
---
