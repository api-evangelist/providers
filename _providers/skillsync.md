---
access_model:
  confidence: low
  label: Self-serve signup
  onboarding: self-serve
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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://skillsync.com/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/skillsync/security/skillsync-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skillsync-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skillsync.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://skillsync.com/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://skillsync.com/docs/quickstart
- group: start
  title: ''
  type: GettingStarted
  url: https://skillsync.com/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://skillsync.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/skillsynchq
- group: start
  title: ''
  type: Login
  url: https://skillsync.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skillsync.com/privacy
- group: agent
  href: https://artifacts.apis.io/skillsync/mcp/skillsync-mcp.yml
  title: Skillsync MCP server
  type: MCPServer
  url: mcp/skillsync-mcp.yml
- group: build
  href: https://artifacts.apis.io/skillsync/cli/skillsync-cli.yml
  title: skl CLI
  type: CLI
  url: cli/skillsync-cli.yml
- group: build
  href: https://artifacts.apis.io/skillsync/packages/skillsync-packages.yml
  title: skl CLI binary
  type: Packages
  url: packages/skillsync-packages.yml
- group: auth
  href: https://artifacts.apis.io/skillsync/authentication/skillsync-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skillsync-authentication.yml
- group: operate
  href: https://artifacts.apis.io/skillsync/changelog/skillsync-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/skillsync-changelog.yml
- group: agent
  href: https://artifacts.apis.io/skillsync/llms/skillsync-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skillsync-llms.txt
- group: design
  href: https://artifacts.apis.io/skillsync/conformance/skillsync-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skillsync-conformance.yml
- group: other
  href: https://artifacts.apis.io/skillsync/privacy/skillsync-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/skillsync-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/skillsynchq/txcript
created: '2026-07-17'
description: Skillsync gives AI coding sessions a permanent home — "GitHub for your agent sessions." Developers install the `skl` CLI, sign in once through the browser, and publish a coding session; they can then revisit past work, share the full context behind a change, and turn workflows that worked into reusable skills. The CLI discovers sessions from Claude Code (full support), Codex and OpenCode (beta), and also pi, Campfire, Cursor, Grok, Amp, and Antigravity, and ships a Model Context Protocol server (`skl mcp`) that gives an assistant a long memory over past and published sessions. Skillsync is a Y Combinator (W2026) company; it exposes no public REST API — the CLI and its bundled MCP server are the integration surface.
image: https://skillsync.com/opengraph-image.png
layout: provider
mcp_servers:
- description: 'Skillsync ships an official Model Context Protocol server as a subcommand of its CLI binary: `skl mcp`, running over stdio (no hosted URL, no port). Connect it to Claude Code, Claude Desktop, or Curso'
  name: Skillsync MCP server
  slug: skl
modified: '2026-10-06'
name: Skillsync
nav: Providers
network: true
overview: 'Skillsync is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Tools, Artificial Intelligence, Agents, and Coding Assistants.


  Skillsync''s developer surface includes documentation, getting-started guide, engineering blog, CLI, authentication, changelog, and 13 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.14
      facet: regulatory
      mean: 15.1
      score: 16.0
      weight: 0.15
    base: 25.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.29
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 59.8
    discoverability: 55.0
    operational_transparency: 19.0
  previous_composite: 25.3
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/skillsync/skillsync-2026-09-02T155724.png
security:
- kind: authentication
  name: Skillsync Authentication
  slug: skillsync-authentication
  summary_line: oauth2-browser · 1 scheme
- kind: domain-security
  name: Skillsync Domain Security
  slug: skillsync-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: skillsync
tags:
- Company
- Developer Tools
- Artificial Intelligence
- Agents
- Coding Assistants
- MCP
- CLI
- Knowledge Management
- Y Combinator
website: https://skillsync.com
---
