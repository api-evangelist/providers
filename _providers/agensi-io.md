---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    auth_clarity: served
    cli: na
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
  score: 27.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Agensi runs one remote MCP server over Streamable HTTP that lets AI agents search, load and buy SKILL.md skills, manage creator listings, check credits and run paid Agensi tools. Sign-in is OAuth 2.1 '
  name: Agensi MCP Server
  slug: agensi-mcp-server
artifact_total: 10
common:
- group: operate
  href: https://artifacts.apis.io/agensi-io/rate-limits/agensi-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agensi-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agensi-io/plans/agensi-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agensi-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agensi-io/conventions/agensi-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agensi-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/agensi-io/authentication/agensi-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agensi-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/agensi-io/scopes/agensi-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/agensi-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/agensi-io/lifecycle/agensi-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/agensi-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/agensi-io/lifecycle/agensi-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agensi-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/agensi-io/errors/agensi-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/agensi-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/agensi-io/conformance/agensi-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agensi-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agensi-io/llms/agensi-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agensi-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/agensi-io/mcp/agensi-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agensi-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/agensi-io/well-known/agensi-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agensi-io-security.txt
- group: agent
  href: https://artifacts.apis.io/agensi-io/well-known/agensi-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agensi-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/agensi-io/hosts/agensi-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/agensi-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/agensi-io/integrations/agensi-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/agensi-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/agensi-io/vendors/agensi-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/agensi-io-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.agensi.io/docs/pricing-your-skill
- group: company
  title: ''
  type: Website
  url: https://www.agensi.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.agensi.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.agensi.io/learn/getting-started
- group: operate
  title: ''
  type: Support
  url: https://www.agensi.io/contact
- group: auth
  title: ''
  type: Security
  url: https://www.agensi.io/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.agensi.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.agensi.io/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/agensi-io
- group: other
  title: ''
  type: X
  url: https://x.com/agensi_io
- group: auth
  href: https://artifacts.apis.io/agensi-io/security/agensi-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agensi-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/agensi-io/security/agensi-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agensi-io-domain-security.yml
created: '2026-12-21'
description: Agensi (Agensi B.V., based in Amsterdam, Netherlands, founded in 2026) runs a marketplace for AI agent skills, which its About page calls the app store for AI agents. Creators publish and sell skills in the open SKILL.md format, and buyers install them in agents such as Claude, Cursor, Codex, Gemini CLI, GitHub Copilot and Windsurf. Agents connect to Agensi through an MCP server and can also call paid tools for images, video, voice, music and data, funded by a prepaid credit balance.
examples:
- key_count: 3
  name: Agensi Mcp Initialize
  slug: agensi-io-mcp-initialize
- key_count: 3
  name: Agensi Mcp Tools List
  slug: agensi-io-mcp-tools-list
image: https://www.agensi.io/agensi-logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.agensi.io requiring OAuth; 33 tools listed.
  name: Agensi MCP Server
  slug: agensi
modified: '2026-12-21'
name: Agensi
nav: Providers
network: true
overview: 'Agensi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Agent Skills, Marketplace, and MCP.


  Agensi''s developer surface includes authentication, pricing, documentation, getting-started guide, support, and 23 more developer resources.'
plans:
- name: Agensi Plans Pricing
  plan_count: 3
  slug: agensi-io-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 4
  name: Agensi Rate Limits
  slug: agensi-io-rate-limits
scopes:
- name: Agensi Scopes
  scope_count: 2
  slug: agensi-io-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 38.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    base: 34.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.99
  coverage:
    artifact_dirs: 18
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 85.0
    operational_transparency: 45.2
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
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Agensi Authentication
  slug: agensi-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Agensi Domain Security
  slug: agensi-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Agensi Vulnerability Disclosure
  slug: agensi-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: agensi-io
tags:
- Company
- AI Agents
- Agent Skills
- Marketplace
- MCP
- Developer Tools
website: https://www.agensi.io/
---
