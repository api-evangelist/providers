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
api_count: 1
apis:
- description: Noniner provides a no‑code AI‑powered data extraction platform accessible via its web interface.
  name: Noniner API
  slug: noniner-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/noniner-io/plans/noniner-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/noniner-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/noniner-io/llms/noniner-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/noniner-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/noniner-io/mcp/noniner-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/noniner-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/noniner-io/hosts/noniner-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/noniner-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/noniner-io/vendors/noniner-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/noniner-io-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://noniner.io/news
- group: docs
  title: ''
  type: Documentation
  url: https://noniner.io/guides
- group: auth
  href: https://artifacts.apis.io/noniner-io/security/noniner-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/noniner-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://noniner.io/
coverage:
  checked: '2026-11-19'
  detail: Documentation pages exist but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found.
  evidence:
  - status: 0
    url: https://api.noniner.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Noniner provides a no‑code platform offering AI‑powered data extraction, analysis and reporting tools. Users can run over 90 ready‑made tools for tasks such as brand visibility, competitor monitoring, synthetic audience generation, and content scraping, all on a pay‑per‑use model without subscriptions. The service runs in the cloud, delivering results instantly via a web interface.
image: https://noniner.io/opengraph-image?fd5780c61fe982cf
layout: provider
mcp_servers:
- description: Remote MCP server at noniner.io.
  name: Noniner MCP Server
  slug: noniner-io-mcp-yml
modified: '2026-11-19'
name: Noniner
nav: Providers
network: true
overview: 'Noniner is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include No-Code, Artificial Intelligence, Data Extraction, Analytics, and Software-as-a-Service.


  Noniner''s developer surface includes documentation and 8 more developer resources.'
plans:
- name: Noniner Plans Pricing
  plan_count: 4
  slug: noniner-io-plans-pricing
random_paper: 22
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 12.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.92
  coverage:
    artifact_dirs: 8
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Noniner Domain Security
  slug: noniner-io-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: noniner-io
tags:
- No-Code
- Artificial Intelligence
- Data Extraction
- Analytics
- Software-as-a-Service
website: https://noniner.io/
---
