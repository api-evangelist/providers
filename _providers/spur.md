---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    auth_clarity: bearer
    cli: full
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
    mcp_server: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote Streamable HTTP Model Context Protocol server that gives AI assistants (Codex, Cursor, Claude, VS Code, ChatGPT, Gemini CLI, Windsurf, Zed) access to Spur to discover and run tests and test pla
  name: Spur MCP Server
  slug: spur-mcp-server
- description: HTTP endpoint that CI pipelines call (POST https://app.spurtest.com/api/webhook/github with spur-github-key, sha and repo headers and optional override_urls body) to trigger a repository's enabled Spu
  name: Spur CI Trigger (GitHub Webhook)
  slug: spur-ci-trigger-github-webhook
artifact_total: 8
common:
- group: build
  href: https://artifacts.apis.io/spur/cli/spur-cli.yml
  title: ''
  type: CLI
  url: cli/spur-cli.yml
- group: operate
  href: https://artifacts.apis.io/spur/changelog/spur-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/spur-changelog.yml
- group: design
  href: https://artifacts.apis.io/spur/conventions/spur-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spur-conventions.yml
- group: auth
  href: https://artifacts.apis.io/spur/authentication/spur-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spur-authentication.yml
- group: design
  href: https://artifacts.apis.io/spur/lifecycle/spur-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/spur-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/spur/conformance/spur-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spur-conformance.yml
- group: agent
  href: https://artifacts.apis.io/spur/llms/spur-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spur-llms.txt
- group: other
  href: https://artifacts.apis.io/spur/a2a/spur-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/spur-a2a.yml
- group: agent
  href: https://artifacts.apis.io/spur/well-known/spur-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spur-well-known.yml
- group: other
  href: https://artifacts.apis.io/spur/hosts/spur-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/spur-hosts.yml
- group: build
  href: https://artifacts.apis.io/spur/integrations/spur-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/spur-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/spur/vendors/spur-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/spur-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.spurtest.com/bug-book-collection/pricing-discrepancy
- group: auth
  href: https://artifacts.apis.io/spur/security/spur-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spur-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.spurtest.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.spurtest.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.spurtest.com/getting-started/introduction
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.spurtest.com/changelog
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.spurtest.com/llms.txt
- group: operate
  title: ''
  type: Support
  url: https://docs.spurtest.com/additional-resources/contact-us.md
- group: operate
  title: ''
  type: StatusPage
  url: https://status.spurtest.com/
- group: company
  title: ''
  type: Blog
  url: https://www.spurtest.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spurtest
- group: start
  title: ''
  type: Login
  url: https://app.spurtest.com/signin
- group: start
  title: ''
  type: SignUp
  url: https://www.spurtest.com/book-a-demo
- group: auth
  title: ''
  type: TrustCenter
  url: https://app.vanta.com/tryspur.dev/trust/6bd89ygtkuvxrvbm0v6huw
- group: agent
  title: ''
  type: MCPServer
  url: https://www.spurtest.com/spur-mcp
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spurtest.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spurtest.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spur-test/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/spurtest
created: '2026-12-23'
description: Spur (spurtest.com) is a Y Combinator-backed agentic QA platform that uses AI agents to test e-commerce and web applications end-to-end, catching bugs before customers do. Teams author tests in natural language, run them across browsers and mobile, plug them into CI/CD such as GitHub Actions, and inspect results through the Spur web app and a Spur MCP server for AI coding assistants.
image: https://cdn.sanity.io/images/sbqesylk/production/64608a59f10430f07e0d288b05df24b648bf5c37-1200x630.webp
layout: provider
mcp_servers:
- description: ''
  name: Spur MCP Server
  slug: spur-mcp
- description: Spur's official remote MCP server (Streamable HTTP) giving AI assistants access to Spur to discover, author and run tests and test plans, analyze runs, triage failures and read accessibility findings.
  name: Spur MCP Server
  slug: spur-mcp-server
modified: '2026-12-23'
name: Spur
nav: Providers
network: true
overview: 'Spur is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, QA Testing, Test Automation, AI Agents, and E-Commerce.


  Spur''s developer surface includes CLI, changelog, authentication, pricing, documentation, getting-started guide, support, and 24 more developer resources.'
plans:
- name: Spur Plans Pricing
  plan_count: 0
  slug: spur-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Spur Rate Limits
  slug: spur-rate-limits
score:
  band: thin
  composite: 33.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    base: 32.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.87
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 75.0
    operational_transparency: 33.3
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
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Spur Authentication
  slug: spur-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Spur Domain Security
  slug: spur-domain-security
  summary_line: TLSv1.3 · HSTS
slug: spur
tags:
- Company
- QA Testing
- Test Automation
- AI Agents
- E-Commerce
- MCP
- Developer Tools
website: https://www.spurtest.com/
---
