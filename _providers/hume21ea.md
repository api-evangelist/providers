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
api_count: 0
artifact_total: 1
common:
- group: start
  title: ''
  type: Sandbox
  url: https://wearehume.com/playground/
- group: other
  href: https://artifacts.apis.io/hume21ea/hosts/hume21ea-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hume21ea-hosts.yml
- group: other
  href: https://artifacts.apis.io/hume21ea/vendors/hume21ea-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/hume21ea-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hume21ea/security/hume21ea-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hume21ea-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wearehume.com
coverage:
  detail: the company's own front door answers a browser with an anti-bot challenge, so nothing behind it is reachable by any reader
  evidence:
  - status: 403
    url: https://equityzen.com/company/hume21ea
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-03'
description: Hume21ea is a technology company focused on providing advanced AI-driven analytics solutions for enterprise data management and decision-making. The company offers a suite of APIs that enable developers to integrate predictive modeling, data enrichment, and real-time insights into their applications, aiming to enhance operational efficiency and strategic planning across various industries.
image: https://wearehume.com/assets/share/hume-cover.png
layout: provider
modified: '2026-12-03'
name: Hume21ea
nav: Providers
network: true
overview: 'Hume21ea is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Analytics, Enterprise, Data Management, and Predictive Modeling.


  Hume21ea''s developer surface includes sandbox and 4 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.27
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.8
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hume21ea/hume21ea-2026-12-08T215432.png
security:
- kind: domain-security
  name: Hume21ea Domain Security
  slug: hume21ea-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: hume21ea
tags:
- Artificial Intelligence
- Analytics
- Enterprise
- Data Management
- Predictive Modeling
website: https://wearehume.com
---
