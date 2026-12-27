---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    mcp_registry_listing: hosted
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation is provided via a markdown help center without a machine‑readable contract.
  name: VeriTeknik API
  slug: veriteknik-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/veriteknik-com/conformance/veriteknik-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/veriteknik-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/veriteknik-com/llms/veriteknik-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/veriteknik-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/veriteknik-com/mcp/veriteknik-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/veriteknik-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/veriteknik-com/well-known/veriteknik-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/veriteknik-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/veriteknik-com/hosts/veriteknik-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/veriteknik-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://veriteknik.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://veriteknik.com/en/privacy
- group: other
  title: ''
  type: Leadership
  url: https://veriteknik.com/en/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/veriteknik
- group: auth
  href: https://artifacts.apis.io/veriteknik-com/security/veriteknik-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/veriteknik-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://veriteknik.com/
- group: docs
  title: ''
  type: Documentation
  url: https://veriteknik.com/docs/
- group: company
  title: ''
  type: Blog
  url: https://veriteknik.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://veriteknik.com/destek/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://veriteknik.com/api/mcp
  - status: 200
    url: https://veriteknik.com/
  reason: partner-login
  state: gated
created: '2026-11-27'
description: VeriTeknik, founded in 2004, is a technology partner offering AI‑enabled DevOps, managed infrastructure, security, and cloud services. With offices in Ankara, İzmir, and The Hague, it serves enterprises across Turkey and Europe, providing solutions such as VPS hosting, AI‑ML Ops, fintech integrations, and compliance certifications like PCI‑DSS and ISO‑27001. The company emphasizes reliable digital transformation, high uptime, and extensive experience in infrastructure management.
layout: provider
mcp_servers:
- description: Remote MCP server at veriteknik.com requiring OAuth.
  name: VeriTeknik MCP Server
  slug: veriteknik-com-mcp-yml
modified: '2026-11-27'
name: VeriTeknik
nav: Providers
network: true
overview: 'VeriTeknik is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, DevOps, Infrastructure, and Security.


  VeriTeknik''s developer surface includes documentation, engineering blog, support, and 11 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 15.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.63
  coverage:
    artifact_dirs: 10
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 65.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.6
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VeriTeknik Domain Security
  slug: veriteknik-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: veriteknik-com
tags:
- Company
- Artificial Intelligence
- DevOps
- Infrastructure
- Security
- Cloud
website: https://veriteknik.com/
---
