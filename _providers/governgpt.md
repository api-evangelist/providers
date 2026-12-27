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
    well_known_catalog: true
  schema_version: '0.2'
  score: 13.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Hosted remote MCP server (Streamable HTTP, POST /mcp) that connects Claude Enterprise and Team to a firm''s approved GovernGPT documents and due-diligence knowledge base, exposing the search_governgpt '
  name: GovernGPT MCP Server
  slug: governgpt-mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/governgpt/rate-limits/governgpt-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/governgpt-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/governgpt/conventions/governgpt-conventions.yml
  title: ''
  type: Conventions
  url: conventions/governgpt-conventions.yml
- group: auth
  href: https://artifacts.apis.io/governgpt/authentication/governgpt-authentication.yml
  title: ''
  type: Authentication
  url: authentication/governgpt-authentication.yml
- group: auth
  href: https://artifacts.apis.io/governgpt/scopes/governgpt-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/governgpt-scopes.yml
- group: design
  href: https://artifacts.apis.io/governgpt/lifecycle/governgpt-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/governgpt-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/governgpt/errors/governgpt-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/governgpt-error-codes.yml
- group: design
  href: https://artifacts.apis.io/governgpt/conformance/governgpt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/governgpt-conformance.yml
- group: agent
  href: https://artifacts.apis.io/governgpt/llms/governgpt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/governgpt-llms.txt
- group: other
  href: https://artifacts.apis.io/governgpt/a2a/governgpt-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/governgpt-a2a.yml
- group: build
  href: https://artifacts.apis.io/governgpt/mcp/governgpt-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/governgpt-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/governgpt/well-known/governgpt-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/governgpt-well-known.yml
- group: other
  href: https://artifacts.apis.io/governgpt/hosts/governgpt-hosts.yml
  title: ''
  type: Hosts
  url: hosts/governgpt-hosts.yml
- group: build
  href: https://artifacts.apis.io/governgpt/integrations/governgpt-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/governgpt-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/governgpt/vendors/governgpt-vendors.yml
  title: ''
  type: Vendors
  url: vendors/governgpt-vendors.yml
- group: auth
  href: https://artifacts.apis.io/governgpt/security/governgpt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/governgpt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.governgpt.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.governgpt.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.governgpt.com/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.governgpt.com/tools
- group: auth
  title: ''
  type: Authentication
  url: https://docs.governgpt.com/authentication
- group: company
  title: ''
  type: Blog
  url: https://www.governgpt.com/blog
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.governgpt.com/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.governgpt.com/llms.txt
created: '2026-12-16'
description: GovernGPT is a Y Combinator-backed AI platform for investor relations and fundraising teams at asset managers. It answers institutional due-diligence questionnaires (DDQs), RFPs and investor questions consistently from the firm's approved record. It also runs a hosted MCP server, documented at docs.governgpt.com and secured with OAuth 2.1, that connects Claude Enterprise and Team to a firm's approved GovernGPT documents and due-diligence knowledge base.
image: https://www.governgpt.com/icon.svg
layout: provider
mcp_servers:
- description: ''
  name: GovernGPT MCP Server
  slug: mcp
- description: ''
  name: GovernGPT MCP Server
  slug: mcp-2
modified: '2026-12-16'
name: GovernGPT
nav: Providers
network: true
overview: 'GovernGPT is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Due Diligence, RFP, and Investor Relations.


  GovernGPT''s developer surface includes authentication, documentation, getting-started guide, API reference, engineering blog, and 18 more developer resources.'
plans:
- name: GovernGPT Plans Pricing
  plan_count: 0
  slug: governgpt-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 6
  name: GovernGPT Rate Limits
  slug: governgpt-rate-limits
scopes:
- name: GovernGPT Scopes
  scope_count: 1
  slug: governgpt-scopes
  summary_line: 1 scope
score:
  band: emerging
  composite: 24.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    base: 23.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.74
  coverage:
    artifact_dirs: 19
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.9
  facets:
    access_clarity: 6.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: GovernGPT Authentication
  slug: governgpt-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: GovernGPT Domain Security
  slug: governgpt-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: governgpt
tags:
- Company
- Artificial Intelligence
- Due Diligence
- RFP
- Investor Relations
- Asset Management
- Fundraising
- MCP
website: https://www.governgpt.com/
---
