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
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/tabletemplates-com/plans/tabletemplates-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tabletemplates-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/tabletemplates-com/llms/tabletemplates-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tabletemplates-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/tabletemplates-com/mcp/tabletemplates-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tabletemplates-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/tabletemplates-com/hosts/tabletemplates-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tabletemplates-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tabletemplates-com/vendors/tabletemplates-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tabletemplates-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tabletemplates.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://tabletemplates.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.tabletemplates.com/login
- group: auth
  href: https://artifacts.apis.io/tabletemplates-com/security/tabletemplates-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tabletemplates-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tabletemplates.com/
coverage:
  checked: '2026-11-26'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite a public website and pricing page.
  evidence:
  - status: 200
    url: https://tabletemplates.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: TableTemplates provides premium spreadsheet templates for Excel and Google Sheets, built programmatically and tested to the cent. Each template includes protected sheets, data validation, named ranges, and printable dashboards, with a 14‑day money‑back guarantee and free updates. The company focuses on business, finance, and personal productivity use‑cases, offering both free and paid templates.
image: https://tabletemplates.com/og/default.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.tabletemplates.com.
  name: TableTemplates MCP Server
  slug: tabletemplates-com-mcp-yml
modified: '2026-11-26'
name: TableTemplates
nav: Providers
network: true
overview: 'TableTemplates is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Templates, Excel, Google Sheets, and Business.


  TableTemplates'' developer surface includes pricing and 9 more developer resources.'
plans:
- name: TableTemplates Plans Pricing
  plan_count: 12
  slug: tabletemplates-com-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 16.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.26
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 15.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TableTemplates Domain Security
  slug: tabletemplates-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tabletemplates-com
tags:
- Company
- Templates
- Excel
- Google Sheets
- Business
website: https://tabletemplates.com/
---
