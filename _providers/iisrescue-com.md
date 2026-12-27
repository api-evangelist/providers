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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read-only access to the public offering of IIS Rescue, a fixed-price legacy IIS, classic ASP and SQL Server website migration service.
  name: IIS Rescue API
  slug: iis-rescue-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/iisrescue-com/llms/iisrescue-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iisrescue-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/iisrescue-com/mcp/iisrescue-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/iisrescue-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/iisrescue-com/hosts/iisrescue-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iisrescue-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/iisrescue-com/vendors/iisrescue-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/iisrescue-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://iisrescue.com/privacy
- group: auth
  href: https://artifacts.apis.io/iisrescue-com/security/iisrescue-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iisrescue-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iisrescue.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://iisrescue.com/two-minute-assessment
coverage:
  checked: '2026-11-12'
  detail: No OpenAPI/AsyncAPI/GraphQL spec found at standard locations; attempts returned 404.
  evidence:
  - status: 404
    url: https://iisrescue.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: IIS Rescue provides migration services for legacy IIS, classic ASP, and SQL Server websites, moving them to modern cloud hosting with a fixed-price, zero-downtime approach. They test sites before go-live, ensuring continuity for small businesses. The company focuses on reliable, hassle‑free transitions to cloud platforms, offering expertise in legacy web application migration and ongoing support.
image: https://iisrescue.com/images/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at iisrescue.com.
  name: IIS Rescue MCP Server
  slug: iisrescue-com-mcp-yml
modified: '2026-11-12'
name: IIS Rescue
nav: Providers
network: true
overview: 'IIS Rescue is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Migration, IIS, Cloud, Legacy, and Small Business.


  IIS Rescue''s developer surface includes getting-started guide and 7 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 10.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.31
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iisrescue-com/iisrescue-com-2026-12-08T215954.png
security:
- kind: domain-security
  name: IIS Rescue Domain Security
  slug: iisrescue-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: iisrescue-com
tags:
- Migration
- IIS
- Cloud
- Legacy
- Small Business
website: https://iisrescue.com/
---
