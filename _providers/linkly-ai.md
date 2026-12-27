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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The MCP (Model Context Protocol) service built into the Linkly AI Desktop app that lets AI assistants search and read your local documents. The docs list nine tools (search, grep, outline, read, list_
  name: Linkly AI MCP Server
  slug: linkly-ai-mcp-server
- description: The remote MCP server for Linkly Pages, which publishes a file (HTML, PDF, Markdown, images, video, audio) as a web page with its own link. AI apps that support MCP connect to https://mcp.pages.linkly
  name: Linkly Pages MCP Server
  slug: linkly-pages-mcp-server
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/linkly-ai/rate-limits/linkly-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/linkly-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/linkly-ai/plans/linkly-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/linkly-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/linkly-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/linkly-ai/cli/linkly-ai-cli.yml
  title: ''
  type: CLI
  url: cli/linkly-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/linkly-ai/changelog/linkly-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/linkly-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/linkly-ai/conventions/linkly-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/linkly-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/linkly-ai/authentication/linkly-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/linkly-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/linkly-ai/lifecycle/linkly-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/linkly-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/linkly-ai/errors/linkly-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/linkly-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/linkly-ai/conformance/linkly-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/linkly-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/linkly-ai/llms/linkly-pages-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linkly-pages-llms.txt
- group: agent
  href: https://artifacts.apis.io/linkly-ai/llms/linkly-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linkly-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/linkly-ai/mcp/linkly-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/linkly-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/linkly-ai/well-known/linkly-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/linkly-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/linkly-ai/hosts/linkly-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/linkly-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/linkly-ai/integrations/linkly-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/linkly-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/linkly-ai/vendors/linkly-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/linkly-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/linkly-ai/packages/linkly-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/linkly-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/linkly-ai/packages/linkly-ai-packages.yml
  title: ''
  type: Packages
  url: packages/linkly-ai-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://linkly.ai/dashboard/security
- group: company
  title: ''
  type: Website
  url: https://linkly.ai/
- group: auth
  href: https://artifacts.apis.io/linkly-ai/security/linkly-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linkly-ai-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://linkly.ai/docs/en/
- group: start
  title: ''
  type: GettingStarted
  url: https://linkly.ai/docs/en/quickstart
- group: company
  title: ''
  type: Blog
  url: https://linkly.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://linkly.ai/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LinklyAI
- group: commercial
  title: ''
  type: Pricing
  url: https://linkly.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://linkly.ai/support
- group: start
  title: ''
  type: SignUp
  url: https://linkly.ai/signup
- group: start
  title: ''
  type: Login
  url: https://linkly.ai/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://linkly.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://linkly.ai/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://linkly.ai/docs/llms.txt
- group: company
  title: ''
  type: Twitter
  url: https://x.com/linkly_ai
created: '2026-12-24'
description: 'Linkly AI (Linkly AI LLC, Delaware, United States) makes a local document search engine built for AI agents: a desktop app that indexes and full-text searches the files on your computer (PDF, DOCX, HTML, Markdown, EPUB, images via OCR and more) and exposes them to AI tools through a local MCP server, a CLI, agent skills and a browser extension, with optional remote access over OAuth for online assistants such as ChatGPT and Claude.ai, plus Linkly Pages for sharing files as links an AI can read.'
image: https://linkly.ai/og-image.webp
layout: provider
mcp_servers:
- description: 'MCP server built into the Linkly AI Desktop app. It lets AI assistants search and read the user''s locally indexed documents. There are three ways to reach it, as documented: local HTTP (http://127.0.0'
  name: Linkly AI MCP Server
  slug: linkly-ai-mcp-server
modified: '2026-12-24'
name: Linkly AI
nav: Providers
network: true
overview: 'Linkly AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Search, Document Search, and MCP.


  Linkly AI''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, engineering blog, pricing, and 28 more developer resources.'
plans:
- name: Linkly AI Plans Pricing
  plan_count: 3
  slug: linkly-ai-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 2
  name: Linkly AI Rate Limits
  slug: linkly-ai-rate-limits
score:
  band: developing
  composite: 40.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    base: 38.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.18
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 75.0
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
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Linkly AI Authentication
  slug: linkly-ai-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Linkly AI Domain Security
  slug: linkly-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: linkly-ai
  slug: linkly-ai-linkly-ai
  url: https://artifacts.apis.io/linkly-ai/skills/linkly-ai-linkly-ai.md
- name: linkly-pages
  slug: linkly-ai-linkly-pages
  url: https://artifacts.apis.io/linkly-ai/skills/linkly-ai-linkly-pages.md
slug: linkly-ai
tags:
- Company
- Artificial Intelligence
- Search
- Document Search
- MCP
- AI Agents
- Knowledge Base
- CLI
website: https://linkly.ai/
---
