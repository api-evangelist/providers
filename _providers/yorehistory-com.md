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
- description: Yore provides a Model Context Protocol (MCP) endpoint for accessing its place research data.
  name: Yore History API
  slug: yore-history-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/yorehistory-com/llms/yorehistory-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yorehistory-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/yorehistory-com/mcp/yorehistory-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/yorehistory-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/yorehistory-com/hosts/yorehistory-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yorehistory-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/yorehistory-com/vendors/yorehistory-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/yorehistory-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/yorehistory-com/security/yorehistory-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yorehistory-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yorehistory.com/
- group: company
  title: ''
  type: About
  url: https://yorehistory.com/about
- group: operate
  title: ''
  type: Contact
  url: https://yorehistory.com/connect
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://yorehistory.com/privacy
coverage:
  checked: '2026-11-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found; only an MCP endpoint is documented.
  evidence:
  - status: 200
    url: https://yorehistory.com/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Yore offers an interactive documentary platform that lets users explore their family history. By entering a name, birth year and location, the service generates a narrated film mapping ancestors across time, sourcing each claim from historical records. It supports GEDCOM uploads, provides visual timelines, and presents evidence for every statement, aiming to make genealogy engaging and transparent.
image: https://yorehistory.com/opengraph-image?688e8bb1e70a32b8
layout: provider
mcp_servers:
- description: Remote MCP server at yorehistory.com.
  name: Yore MCP Server
  slug: yorehistory-com-mcp-yml
modified: '2026-11-28'
name: Yore
nav: Providers
network: true
overview: Yore is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Genealogy, History, Documentary, Family, and Education.
random_paper: 37
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.87
      facet: regulatory
      mean: 18.4
      score: 5.9
      weight: 0.15
    base: 8.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.5
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Yore Domain Security
  slug: yorehistory-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: yorehistory-com
tags:
- Genealogy
- History
- Documentary
- Family
- Education
website: https://yorehistory.com/
---
