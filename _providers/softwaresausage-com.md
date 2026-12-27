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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/softwaresausage-com/mcp/softwaresausage-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/softwaresausage-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/softwaresausage-com/hosts/softwaresausage-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/softwaresausage-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/softwaresausage-com/vendors/softwaresausage-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/softwaresausage-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://softwaresausage.com/sign-in
- group: auth
  href: https://artifacts.apis.io/softwaresausage-com/security/softwaresausage-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/softwaresausage-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://softwaresausage.com/
- group: docs
  title: ''
  type: Documentation
  url: https://softwaresausage.com/mcp
- group: company
  title: ''
  type: Blog
  url: https://softwaresausage.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://softwaresausage.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://softwaresausage.com/privacy
- group: company
  title: ''
  type: About
  url: https://softwaresausage.com/about
coverage:
  checked: '2026-11-25'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://softwaresausage.com/guides/migration-ledger
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-24'
description: Software Sausage provides AI‑driven workflow recipes and tools for software decision‑making, cost estimation, migration, and open‑source integration. It offers free, no‑sign‑in access to recipe libraries, pricing calculators, exit‑test scorers, and a marketplace of integrators, targeting developers and product teams seeking transparent, reproducible software evaluation.
image: https://softwaresausage.com/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at softwaresausage.com.
  name: Software Sausage MCP Server
  slug: softwaresausage-com-mcp-yml
modified: '2026-11-24'
name: Software Sausage
nav: Providers
network: true
overview: 'Software Sausage is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Workflows, Software Evaluation, Open Source, and Integration.


  Software Sausage''s developer surface includes documentation, engineering blog, and 9 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 13.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.27
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 51.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Software Sausage Domain Security
  slug: softwaresausage-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: softwaresausage-com
tags:
- Artificial Intelligence
- Workflows
- Software Evaluation
- Open Source
- Integration
website: https://softwaresausage.com/
---
