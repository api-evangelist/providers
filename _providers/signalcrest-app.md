---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    mcp_server: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API & MCP documentation for SignalCrest application
  name: SignalCrest API
  slug: signalcrest-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/signalcrest-app/plans/signalcrest-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/signalcrest-app-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/signalcrest-app/hosts/signalcrest-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/signalcrest-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/signalcrest-app/vendors/signalcrest-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/signalcrest-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/signalcrest-app/security/signalcrest-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signalcrest-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://signalcrest.app/
- group: docs
  title: ''
  type: Documentation
  url: https://www.signalcrest.app/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.signalcrest.app/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.signalcrest.app/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.signalcrest.app/legal/privacy
created: '2026-11-24'
description: Signalcrest provides a trend radar for developers and founders, reading ten developer communities every 30 minutes to score real momentum and rank emerging stories. It offers free and paid plans, an API for signals, and a MCP endpoint for integration with AI agents. The platform aims to help users discover emerging technologies early and act on them.
image: https://www.signalcrest.app/opengraph-image?42a1508efa869d8e
layout: provider
modified: '2026-11-24'
name: Signalcrest
nav: Providers
network: true
overview: 'Signalcrest is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Trend Radar, Developer Tools, and MCP.


  Signalcrest''s developer surface includes documentation, pricing, and 7 more developer resources.'
plans:
- name: Signalcrest Plans Pricing
  plan_count: 4
  slug: signalcrest-app-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.08
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.1
  provenance:
    mcp: unknown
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
  name: Signalcrest Domain Security
  slug: signalcrest-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: signalcrest-app
tags:
- Company
- Trend Radar
- Developer Tools
- MCP
website: https://signalcrest.app/
---
