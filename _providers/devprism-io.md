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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
  score: 11.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server that lets coding assistants query an organization''s DORA, SPACE, AI-impact, code-quality and pull-request data through 27 tools (24 read tools and 3 actions) over '
  name: DevPrism MCP Server
  slug: devprism-mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/devprism-io/rate-limits/devprism-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/devprism-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/devprism-io/plans/devprism-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/devprism-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/devprism-io/conventions/devprism-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/devprism-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/devprism-io/authentication/devprism-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/devprism-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/devprism-io/scopes/devprism-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/devprism-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/devprism-io/errors/devprism-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/devprism-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/devprism-io/conformance/devprism-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/devprism-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/devprism-io/llms/devprism-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/devprism-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/devprism-io/mcp/devprism-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/devprism-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/devprism-io/well-known/devprism-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/devprism-io-security.txt
- group: agent
  href: https://artifacts.apis.io/devprism-io/well-known/devprism-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/devprism-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/devprism-io/hosts/devprism-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/devprism-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/devprism-io/integrations/devprism-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/devprism-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/devprism-io/vendors/devprism-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/devprism-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/devprism-io/security/devprism-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/devprism-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/devprism-io/security/devprism-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/devprism-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://devprism.io/
- group: docs
  title: ''
  type: Documentation
  url: https://devprism.io/mcp/
- group: start
  title: ''
  type: Login
  url: https://app.devprism.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://devprism.io/pricing/
- group: company
  title: ''
  type: Blog
  url: https://devprism.io/blog/
- group: company
  title: ''
  type: About
  url: https://devprism.io/about/
- group: operate
  title: ''
  type: Support
  url: https://devprism.io/contact/
- group: auth
  title: ''
  type: Security
  url: https://devprism.io/security/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://devprism.io/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://devprism.io/legal/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DevPrismOrg
- group: company
  title: ''
  type: Twitter
  url: https://x.com/devprism_io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/devprism
created: '2026-12-24'
description: DevPrism (DevPrism SAS, Paris, France) is an agentic engineering intelligence platform that correlates AI coding-assistant adoption with DORA delivery speed, SPACE metrics, code quality and ROI, then lets AI agents act on anomalies through policy-governed, logged pull-request actions. It connects to GitHub, GitLab, Azure DevOps, Bitbucket, Jira, Linear, SonarQube and AI tools such as GitHub Copilot, Cursor and Claude Code, is EU-hosted on Microsoft Azure, and exposes a remote Model Context Protocol server at app.devprism.io/mcp (Enterprise plan, bearer API token).
image: https://devprism.io/og/default.png
layout: provider
mcp_servers:
- description: Remote Model Context Protocol server exposing DevPrism's engineering-intelligence data (DORA, SPACE, AI impact, code quality, pull requests, alerts) to coding assistants. 27 tools (24 read, 3 actions)
  name: DevPrism MCP Server
  slug: devprism-mcp-server
modified: '2026-12-24'
name: DevPrism
nav: Providers
network: true
overview: 'DevPrism is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Engineering Intelligence, Developer Productivity, DORA Metrics, and AI Impact Analytics.


  DevPrism''s developer surface includes authentication, documentation, pricing, engineering blog, support, and 24 more developer resources.'
plans:
- name: DevPrism Plans Pricing
  plan_count: 3
  slug: devprism-io-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 1
  name: DevPrism Rate Limits
  slug: devprism-io-rate-limits
scopes:
- name: DevPrism Scopes
  scope_count: 2
  slug: devprism-io-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 36.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    base: 32.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.86
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 85.0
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
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: DevPrism Authentication
  slug: devprism-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: DevPrism Domain Security
  slug: devprism-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: DevPrism Vulnerability Disclosure
  slug: devprism-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: devprism-io
tags:
- Company
- Engineering Intelligence
- Developer Productivity
- DORA Metrics
- AI Impact Analytics
- MCP
- Software Delivery Analytics
website: https://devprism.io/
---
