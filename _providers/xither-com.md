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
- description: Xither provides AI vendor monitoring and compliance automation API.
  name: Xither API
  slug: xither-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/xither-com/plans/xither-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xither-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/xither-com/llms/xither-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xither-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/xither-com/mcp/xither-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/xither-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/xither-com/hosts/xither-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xither-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/xither-com/vendors/xither-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/xither-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/xither-com/security/xither-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xither-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.xither.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.xither.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.xither.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.xither.com/privacy
- group: company
  title: ''
  type: About
  url: https://www.xither.com/about
created: '2026-11-28'
description: Xither provides AI vendor monitoring and compliance automation, helping software teams track and manage AI vendor promises, data processing agreements, and policy changes. Their platform reads vendor pages daily, maintains dated records, alerts teams via email, Slack or Teams, and offers tools for generating notices and compliance documentation. Xither aims to simplify AI vendor risk management for developers and enterprises, ensuring transparency and up‑to‑date vendor information.
image: https://www.xither.com/og-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.xither.com.
  name: Xither MCP Server
  slug: xither-com-mcp-yml
modified: '2026-11-28'
name: Xither
nav: Providers
network: true
overview: 'Xither is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Vendor Management, Compliance, and Monitoring.


  Xither''s developer surface includes pricing and 10 more developer resources.'
plans:
- name: Xither Plans Pricing
  plan_count: 2
  slug: xither-com-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 15.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.43
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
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
  previous_composite: 14.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Xither Domain Security
  slug: xither-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: xither-com
tags:
- Company
- Artificial Intelligence
- Vendor Management
- Compliance
- Monitoring
- Software-as-a-Service
website: https://www.xither.com/
---
