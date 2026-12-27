---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 15.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Octocode is Muvon's open source Rust semantic code search and indexing tool. It runs as a Model Context Protocol server for AI assistants, over stdio by default or over HTTP on a user-chosen address w
  name: Octocode MCP Server
  slug: octocode-mcp-server
- description: OctoHub is Muvon's open source, self-hosted LLM proxy that exposes one OpenAI-style endpoint (/v1/completions, /v1/chat/completions, /v1/embeddings, /v1/evaluations, media generation and /v1/admin/* k
  name: OctoHub API
  slug: octohub-api
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/muvon-io/rate-limits/muvon-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/muvon-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/muvon-io/plans/muvon-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/muvon-io-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/muvon-io/cli/muvon-io-cli.yml
  title: ''
  type: CLI
  url: cli/muvon-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/muvon-io/changelog/muvon-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/muvon-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/muvon-io/conventions/muvon-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/muvon-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/muvon-io/authentication/muvon-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/muvon-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/muvon-io/lifecycle/muvon-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/muvon-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/muvon-io/errors/muvon-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/muvon-io-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/muvon-io/mcp/muvon-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/muvon-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/muvon-io/hosts/muvon-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/muvon-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/muvon-io/integrations/muvon-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/muvon-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/muvon-io/vendors/muvon-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/muvon-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/muvon-io/packages/muvon-io-packages.yml
  title: ''
  type: SDKs
  url: packages/muvon-io-packages.yml
- group: build
  href: https://artifacts.apis.io/muvon-io/packages/muvon-io-packages.yml
  title: ''
  type: Packages
  url: packages/muvon-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/muvon-io/security/muvon-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/muvon-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://muvon.io/
- group: company
  title: ''
  type: About
  url: https://muvon.io/about
- group: other
  title: ''
  type: Products
  url: https://muvon.io/products
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/Muvon/octocode/tree/master/doc
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/Muvon/octocode/blob/master/doc/GETTING_STARTED.md
- group: commercial
  title: ''
  type: Pricing
  url: https://muvon.io/services
- group: company
  title: ''
  type: Blog
  url: https://muvon.io/blog
- group: company
  title: ''
  type: Blog
  url: https://blog.muvon.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Muvon
- group: operate
  title: ''
  type: Support
  url: https://muvon.io/contact
- group: other
  title: ''
  type: Leadership
  url: https://muvon.io/team
- group: other
  title: ''
  type: Sponsor
  url: https://muvon.io/sponsor
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/pXxmG8rVTT
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/muvonteam
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/muvonteam
- group: company
  title: ''
  type: Bluesky
  url: https://bsky.app/profile/muvonteam.bsky.social
- group: other
  title: ''
  type: Reddit
  url: https://www.reddit.com/r/muvon/
created: '2026-12-25'
description: Muvon (Muvon Un Limited, Hong Kong) is a founder-led, bootstrapped AI development company that builds open source AI tooling and helps engineering teams ship search, agent integrations and AI-assisted workflows. Its open source projects include Octocode, a Rust semantic code search and indexing tool that runs as an MCP server for AI assistants such as Claude Code, Cursor and Codex, along with the Octomind agent runtime, the Octofs filesystem MCP server, the Octobrain memory MCP server and the OctoHub LLM proxy. Muvon also sells consulting, team training, custom MCP server, RAG/search and agent development services.
image: https://muvon.io/og-image.png
layout: provider
mcp_servers:
- description: Octocode is Muvon's open source Rust semantic code search and indexing tool with a built-in MCP server. It runs locally against a project directory, over stdin/stdout by default or over HTTP on an add
  name: Octocode MCP Server
  slug: octocode-mcp-server
modified: '2026-12-25'
name: Muvon
nav: Providers
network: true
overview: 'Muvon is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, MCP, Code Search, and Semantic Search.


  Muvon''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, pricing, engineering blog, and 25 more developer resources.'
plans:
- name: Muvon Plans Pricing
  plan_count: 6
  slug: muvon-io-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 2
  name: Muvon Rate Limits
  slug: muvon-io-rate-limits
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 15.1
      score: 9.3
      weight: 0.15
    base: 28.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.87
  coverage:
    artifact_dirs: 17
    catalog_earned: 52.0
    catalog_earned_first_party: 20.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 58.3
    operational_transparency: 38.1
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
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Muvon Authentication
  slug: muvon-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Muvon Domain Security
  slug: muvon-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: muvon-io
tags:
- Company
- Artificial Intelligence
- MCP
- Code Search
- Semantic Search
- AI Agents
- Open Source
- Developer Tools
website: https://muvon.io/
---
