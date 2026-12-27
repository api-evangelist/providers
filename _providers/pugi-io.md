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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'JSON API for AI agents documented in pugi.io/agents.md and llms.txt. The same tools as the Pugi MCP server (scan_url, scan_repo, make_logo, catalog_search, build_site, publish and more) are called at '
  name: Pugi Agent API
  slug: pugi-agent-api
- description: 'Anvil is Pugi''s AI gateway - one API key, open models routed by benchmark against price, semantic cache, failover routing and Langfuse traces; the docs name https://anvil.pugi.io/v1/models as the API '
  name: Anvil AI Gateway
  slug: anvil-ai-gateway
artifact_total: 12
common:
- group: build
  href: https://artifacts.apis.io/pugi-io/integrations/pugi-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pugi-io-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/pugi-io/rate-limits/pugi-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pugi-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pugi-io/plans/pugi-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pugi-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/pugi-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/pugi-io/cli/pugi-io-cli.yml
  title: ''
  type: CLI
  url: cli/pugi-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/pugi-io/changelog/pugi-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pugi-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/pugi-io/conventions/pugi-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pugi-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/pugi-io/conventions/pugi-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pugi-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pugi-io/authentication/pugi-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pugi-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pugi-io/scopes/pugi-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pugi-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/pugi-io/lifecycle/pugi-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pugi-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pugi-io/errors/pugi-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/pugi-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/pugi-io/conformance/pugi-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pugi-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pugi-io/llms/pugi-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pugi-io-llms.txt
- group: other
  href: https://artifacts.apis.io/pugi-io/a2a/pugi-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/pugi-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/pugi-io/mcp/pugi-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pugi-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pugi-io/well-known/pugi-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pugi-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/pugi-io/hosts/pugi-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pugi-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/pugi-io/vendors/pugi-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pugi-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/pugi-io/packages/pugi-io-packages.yml
  title: ''
  type: SDKs
  url: packages/pugi-io-packages.yml
- group: build
  href: https://artifacts.apis.io/pugi-io/packages/pugi-io-packages.yml
  title: ''
  type: Packages
  url: packages/pugi-io-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.pugi.dev/
- group: auth
  href: https://artifacts.apis.io/pugi-io/security/pugi-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pugi-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pugi.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pugi.dev/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.pugi.dev/install
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.pugi.dev/changelog
- group: company
  title: ''
  type: Blog
  url: https://blog.pugi.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pugi-io
- group: commercial
  title: ''
  type: Pricing
  url: https://pugi.io/pricing
- group: start
  title: ''
  type: Login
  url: https://app.pugi.io/auth/login
- group: operate
  title: ''
  type: Support
  url: https://pugi.io/support
- group: auth
  title: ''
  type: Security
  url: https://pugi.io/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pugi.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pugi.io/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://pugi.io/llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pugi-io
- group: other
  title: ''
  type: X
  url: https://x.com/Pugi_ai
created: '2026-12-25'
description: Pugi (Pugi Inc., pugi.io) is an AI product team that turns a plain-language brief into a live, tested website, app or online store. A project manager agent writes a plan the customer approves, AI specialists build and test it, every build gets a security scan, and the result is published to a pugi.app address or the customer's own domain. Pugi also offers Pugi Code, an AI engineering agent CLI for the terminal (pugi.dev), a remote MCP server for agents, a logo maker and a free website security check.
image: https://pugi.io/og/5/home.png
layout: provider
mcp_servers:
- description: Official remote MCP server "Pugi" documented at https://pugi.io/agents.md and https://pugi.io/llms.txt (Streamable HTTP). Connecting, ping and tools/list need no key; calling a tool needs an agent API
  name: Pugi MCP Server
  slug: pugi-mcp-server
modified: '2026-12-25'
name: Pugi
nav: Providers
network: true
overview: 'Pugi is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, App Builder, and Website Builder.


  Pugi''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, engineering blog, pricing, and 31 more developer resources.'
plans:
- name: Pugi Plans Pricing
  plan_count: 4
  slug: pugi-io-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 6
  name: Pugi Rate Limits
  slug: pugi-io-rate-limits
scopes:
- name: Pugi Scopes
  scope_count: 1
  slug: pugi-io-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 46.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 15.1
      score: 32.2
      weight: 0.15
    base: 43.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.43
  coverage:
    artifact_dirs: 21
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 72.1
    discoverability: 75.0
    operational_transparency: 57.1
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
    score: 32.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Pugi Authentication
  slug: pugi-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Pugi Domain Security
  slug: pugi-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: build-website
  slug: pugi-io-build-website
  url: https://artifacts.apis.io/pugi-io/skills/pugi-io-build-website.md
- name: change-and-publish
  slug: pugi-io-change-and-publish
  url: https://artifacts.apis.io/pugi-io/skills/pugi-io-change-and-publish.md
- name: security-check
  slug: pugi-io-security-check
  url: https://artifacts.apis.io/pugi-io/skills/pugi-io-security-check.md
- name: start-from-template
  slug: pugi-io-start-from-template
  url: https://artifacts.apis.io/pugi-io/skills/pugi-io-start-from-template.md
slug: pugi-io
tags:
- Company
- Artificial Intelligence
- AI Agents
- App Builder
- Website Builder
- No-Code
- MCP
- CLI
- Security Scanning
website: https://pugi.io/
---
