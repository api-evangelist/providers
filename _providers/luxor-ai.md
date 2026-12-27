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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
  score: 17.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Connect/gRPC service (package tenki.sandbox.v1) behind Luxor Sandbox, which creates and controls disposable Linux VM sessions, snapshots, volumes and secrets for AI coding agents. The docs name the Go
  name: Luxor Sandbox API
  slug: sandbox-api
- description: 'Remote MCP server (luxor-docs 1.1.0, streamable HTTP at https://luxor.ai/mcp) for searching and retrieving the Luxor Agent Cloud documentation and blog; advertised at https://luxor.ai/.well-known/mcp '
  name: Luxor Agent Cloud Docs MCP Server
  slug: docs-mcp
- description: Public documentation search endpoint documented in llms.txt as GET https://luxor.ai/api/search?query=<terms>, returning a JSON array of matching docs pages and sections.
  name: Luxor Docs Search API
  slug: docs-search-api
artifact_total: 11
common:
- group: operate
  href: https://artifacts.apis.io/luxor-ai/rate-limits/luxor-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/luxor-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/luxor-ai/plans/luxor-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/luxor-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/luxor-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/luxor-ai/cli/luxor-ai-cli.yml
  title: ''
  type: CLI
  url: cli/luxor-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/luxor-ai/changelog/luxor-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/luxor-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/luxor-ai/conventions/luxor-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/luxor-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/luxor-ai/authentication/luxor-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/luxor-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/luxor-ai/lifecycle/luxor-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/luxor-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/luxor-ai/errors/luxor-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/luxor-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/luxor-ai/conformance/luxor-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/luxor-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/luxor-ai/llms/luxor-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/luxor-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/luxor-ai/mcp/luxor-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/luxor-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/luxor-ai/well-known/luxor-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/luxor-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/luxor-ai/well-known/luxor-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/luxor-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/luxor-ai/hosts/luxor-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/luxor-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/luxor-ai/integrations/luxor-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/luxor-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/luxor-ai/vendors/luxor-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/luxor-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/luxor-ai/packages/luxor-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/luxor-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/luxor-ai/packages/luxor-ai-packages.yml
  title: ''
  type: Packages
  url: packages/luxor-ai-packages.yml
- group: start
  title: ''
  type: Sandbox
  url: https://luxor.ai/products/sandbox
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.luxor.ai`
- group: auth
  href: https://artifacts.apis.io/luxor-ai/security/luxor-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/luxor-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/luxor-ai/security/luxor-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/luxor-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://luxor.ai/
- group: company
  title: ''
  type: About
  url: https://luxor.ai/company/about
- group: docs
  title: ''
  type: Documentation
  url: https://luxor.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://luxor.ai/docs/sandbox/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://luxor.ai/docs/changelog
- group: company
  title: ''
  type: Blog
  url: https://luxor.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://luxor.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.luxor.ai/auth/registration
- group: start
  title: ''
  type: Login
  url: https://app.luxor.ai/auth/login
- group: operate
  title: ''
  type: StatusPage
  url: https://uptime.luxor.ai/
- group: auth
  title: ''
  type: Security
  url: https://luxor.ai/company/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://luxor.ai/docs/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://luxor.ai/docs/privacy-policy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://luxor.ai/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LuxorLabs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/luxor-cloud
- group: other
  title: ''
  type: X
  url: https://x.com/luxorcloud
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@LuxorCloud
created: '2026-12-24'
description: Luxor Agent Cloud (luxor.ai, formerly Tenki Cloud) is a Seattle-based cloud infrastructure platform for software teams and AI coding agents, part of Luxor Technology. It offers Sandbox, disposable full Linux VMs for coding agents and untrusted code driven by a CLI and SDK; managed Linux and macOS GitHub Actions runners; Luxor CI for workflows with commit checks; and an AI Code Reviewer for pull requests. It also publishes a documentation MCP server (luxor-docs) for searching and retrieving its docs, listed in the MCP registry as Luxor Sandbox MCP.
image: https://bcdn.luxor.ai/_next/static/media/home.2_tct1ag0njy2.png
layout: provider
mcp_servers:
- description: Search and retrieve the Luxor Agent Cloud documentation and blog over the Model Context Protocol.
  name: Luxor Agent Cloud MCP Server
  slug: luxor-docs
modified: '2026-12-24'
name: Luxor Agent Cloud
nav: Providers
network: true
overview: 'Luxor Agent Cloud is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Sandbox, Cloud Infrastructure, and CI/CD.


  Luxor Agent Cloud''s developer surface includes CLI, changelog, authentication, sandbox, documentation, getting-started guide, engineering blog, and 34 more developer resources.'
plans:
- name: Luxor Agent Cloud Plans Pricing
  plan_count: 3
  slug: luxor-ai-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 3
  name: Luxor Agent Cloud Rate Limits
  slug: luxor-ai-rate-limits
score:
  band: developing
  composite: 50.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 47.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.06
  coverage:
    artifact_dirs: 20
    catalog_earned: 64.0
    catalog_earned_first_party: 24.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 74.4
    discoverability: 90.0
    operational_transparency: 71.4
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
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Luxor Agent Cloud Authentication
  slug: luxor-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Luxor Agent Cloud Domain Security
  slug: luxor-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Luxor Agent Cloud Vulnerability Disclosure
  slug: luxor-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: luxor-agent-cloud-docs
  slug: luxor-ai-luxor-agent-cloud-docs
  url: https://artifacts.apis.io/luxor-ai/skills/luxor-ai-luxor-agent-cloud-docs.md
- name: luxor-agent-cloud-onboarding
  slug: luxor-ai-luxor-agent-cloud-onboarding
  url: https://artifacts.apis.io/luxor-ai/skills/luxor-ai-luxor-agent-cloud-onboarding.md
slug: luxor-ai
tags:
- Company
- AI Agents
- Sandbox
- Cloud Infrastructure
- CI/CD
- GitHub Actions
- Code Review
- Developer Tools
- MCP
website: https://luxor.ai/
---
