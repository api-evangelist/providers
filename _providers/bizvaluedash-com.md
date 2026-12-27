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
- description: Provides access to business valuation reports and data.
  name: BizValueDash API
  slug: bizvaluedash-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/bizvaluedash-com/llms/bizvaluedash-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bizvaluedash-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/bizvaluedash-com/mcp/bizvaluedash-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bizvaluedash-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/bizvaluedash-com/hosts/bizvaluedash-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bizvaluedash-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/bizvaluedash-com/vendors/bizvaluedash-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bizvaluedash-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://bizvaluedash.com/guides
- group: auth
  href: https://artifacts.apis.io/bizvaluedash-com/security/bizvaluedash-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bizvaluedash-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bizvaluedash.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://bizvaluedash.com/get-started
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bizvaluedash.com/privacy
- group: other
  href: https://artifacts.apis.io/bizvaluedash-com/privacy/bizvaluedash-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bizvaluedash-com-privacy-policy.yml
coverage:
  checked: '2026-11-02'
  detail: Provider documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found.
  evidence:
  - status: 200
    url: https://bizvaluedash.com/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-02'
description: BizValueDash provides a monthly dashboard report that combines your business financials with market data to indicate the value of your business. It offers insights into working capital, owner dependence, and actionable recommendations, helping boards, lenders, and shareholders understand and improve company valuation.
image: https://bizvaluedash.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at bizvaluedash.com.
  name: BizValueDash MCP Server
  slug: bizvaluedash-com-mcp-yml
modified: '2026-11-02'
name: BizValueDash
nav: Providers
network: true
overview: 'BizValueDash is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Valuation, Dashboards, Business, and Analytics.


  BizValueDash''s developer surface includes documentation, getting-started guide, and 8 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 13.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.2
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 12.2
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
  name: BizValueDash Domain Security
  slug: bizvaluedash-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bizvaluedash-com
tags:
- Finance
- Valuation
- Dashboards
- Business
- Analytics
website: https://bizvaluedash.com/
---
