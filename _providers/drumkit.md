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
  score: 3.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/drumkit/conformance/drumkit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/drumkit-conformance.yml
- group: agent
  href: https://artifacts.apis.io/drumkit/llms/drumkit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/drumkit-llms.txt
- group: agent
  href: https://artifacts.apis.io/drumkit/mcp/drumkit-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/drumkit-mcp.yml
- group: other
  href: https://artifacts.apis.io/drumkit/hosts/drumkit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/drumkit-hosts.yml
- group: other
  href: https://artifacts.apis.io/drumkit/vendors/drumkit-vendors.yml
  title: ''
  type: Vendors
  url: vendors/drumkit-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.drumkit.ai/articles/1050915442-it-admin-microsoft-entra-setup
- group: auth
  href: https://artifacts.apis.io/drumkit/security/drumkit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/drumkit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://drumkit.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.drumkit.ai/blog
- group: docs
  title: ''
  type: Documentation
  url: https://www.drumkit.ai/
- group: operate
  title: ''
  type: Support
  url: https://help.drumkit.ai/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.drumkit.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.drumkit.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.drumkit.ai/terms-of-use
created: '2026-11-15'
description: Drumkit provides AI-powered email integration for logistics companies, enabling sales and operations teams to automate load management, capacity scheduling, and shipment tracking directly from their inbox. The platform offers a sidebar interface that pulls in tools, identifies loads, and suggests next steps, promising increased win rates, employee productivity, and profit margins while reducing cost-per-lead.
layout: provider
mcp_servers:
- description: Remote MCP server at api.drumkit.ai.
  name: Drumkit MCP Server
  slug: drumkit-mcp-yml
modified: '2026-11-15'
name: Drumkit
nav: Providers
network: true
overview: 'Drumkit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Logistics, Email Integration, and Automation.


  Drumkit''s developer surface includes getting-started guide, engineering blog, documentation, support, and 10 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 18.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.4
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.0
    operational_transparency: 14.3
  previous_composite: 18.4
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Drumkit Domain Security
  slug: drumkit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: drumkit
tags:
- Company
- Artificial Intelligence
- Logistics
- Email Integration
- Automation
website: https://drumkit.ai/
---
