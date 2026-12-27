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
    well_known_catalog: true
  schema_version: '0.2'
  score: 6.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for Harness Atlas directory services.
  name: Harness Atlas API
  slug: harness-atlas-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/harnessatlas-com/conformance/harnessatlas-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/harnessatlas-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/harnessatlas-com/llms/harnessatlas-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/harnessatlas-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/harnessatlas-com/mcp/harnessatlas-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/harnessatlas-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/harnessatlas-com/well-known/harnessatlas-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/harnessatlas-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/harnessatlas-com/hosts/harnessatlas-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/harnessatlas-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/harnessatlas-com/vendors/harnessatlas-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/harnessatlas-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://harnessatlas.com/company/tos-lanka-co-pvt-ltd
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://harnessatlas.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://harnessatlas.com/news
- group: docs
  title: ''
  type: Documentation
  url: https://harnessatlas.com/guides
- group: auth
  href: https://artifacts.apis.io/harnessatlas-com/security/harnessatlas-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/harnessatlas-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://harnessatlas.com/
coverage:
  detail: Documentation pages exist but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://harnessatlas.com/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: Harness Atlas is a free global directory of wire harness and cable assembly manufacturers. It provides plant‑level listings, capabilities, certifications and industry coverage for procurement, sourcing and supply‑chain teams worldwide. Users can browse, compare, and send RFQs to multiple manufacturers, while manufacturers can claim or create their own listings at no cost.
layout: provider
mcp_servers:
- description: Remote MCP server at harnessatlas.com.
  name: Harness Atlas MCP Server
  slug: harnessatlas-com-mcp-yml
modified: '2026-11-10'
name: Harness Atlas
nav: Providers
network: true
overview: 'Harness Atlas is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Directory, Procurement, Wire Harness, and Manufacturing.


  Harness Atlas'' developer surface includes documentation and 11 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 13.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.64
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
    developer_ergonomics: 9.3
    discoverability: 65.0
    operational_transparency: 0.0
  previous_composite: 13.6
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
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/harnessatlas-com/harnessatlas-com-2026-12-08T213929.png
security:
- kind: domain-security
  name: Harness Atlas Domain Security
  slug: harnessatlas-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: harnessatlas-com
tags:
- Company
- Directory
- Procurement
- Wire Harness
- Manufacturing
website: https://harnessatlas.com/
---
