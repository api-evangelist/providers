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
  href: https://artifacts.apis.io/qrverloz-com/llms/qrverloz-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qrverloz-com-llms.txt
- group: build
  href: https://artifacts.apis.io/qrverloz-com/mcp/qrverloz-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/qrverloz-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/qrverloz-com/mcp/qrverloz-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/qrverloz-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/qrverloz-com/hosts/qrverloz-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qrverloz-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/qrverloz-com/vendors/qrverloz-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/qrverloz-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/qrverloz-com/security/qrverloz-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qrverloz-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qrverloz.com/
- group: docs
  title: ''
  type: Documentation
  url: https://qrverloz.com/docs/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://qrverloz.com/docs/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://qrverloz.com/docs/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://qrverloz.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://qrverloz.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://qrverloz.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://qrverloz.com/faq
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/neaj-Corp
created: '2026-11-22'
description: 'qrverloz-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
layout: provider
mcp_servers:
- description: Remote MCP server at qrverloz.com.
  name: QrVerloz MCP Server
  slug: qrverloz-com-mcp-yml
modified: '2026-11-22'
name: QrVerloz
nav: Providers
network: true
overview: 'QrVerloz is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  QrVerloz''s developer surface includes documentation, API reference, getting-started guide, pricing, support, and 10 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.25
  coverage:
    artifact_dirs: 9
    catalog_earned: 15.0
    catalog_earned_first_party: 0.0
    catalog_gap: 100.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 38.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: QrVerloz Domain Security
  slug: qrverloz-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: qrverloz-com
tags:
- Company
website: https://qrverloz.com/
---
