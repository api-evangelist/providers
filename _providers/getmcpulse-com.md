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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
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
  score: 16.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Analytics for MCP servers
  name: MCPulse API
  slug: mcpulse-api
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/getmcpulse-com/rate-limits/getmcpulse-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/getmcpulse-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/getmcpulse-com/plans/getmcpulse-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getmcpulse-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getmcpulse-com/vocabulary/getmcpulse-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getmcpulse-com-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/getmcpulse-com/changelog/getmcpulse-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/getmcpulse-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/getmcpulse-com/authentication/getmcpulse-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getmcpulse-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/getmcpulse-com/conformance/getmcpulse-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getmcpulse-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getmcpulse-com/llms/getmcpulse-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getmcpulse-com-llms.txt
- group: other
  href: https://artifacts.apis.io/getmcpulse-com/a2a/getmcpulse-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/getmcpulse-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/getmcpulse-com/mcp/getmcpulse-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getmcpulse-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/getmcpulse-com/well-known/getmcpulse-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getmcpulse-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getmcpulse-com/hosts/getmcpulse-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getmcpulse-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getmcpulse-com/vendors/getmcpulse-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getmcpulse-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/getmcpulse-com/packages/getmcpulse-com-packages.yml
  title: ''
  type: Packages
  url: packages/getmcpulse-com-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@mcpulse/sdk
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getmcpulse
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.getmcpulse.com/changelog/2026-08
- group: docs
  title: ''
  type: APIReference
  url: https://docs.getmcpulse.com/api/introduction
- group: auth
  href: https://artifacts.apis.io/getmcpulse-com/security/getmcpulse-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getmcpulse-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getmcpulse.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getmcpulse.com
- group: commercial
  title: ''
  type: Pricing
  url: https://getmcpulse.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://getmcpulse.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://getmcpulse.com/install
- group: operate
  title: ''
  type: Support
  url: https://app.getmcpulse.com/login
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/getmcpulse/skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.getmcpulse.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.getmcpulse.com/.well-known/skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://docs.getmcpulse.com/mcp
  - status: 401
    url: https://api.getmcpulse.com/mcp
  - status: 200
    url: https://getmcpulse.com/
  reason: partner-login
  state: gated
created: '2026-11-09'
description: MCPulse provides analytics for MCP servers, offering insights into tool retries, ignore rates, and call success. It supplies a free tier and paid plans, with SDKs for multiple languages, and a dashboard for monitoring. The service records tool usage without altering server URLs or authentication, ensuring seamless integration.
image: https://getmcpulse.com/og/index.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.getmcpulse.com.
  name: MCPulse MCP Server
  slug: getmcpulse-com-mcp-yml
modified: '2026-11-09'
name: MCPulse
nav: Providers
network: true
overview: 'MCPulse is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Analytics, Monitoring, SDK, and MCP.


  MCPulse''s developer surface includes changelog, authentication, API reference, documentation, pricing, engineering blog, getting-started guide, and 20 more developer resources.'
plans:
- name: MCPulse Plans Pricing
  plan_count: 3
  slug: getmcpulse-com-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 1
  name: MCPulse Rate Limits
  slug: getmcpulse-com-rate-limits
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 31.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.86
  coverage:
    artifact_dirs: 20
    catalog_earned: 58.3
    catalog_earned_first_party: 20.0
    catalog_gap: 56.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 8.3
    contract_quality: 0.0
    developer_ergonomics: 55.1
    discoverability: 75.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.9
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getmcpulse-com/getmcpulse-com-2026-12-08T212124.png
security:
- kind: authentication
  name: MCPulse Authentication
  slug: getmcpulse-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: MCPulse Domain Security
  slug: getmcpulse-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getmcpulse-com
tags:
- Company
- Analytics
- Monitoring
- SDK
- MCP
website: https://getmcpulse.com/
---
