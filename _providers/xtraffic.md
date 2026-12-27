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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/xtraffic/hosts/xtraffic-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/xtraffic-hosts.yml
- group: other
  href: https://artifacts.apis.io/xtraffic/vendors/xtraffic-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/xtraffic-vendors.yml
- group: auth
  href: https://artifacts.apis.io/xtraffic/security/xtraffic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xtraffic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xtraffic.com/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/XTrafficAI
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/xtrafficai/
created: '2026-12-24'
description: XTraffic is a Y Combinator-backed company building AI control for traffic signals. It directly controls signals in real time for public-sector agencies, combining existing camera, detector and signal feeds (adding affordable cameras where visibility is lacking) to replace rigid predefined timing plans with demand-based control through existing controllers, while producing continuous performance measurement. No public API or developer documentation is published on its site.
image: https://xtraffic.com/public/logo.png
layout: provider
modified: '2026-12-24'
name: XTraffic
nav: Providers
network: true
overview: XTraffic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Traffic Signal Control, Artificial Intelligence, Transportation, and Smart Cities.
plans:
- name: XTraffic Plans Pricing
  plan_count: 0
  slug: xtraffic-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: XTraffic Rate Limits
  slug: xtraffic-rate-limits
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 13.3
      score: 2.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.14
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: XTraffic Domain Security
  slug: xtraffic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: xtraffic
tags:
- Company
- Traffic Signal Control
- Artificial Intelligence
- Transportation
- Smart Cities
- Public Sector
- Computer Vision
website: https://xtraffic.com/
---
