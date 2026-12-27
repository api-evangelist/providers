---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Anecast provides daily weather forecasts for US cities via its website.
  name: Anecast API
  slug: anecast-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/anecast-app/mcp/anecast-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/anecast-app-mcp.yml
- group: other
  href: https://artifacts.apis.io/anecast-app/hosts/anecast-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anecast-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/anecast-app/vendors/anecast-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/anecast-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/anecast-app/security/anecast-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anecast-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://anecast.app/
- group: operate
  title: ''
  type: Support
  url: https://www.anecast.app/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.anecast.app/privacy
- group: start
  title: ''
  type: SignUp
  url: https://www.anecast.app/subscribe
- group: other
  href: https://artifacts.apis.io/anecast-app/privacy/anecast-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anecast-app-privacy-policy.yml
coverage:
  checked: '2026-11-01'
  detail: The provider's website offers weather forecasts but no public machine‑readable API specification.
  evidence:
  - status: 200
    url: https://www.anecast.app/
  - status: 404
    url: https://www.anecast.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: Anecast is a small, independent weather publication that delivers a daily morning forecast for 39 US cities. Each story is built from raw data saved first, preserving exact inputs. The numbers shown blend official forecasts with model outputs, and the site displays yesterday’s forecast alongside the official prediction. Founded by Brendan Heberton, the creator of Weather5280, Anecast aims to provide better weather insight. Users can subscribe to receive a daily email with changes, unusual conditions, and a recap of yesterday’s weather.
image: https://www.anecast.app/favicon-32.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.anecast.app.
  name: Anecast MCP Server
  slug: anecast-app-mcp-yml
modified: '2026-11-01'
name: Anecast
nav: Providers
network: true
overview: 'Anecast is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Weather, Publication, Forecast, Independent, and Weather Data.


  Anecast''s developer surface includes support, signup flow, and 7 more developer resources.'
plans:
- name: Anecast Plans Pricing
  plan_count: 0
  slug: anecast-app-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Anecast Rate Limits
  slug: anecast-app-rate-limits
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 11.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.08
  coverage:
    artifact_dirs: 22
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 60.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.1
  provenance:
    conformance: unknown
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
screenshot: https://apis.io/screenshots/anecast-app/anecast-app-2026-12-08T192235.png
security:
- kind: authentication
  name: Anecast Authentication
  slug: anecast-app-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Anecast Domain Security
  slug: anecast-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: anecast-app
tags:
- Weather
- Publication
- Forecast
- Independent
- Weather Data
website: https://anecast.app/
---
