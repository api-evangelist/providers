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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.1
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Remote MCP server (streamable HTTP) that lets Claude, Claude Code, ChatGPT or any MCP client work in a Kendor organization - list screens, candidates and attempts, read candidates' files, terminal log
  name: Kendor MCP Server
  slug: kendor-mcp-server
- description: 'Public, no-sign-in MCP server that exposes the Kendor documentation to AI assistants through two tools, search_docs and read_doc (registered in the MCP Registry as io.kendor/docs, server name ''Kendor '
  name: Kendor Docs MCP Server
  slug: kendor-docs-mcp-server
- description: Kendor API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: Kendor API
  slug: kendor-io-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/kendor-io/plans/kendor-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kendor-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kendor-io/rules/kendor-io-rules.yml
  title: ''
  type: Spectral
  url: rules/kendor-io-rules.yml
- group: design
  href: https://artifacts.apis.io/kendor-io/vocabulary/kendor-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kendor-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kendor-io/conventions/kendor-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kendor-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://kendor.io/security
- group: auth
  href: https://artifacts.apis.io/kendor-io/authentication/kendor-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kendor-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kendor-io/scopes/kendor-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/kendor-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/kendor-io/lifecycle/kendor-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kendor-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kendor-io/conformance/kendor-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kendor-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kendor-io/llms/kendor-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kendor-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/kendor-io/mcp/kendor-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kendor-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/kendor-io/well-known/kendor-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kendor-io-security.txt
- group: agent
  href: https://artifacts.apis.io/kendor-io/well-known/kendor-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kendor-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/kendor-io/hosts/kendor-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kendor-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/kendor-io/integrations/kendor-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/kendor-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/kendor-io/vendors/kendor-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/kendor-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://kendor.io/
- group: docs
  title: ''
  type: Documentation
  url: https://kendor.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://kendor.io/docs/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://kendor.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://kendor.io/signup
- group: start
  title: ''
  type: Login
  url: https://kendor.io/login
- group: company
  title: ''
  type: Blog
  url: https://kendor.io/blog
- group: operate
  title: ''
  type: Roadmap
  url: https://kendor.io/roadmap
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kendor.io/
- group: operate
  title: ''
  type: Support
  url: https://kendor.io/contact
- group: auth
  title: ''
  type: Security
  url: https://kendor.io/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kendor.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kendor.io/privacy
- group: company
  title: ''
  type: About
  url: https://kendor.io/about
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kendor
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/kendor_io
- group: auth
  href: https://artifacts.apis.io/kendor-io/security/kendor-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kendor-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kendor-io/security/kendor-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kendor-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kendor-io/security/kendor-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kendor-io-domain-security.yml
created: '2026-12-24'
description: Kendor is a coding interview platform where candidates work in a real VS Code development environment in the browser, built from the hiring team's own Git repository, and - when the team allows it - use AI agents such as Claude Code, Codex, GitHub Copilot and Cursor in the sandbox terminal. Reviewers see the agent transcript, terminal and code. It covers take-home screens, live coding interviews, scheduling, candidate screening, hackathons and a jobs board, integrates with Ashby, Greenhouse and Lever, stores data in the EU, and exposes an MCP server at mcp.kendor.io (the 'Kendor Docs' server listed in the MCP registry serves its documentation).
image: https://kendor.io/og-default.png?v=2
layout: provider
mcp_servers:
- description: Kendor runs two official remote MCP servers (streamable HTTP). https://mcp.kendor.io/mcp is the account server (OAuth sign-in to a Kendor organization) whose 31 tools are taken from the provider's doc
  name: Kendor MCP Servers
  slug: kendor-mcp-servers
modified: '2026-12-24'
name: Kendor
nav: Providers
network: true
overview: 'Kendor is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technical Hiring, Coding Interviews, Developer Assessment, and AI Agents.


  The Kendor catalog on APIs.io includes 1 Spectral governance ruleset.


  Kendor''s developer surface includes authentication, documentation, getting-started guide, pricing, signup flow, engineering blog, support, and 28 more developer resources.'
plans:
- name: Kendor Plans Pricing
  plan_count: 4
  slug: kendor-io-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Kendor Rate Limits
  slug: kendor-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Kendor API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: kendor-io-rules
scopes:
- name: Kendor Scopes
  scope_count: 2
  slug: kendor-io-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 46.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.78
      facet: regulatory
      mean: 15.1
      score: 47.0
      weight: 0.15
    base: 41.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.42
  coverage:
    artifact_dirs: 19
    catalog_earned: 52.8
    catalog_earned_first_party: 12.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 10.7
    developer_ergonomics: 39.5
    discoverability: 81.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Kendor Authentication
  slug: kendor-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Kendor Domain Security
  slug: kendor-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kendor Vulnerability Disclosure
  slug: kendor-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Kendor Trust Center
  slug: kendor-io-trust-center
  summary_line: GDPR
slug: kendor-io
tags:
- Company
- Technical Hiring
- Coding Interviews
- Developer Assessment
- AI Agents
- Recruiting
- MCP
- Developer Environments
website: https://kendor.io/
---
