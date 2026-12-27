---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
  score: 9.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Local MCP server built into the Alrighty mail app. Assistants such as Claude, ChatGPT, Codex, Cursor or VS Code Copilot run `alrighty mcp` (installed at ~/.alrighty/bin/alrighty) to list accounts, lis
  name: Alrighty MCP Server
  slug: alrighty-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/alrighty/plans/alrighty-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alrighty-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/alrighty/cli/alrighty-cli.yml
  title: ''
  type: CLI
  url: cli/alrighty-cli.yml
- group: design
  href: https://artifacts.apis.io/alrighty/conventions/alrighty-conventions.yml
  title: ''
  type: Conventions
  url: conventions/alrighty-conventions.yml
- group: auth
  href: https://artifacts.apis.io/alrighty/authentication/alrighty-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alrighty-authentication.yml
- group: agent
  href: https://artifacts.apis.io/alrighty/llms/alrighty-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alrighty-llms.txt
- group: agent
  href: https://artifacts.apis.io/alrighty/mcp/alrighty-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/alrighty-mcp.yml
- group: other
  href: https://artifacts.apis.io/alrighty/hosts/alrighty-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alrighty-hosts.yml
- group: build
  href: https://artifacts.apis.io/alrighty/integrations/alrighty-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/alrighty-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/alrighty/vendors/alrighty-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alrighty-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://alrighty.me
- group: docs
  title: ''
  type: Documentation
  url: https://alrighty.me/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://alrighty.me/docs/get-started
- group: operate
  title: ''
  type: Support
  url: https://alrighty.me/docs/faq
- group: company
  title: ''
  type: Blog
  url: https://alrighty.me/blog
- group: other
  title: ''
  type: RSSFeed
  url: https://alrighty.me/feed.xml
- group: commercial
  title: ''
  type: Pricing
  url: https://alrighty.me/pricing
- group: start
  title: ''
  type: SignUp
  url: https://alrighty.me/desktop/sign-up
- group: other
  title: ''
  type: Download
  url: https://alrighty.me/download
- group: company
  title: ''
  type: About
  url: https://alrighty.me/about
- group: auth
  title: ''
  type: Security
  url: https://alrighty.me/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alrighty.me/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alrighty.me/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/alrighty-me
- group: other
  title: ''
  type: X
  url: https://x.com/alrighty_me
- group: auth
  href: https://artifacts.apis.io/alrighty/security/alrighty-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/alrighty-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/alrighty/security/alrighty-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alrighty-domain-security.yml
created: '2026-12-09'
description: Alrighty is a desktop and iPhone mail app (Mac, Windows, Linux and iPhone) that clears out newsletters, cold email and scams, searches across connected Gmail, Outlook and iCloud accounts in a unified inbox, and lets AI assistants such as Claude, ChatGPT, Codex or Cursor list, search and read mail through an MCP server that runs locally on the user's computer. Alrighty is offered by Invezo Finance, Inc. and is backed by Y Combinator.
image: https://alrighty.me/opengraph-image?b6540ed54a0fbefc
layout: provider
mcp_servers:
- description: Local MCP server built into the Alrighty mail app (Mac, Windows, Linux). Assistants such as Claude, ChatGPT, Codex, Cursor, VS Code Copilot, OpenCode or Antigravity launch the `alrighty mcp` command i
  name: Alrighty MCP Server
  slug: alrighty-mcp-server
modified: '2026-12-09'
name: Alrighty
nav: Providers
network: true
overview: 'Alrighty is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email, Email Client, Productivity, and Artificial Intelligence.


  Alrighty''s developer surface includes CLI, authentication, documentation, getting-started guide, support, engineering blog, pricing, and 19 more developer resources.'
plans:
- name: Alrighty Plans Pricing
  plan_count: 3
  slug: alrighty-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Alrighty Rate Limits
  slug: alrighty-rate-limits
score:
  band: thin
  composite: 31.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    base: 29.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.35
  coverage:
    artifact_dirs: 14
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 63.3
    operational_transparency: 9.5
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
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Alrighty Authentication
  slug: alrighty-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Alrighty Domain Security
  slug: alrighty-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Alrighty Vulnerability Disclosure
  slug: alrighty-vulnerability-disclosure
  summary_line: no policy recorded
slug: alrighty
tags:
- Company
- Email
- Email Client
- Productivity
- Artificial Intelligence
- MCP
- Y Combinator
website: https://alrighty.me
---
