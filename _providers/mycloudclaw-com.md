---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
    agent_card: flavored
    agent_skills: false
    agentic_access: derived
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
    mcp_registry_listing: listed
    mcp_server: templated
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
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CloudClaw Agentic Access
  operation_count: 2
  slug: mycloudclaw-com-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: Accepted public discovery surface for CloudClaw managed AI agent hosting.
  name: CloudClaw Public API
  slug: cloudclaw-public-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/mycloudclaw-com/agentic-access/mycloudclaw-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mycloudclaw-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/mycloudclaw-com/rules/mycloudclaw-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mycloudclaw-com-rules.yml
- group: auth
  title: ''
  type: Security
  url: https://mycloudclaw.com/legal
- group: auth
  href: https://artifacts.apis.io/mycloudclaw-com/authentication/mycloudclaw-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mycloudclaw-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/mycloudclaw-com/conformance/mycloudclaw-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mycloudclaw-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mycloudclaw-com/llms/mycloudclaw-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mycloudclaw-com-llms.txt
- group: other
  href: https://artifacts.apis.io/mycloudclaw-com/a2a/mycloudclaw-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/mycloudclaw-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/mycloudclaw-com/mcp/mycloudclaw-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mycloudclaw-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/mycloudclaw-com/well-known/mycloudclaw-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mycloudclaw-com-security.txt
- group: agent
  href: https://artifacts.apis.io/mycloudclaw-com/well-known/mycloudclaw-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mycloudclaw-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mycloudclaw-com/hosts/mycloudclaw-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mycloudclaw-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mycloudclaw-com/vendors/mycloudclaw-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mycloudclaw-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mycloudclaw.com/quickstart
- group: auth
  href: https://artifacts.apis.io/mycloudclaw-com/security/mycloudclaw-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mycloudclaw-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mycloudclaw-com/security/mycloudclaw-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mycloudclaw-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mycloudclaw.com/
- group: docs
  title: ''
  type: Documentation
  url: https://mycloudclaw.com/docs/mcp
- group: company
  title: ''
  type: Blog
  url: https://mycloudclaw.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://mycloudclaw.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://mycloudclaw.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mycloudclaw.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mycloudclaw.com/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://mycloudclaw.com/openapi.json
  - status: 401
    url: https://mycloudclaw.com/mcp
  - status: 200
    url: https://mycloudclaw.com/
  reason: partner-login
  state: gated
created: '2026-11-18'
description: CloudClaw provides a managed AI agent hosting platform that enables developers to run tenant‑scoped AI agents with built‑in MCP access, billing controls, and a secure dashboard. The service offers multiple plans, detailed documentation, and support for integrating AI agents into production workloads.
layout: provider
mcp_servers:
- description: Remote MCP server at mycloudclaw.com requiring OAuth.
  name: CloudClaw MCP Server
  slug: mycloudclaw-com-mcp-yml
modified: '2026-11-18'
name: CloudClaw
nav: Providers
network: true
overview: 'CloudClaw is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Hosting, Platform, and Agents.


  The CloudClaw catalog on APIs.io includes 1 Spectral governance ruleset.


  CloudClaw''s developer surface includes authentication, getting-started guide, documentation, engineering blog, pricing, support, and 16 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: CloudClaw API Rules
  rule_count: 15
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 1
  slug: mycloudclaw-com-rules
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 21.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.27
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 65.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.3
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CloudClaw Authentication
  slug: mycloudclaw-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CloudClaw Domain Security
  slug: mycloudclaw-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CloudClaw Vulnerability Disclosure
  slug: mycloudclaw-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mycloudclaw-com
tags:
- Company
- Artificial Intelligence
- Hosting
- Platform
- Agents
- Cloud
website: https://mycloudclaw.com/
---
