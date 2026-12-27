---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Memsprout provides an MCP server for AI context sharing, documented at https://memsprout.com/docs.
  name: Memsprout API
  slug: memsprout-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/memsprout-com/plans/memsprout-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/memsprout-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/memsprout-com/changelog/memsprout-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/memsprout-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/memsprout-com/conformance/memsprout-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/memsprout-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/memsprout-com/llms/memsprout-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/memsprout-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/memsprout-com/mcp/memsprout-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/memsprout-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/memsprout-com/well-known/memsprout-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/memsprout-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/memsprout-com/hosts/memsprout-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/memsprout-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/memsprout-com/vendors/memsprout-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/memsprout-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://memsprout.com/terms
- group: operate
  title: ''
  type: Support
  url: https://memsprout.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://memsprout.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://memsprout.com/pricing
- group: start
  title: ''
  type: Login
  url: https://memsprout.com/signin
- group: docs
  title: ''
  type: Documentation
  url: https://memsprout.com/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://memsprout.com/changelog
- group: auth
  href: https://artifacts.apis.io/memsprout-com/security/memsprout-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/memsprout-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://memsprout.com/
coverage:
  checked: '2026-11-18'
  detail: OpenAPI spec at https://mcp.memsprout.com/openapi.json requires Bearer token (401)
  evidence:
  - status: 401
    url: https://mcp.memsprout.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-11-18'
description: Memsprout provides a shared AI‑context platform for teams, allowing engineers, product managers and AI agents to capture decisions, gotchas and knowledge once and reuse it across tools like Claude, Cursor, Copilot and other MCP clients. The service offers spaces, topics and memories with versioning, role‑based access, audit logs and integrations, aiming to eliminate duplicated context and improve collaboration across AI‑augmented workflows.
image: https://memsprout.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.memsprout.com.
  name: Memsprout MCP Server
  slug: memsprout-com-mcp-yml
modified: '2026-11-18'
name: Memsprout
nav: Providers
network: true
overview: 'Memsprout is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Collaboration, Knowledge Management, and Team Productivity.


  Memsprout''s developer surface includes changelog, support, pricing, documentation, and 13 more developer resources.'
plans:
- name: Memsprout Plans Pricing
  plan_count: 2
  slug: memsprout-com-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 24.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.33
  coverage:
    artifact_dirs: 13
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/memsprout-com/memsprout-com-2026-12-08T230727.png
security:
- kind: domain-security
  name: Memsprout Domain Security
  slug: memsprout-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: memsprout-com
tags:
- Company
- Artificial Intelligence
- Collaboration
- Knowledge Management
- Team Productivity
website: https://memsprout.com/
---
