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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Bit is API-first: every aspect exposes a programmatic API that also composes into a GraphQL API used by the CLI, web UI, and Bit Cloud. The hosted GraphQL endpoint is served from api.v2.bit.cloud/grap'
  name: Bit Cloud GraphQL API
  slug: bit-cloud-graphql-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://bit.cloud/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://bit.dev/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://bit.dev/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://bit.dev/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://bit.dev/docs/getting-started/installing-bit/installing-bit/
- group: start
  title: ''
  type: Quickstart
  url: https://bit.dev/docs/quick-start/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/teambit
- group: company
  title: ''
  type: Blog
  url: https://bit.cloud/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://bit.cloud/pricing
- group: start
  title: ''
  type: Login
  url: https://bit.cloud/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bit.cloud/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bit.cloud/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bit.cloud
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/teambit/bit/releases
- group: operate
  href: https://artifacts.apis.io/bit/changelog/bit-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bit-changelog.yml
- group: build
  href: https://artifacts.apis.io/bit/cli/bit-cli.yml
  title: ''
  type: CLI
  url: cli/bit-cli.yml
- group: agent
  href: https://artifacts.apis.io/bit/mcp/bit-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bit-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bit/skills/bit-cli.md
  title: ''
  type: AgentSkill
  url: skills/bit-cli.md
- group: build
  href: https://artifacts.apis.io/bit/packages/bit-packages.yml
  title: ''
  type: Packages
  url: packages/bit-packages.yml
- group: auth
  href: https://artifacts.apis.io/bit/authentication/bit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bit-authentication.yml
- group: design
  href: https://artifacts.apis.io/bit/conventions/bit-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bit-conventions.yml
- group: design
  href: https://artifacts.apis.io/bit/conformance/bit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bit-conformance.yml
- group: design
  href: https://artifacts.apis.io/bit/lifecycle/bit-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bit-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/bit/security/bit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bit-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bit/llms/bit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bit-llms.txt
created: '2026-07-17'
description: 'Bit (teambit) is the platform for the modular web — a build system and cloud for component-driven development. Bit lets teams create, version, and share reusable components as standard npm packages across projects and frameworks (React, Vue, Angular, Node.js, Next.js and more), with independent build, test, and CI/CD per component. Every Bit feature is API-first: an aspect-based programmatic API plus a GraphQL API power the CLI, the web UI, and Bit Cloud. Bit ships a built-in Model Context Protocol (MCP) server and a published Claude Agent Skill so AI agents can intelligently create and reuse components without duplication. Backed by Insight Partners.'
image: https://avatars.githubusercontent.com/u/24789812?v=4
layout: provider
mcp_servers:
- description: Bit ships a built-in Model Context Protocol server as part of the Bit CLI, enabling AI agents (Cursor, GitHub Copilot, Claude Code, Windsurf) to create and reuse components, inspect component/workspac
  name: Bit MCP Server
  slug: bit
modified: '2026-07-18'
name: Bit
nav: Providers
network: true
overview: 'Bit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, DevOps, Component Development, Frontend, and Monorepo.


  Bit''s developer surface includes documentation, API reference, getting-started guide, quickstart, engineering blog, pricing, changelog, and 18 more developer resources.'
random_paper: 39
score:
  band: thin
  composite: 30.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    base: 30.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.74
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 67.4
    discoverability: 71.7
    operational_transparency: 33.3
  previous_composite: 30.7
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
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
screenshot: https://apis.io/screenshots/bit/bit-2026-07-25T203125.png
security:
- kind: authentication
  name: Bit Authentication
  slug: bit-authentication
  summary_line: token/oauth-browser-login · 2 schemes
- kind: domain-security
  name: Bit Domain Security
  slug: bit-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: bit-cli
  slug: bit-cli
  url: https://artifacts.apis.io/bit/skills/bit-cli.md
slug: bit
tags:
- Company
- DevOps
- Component Development
- Frontend
- Monorepo
- npm
- GraphQL
- CLI
- MCP
- Developer Tools
- AI Agents
website: https://bit.cloud/
---
