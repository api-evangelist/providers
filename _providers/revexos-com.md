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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/revexos-com/llms/revexos-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/revexos-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/revexos-com/mcp/revexos-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/revexos-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/revexos-com/hosts/revexos-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/revexos-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/revexos-com/vendors/revexos-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/revexos-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://revexos.com/blog/Pricing-Is-a-System-Not-a-Number
- group: auth
  href: https://artifacts.apis.io/revexos-com/security/revexos-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/revexos-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://revexos.com/
- group: company
  title: ''
  type: Blog
  url: https://revexos.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://revexos.com/learn
- group: docs
  title: ''
  type: APIReference
  url: https://revexos.com/mcp
- group: operate
  title: ''
  type: Support
  url: https://revexos.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://revexos.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://revexos.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/prab-hub
coverage:
  checked: '2026-11-23'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract could be found despite probing the documented API reference URL.
  evidence:
  - status: 0
    url: https://api.revexos.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: RevExOS provides lead-to-cash transformation resources, offering tools, guides, and AI plugins to streamline quoting, billing, collections, and revenue recognition. Targeting SMBs and enterprises, it integrates with platforms like SAP, Salesforce, HubSpot, QuickBooks, Xero, and Stripe, delivering practical solutions such as invoice parsers, quote generators, and three-way match checkers. The platform aims to automate and optimize revenue operations through AI-driven insights and customizable playbooks.
image: https://revexos.com/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at revexos.com.
  name: RevExOS MCP Server
  slug: revexos-com-mcp-yml
modified: '2026-11-23'
name: RevExOS
nav: Providers
network: true
overview: 'RevExOS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Lead-to-Cash, Artificial Intelligence, Automation, and Integration.


  RevExOS''s developer surface includes pricing, engineering blog, documentation, API reference, support, and 9 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 16.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.6
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 58.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RevExOS Domain Security
  slug: revexos-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: revexos-com
tags:
- Company
- Lead-to-Cash
- Artificial Intelligence
- Automation
- Integration
website: https://revexos.com/
---
