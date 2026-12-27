---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted, OAuth 2.1-secured Model Context Protocol server that lets agents run read-only structured queries against a tenant's endpoint and agent observability data (schema discovery + analytics query),
  name: Origin Analytics MCP Server
  slug: origin-analytics-mcp-server
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.originhq.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://support.originhq.com
- group: docs
  title: ''
  type: Documentation
  url: https://support.originhq.com
- group: start
  title: ''
  type: GettingStarted
  url: https://support.originhq.com/docs/welcome-to-origin
- group: operate
  title: ''
  type: Support
  url: https://support.originhq.com
- group: company
  title: ''
  type: Blog
  url: https://www.originhq.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.originhq.com/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.originhq.com/pricing
- group: start
  title: ''
  type: Login
  url: https://dashboard.originhq.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.originhq.com/legal/service-terms
- group: auth
  title: ''
  type: Compliance
  url: https://www.originhq.com/legal/service-terms
- group: agent
  href: https://artifacts.apis.io/prelude/mcp/prelude-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/prelude-mcp.yml
- group: agent
  href: https://artifacts.apis.io/prelude/llms/prelude-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prelude-llms.txt
- group: agent
  href: https://artifacts.apis.io/prelude/well-known/prelude-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prelude-well-known.yml
- group: auth
  href: https://artifacts.apis.io/prelude/authentication/prelude-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prelude-authentication.yml
- group: design
  href: https://artifacts.apis.io/prelude/lifecycle/prelude-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/prelude-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/prelude/changelog/prelude-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/prelude-changelog.yml
- group: design
  href: https://artifacts.apis.io/prelude/conformance/prelude-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prelude-conformance.yml
- group: auth
  href: https://artifacts.apis.io/prelude/security/prelude-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prelude-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.originhq.com:443/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.preludesecurity.com/
- group: company
  title: ''
  type: Website
  url: https://www.originhq.com/preludesecurity
created: '2026-07-17'
description: Prelude Security is now Origin, an endpoint AI observability platform that inventories, observes, and measures the use of AI agents and Model Context Protocol (MCP) servers across an enterprise fleet. Deployed as a lightweight endpoint agent, Origin gives security and IT teams discovery of sanctioned and unsanctioned agents and MCP servers, security visibility into agent prompts, tool calls, file access and network activity, and spend tracking across models and teams. Origin also publishes a hosted, OAuth 2.1-secured MCP server that lets agents query endpoint and agent observability data in natural language. Backed by Insight Partners.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/prelude.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.prod.originhq.com over HTTP; 2 tools listed.
  name: Prelude MCP Server
  slug: origin
modified: '2026-07-20'
name: Prelude
nav: Providers
network: true
overview: 'Prelude is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, AI Security, AI Observability, and Endpoint Security.


  Prelude''s developer surface includes documentation, getting-started guide, support, engineering blog, changelog, pricing, authentication, and 15 more developer resources.'
random_paper: 33
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 28.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.88
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 28.9
  provenance:
    conformance: first-party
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
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/prelude/prelude-2026-09-02T151925.png
security:
- kind: authentication
  name: Prelude Authentication
  slug: prelude-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Prelude Domain Security
  slug: prelude-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: prelude
tags:
- Company
- Cybersecurity
- AI Security
- AI Observability
- Endpoint Security
- AI Agents
- MCP
- Insight Partners
- Artificial Intelligence
- Observability
- Monitoring
- Platform
website: https://www.originhq.com/
---
