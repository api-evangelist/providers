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
    mcp_server: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Krusch-Nexus documentation and MCP integration specification
  name: Krusch-Nexus Documentation
  slug: krusch-nexus-documentation
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/krusch-dev/llms/krusch-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/krusch-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/krusch-dev/hosts/krusch-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/krusch-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/krusch-dev/vendors/krusch-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/krusch-dev-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kruschdev
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/itsthecsguy/ratchet/releases/tag/v0.1.2
- group: auth
  href: https://artifacts.apis.io/krusch-dev/security/krusch-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/krusch-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://krusch.dev/
coverage:
  checked: '2026-12-25'
  detail: Documentation page https://krusch.dev/docs is publicly accessible but provides no machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://krusch.dev/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: Kevin Ruschman provides AI infrastructure focusing on persistent memory, static code verification, and sandboxed execution for coding agents. The site showcases open‑source tools, agent memory systems, and engineering expertise aimed at reliable AI agent development.
image: https://krusch.dev/share-card.png?v=20260921
layout: provider
modified: '2026-12-24'
name: G-Krusch Workspace MCP
nav: Providers
network: true
overview: 'G-Krusch Workspace MCP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Infrastructure, Open Source, and Agent Memory.


  G-Krusch Workspace MCP''s developer surface includes changelog and 6 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 8.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.79
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: G-Krusch Workspace MCP Domain Security
  slug: krusch-dev-domain-security
  summary_line: TLSv1.3
slug: krusch-dev
tags:
- Company
- Artificial Intelligence
- Infrastructure
- Open Source
- Agent Memory
website: https://krusch.dev/
---
