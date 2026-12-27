---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: signal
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
    protected_resource_metadata: documented
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Catalog, dataset, health, discovery, and MCP endpoints for aicoolies.com. Public reads require no credential; MCP community writes accept a scoped GitHub-bound personal access token.
  name: aicoolies Public API
  slug: aicoolies-public-api
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/aicoolies-com/rate-limits/aicoolies-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aicoolies-com-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/aicoolies-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/aicoolies-com/cli/aicoolies-com-cli.yml
  title: ''
  type: CLI
  url: cli/aicoolies-com-cli.yml
- group: design
  href: https://artifacts.apis.io/aicoolies-com/conventions/aicoolies-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aicoolies-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/aicoolies-com/security/aicoolies-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/aicoolies-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aicoolies-com/authentication/aicoolies-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aicoolies-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aicoolies-com/scopes/aicoolies-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aicoolies-com-scopes.yml
- group: operate
  href: https://artifacts.apis.io/aicoolies-com/lifecycle/aicoolies-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/aicoolies-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aicoolies-com/lifecycle/aicoolies-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aicoolies-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aicoolies-com/conformance/aicoolies-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aicoolies-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aicoolies-com/llms/aicoolies-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aicoolies-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/aicoolies-com/mcp/aicoolies-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aicoolies-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/aicoolies-com/well-known/aicoolies-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aicoolies-com-security.txt
- group: agent
  href: https://artifacts.apis.io/aicoolies-com/well-known/aicoolies-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aicoolies-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/aicoolies-com/hosts/aicoolies-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aicoolies-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/aicoolies-com/packages/aicoolies-com-packages.yml
  title: ''
  type: SDKs
  url: packages/aicoolies-com-packages.yml
- group: build
  href: https://artifacts.apis.io/aicoolies-com/packages/aicoolies-com-packages.yml
  title: ''
  type: Packages
  url: packages/aicoolies-com-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aicoolies.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://aicoolies.com/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aicoolies.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://aicoolies.com/tools/redoc
- group: auth
  href: https://artifacts.apis.io/aicoolies-com/security/aicoolies-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aicoolies-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aicoolies-com/security/aicoolies-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aicoolies-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aicoolies.com
- group: other
  href: https://artifacts.apis.io/aicoolies-com/privacy/aicoolies-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aicoolies-com-privacy-policy.yml
created: '2026-10-28'
description: aicoolies is an open directory of AI developer tools that aggregates reviews, pricing information, side‑by‑side comparisons, and recommendations to help developers discover, evaluate, and choose the best AI‑powered solutions for their projects. The platform curates tool listings, provides detailed insights, and aims to simplify the decision‑making process for engineers, product teams, and technology enthusiasts.
image: https://aicoolies.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at aicoolies.com.
  name: aicoolies MCP Server
  slug: aicoolies-com-mcp-yml
modified: '2026-10-28'
name: aicoolies
nav: Providers
network: true
overview: 'aicoolies is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Developer Tools, Directory, and Reviews.


  aicoolies'' developer surface includes CLI, authentication, pricing, API reference, and 21 more developer resources.'
random_paper: 36
rate_limits:
- limit_count: 1
  name: aicoolies Rate Limits
  slug: aicoolies-com-rate-limits
scopes:
- name: aicoolies Scopes
  scope_count: 7
  slug: aicoolies-com-scopes
  summary_line: 7 scopes
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 15.1
      score: 31.9
      weight: 0.15
    base: 26.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.87
  coverage:
    artifact_dirs: 21
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 42.3
    discoverability: 85.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.9
  provenance:
    conformance: first-party
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aicoolies-com/aicoolies-com-2026-11-03T120446.png
security:
- kind: authentication
  name: aicoolies Authentication
  slug: aicoolies-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: aicoolies Domain Security
  slug: aicoolies-com-domain-security
  summary_line: no transport/DNS hardening detected
- kind: vulnerability-disclosure
  name: aicoolies Vulnerability Disclosure
  slug: aicoolies-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: aicoolies-com
tags:
- Company
- Artificial Intelligence
- Developer Tools
- Directory
- Reviews
- Comparisons
website: https://aicoolies.com
---
