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
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://fridayflightdeals.com/blog
- group: agent
  href: https://artifacts.apis.io/fridayflightdeals-com/mcp/fridayflightdeals-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fridayflightdeals-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/fridayflightdeals-com/hosts/fridayflightdeals-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fridayflightdeals-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fridayflightdeals-com/vendors/fridayflightdeals-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fridayflightdeals-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fridayflightdeals.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://fridayflightdeals.com/guides/how-to-fly-business-class-cheap
- group: auth
  href: https://artifacts.apis.io/fridayflightdeals-com/security/fridayflightdeals-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fridayflightdeals-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fridayflightdeals.com/
coverage:
  checked: '2026-11-08'
  detail: No public API documentation or machine-readable contract found on fridayflightdeals.com.
  evidence:
  - status: 200
    url: https://fridayflightdeals.com/
  reason: no-developer-program
  state: none
created: '2026-11-08'
description: Friday Flight Deals provides a free weekly email delivering hand‑picked flight deals that are 40‑90% off normal prices. Covering over 50 departure cities worldwide, the service curates cheap flights each Friday, helping travelers save money and never miss limited‑time offers. Subscribers receive alerts with detailed flight information, enabling quick booking before deals sell out.
image: https://og-image-api.merchantai.workers.dev/?title=Friday%20Flight%20Deals%3A%20Cheap%20Flights%2040-90%25%20Off%20(Free%20Alerts)&subtitle=Curated%20flight%20deals%20every%20Friday&template=retro&type=og
layout: provider
mcp_servers:
- description: Remote MCP server at fridayflightdeals.com.
  name: Friday Flight Deals MCP Server
  slug: fridayflightdeals-com-mcp-yml
modified: '2026-11-08'
name: Friday Flight Deals
nav: Providers
network: true
overview: 'Friday Flight Deals is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Flights, Deals, Travel, Email, and Weekly.


  Friday Flight Deals'' developer surface includes engineering blog, documentation, and 6 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 9.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.65
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 51.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fridayflightdeals-com/fridayflightdeals-com-2026-12-08T210856.png
security:
- kind: domain-security
  name: Friday Flight Deals Domain Security
  slug: fridayflightdeals-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fridayflightdeals-com
tags:
- Flights
- Deals
- Travel
- Email
- Weekly
- Company
website: https://fridayflightdeals.com/
---
