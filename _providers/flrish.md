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
- group: other
  href: https://artifacts.apis.io/flrish/hosts/flrish-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flrish-hosts.yml
- group: other
  href: https://artifacts.apis.io/flrish/vendors/flrish-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flrish-vendors.yml
- group: auth
  href: https://artifacts.apis.io/flrish/security/flrish-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flrish-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com/company/flrish
coverage:
  checked: '2026-12-02'
  detail: The provider's website https://flrish.co/ offers no public API documentation or machine‑readable contracts.
  evidence:
  - status: 200
    url: https://flrish.co/
  reason: no-developer-program
  state: none
created: '2026-12-01'
description: Flrish is a technology company focused on providing innovative solutions for digital transformation. The company offers a suite of APIs that enable developers to integrate advanced data processing, analytics, and automation capabilities into their applications. Flrish aims to empower businesses to streamline workflows, enhance decision-making, and accelerate time-to-market for new digital services. Through its platform, Flrish supports a range of industries including finance, healthcare, and e‑commerce, delivering scalable and secure API-driven solutions.
layout: provider
modified: '2026-12-01'
name: Flrish
nav: Providers
network: true
overview: Flrish is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, Digital Transformation, and Integration.
random_paper: 8
score:
  band: minimal
  composite: 1.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 3.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.64
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: venue_as_website
  previous_composite: 1.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flrish/flrish-2026-12-08T210115.png
security:
- kind: domain-security
  name: Flrish Domain Security
  slug: flrish-domain-security
  summary_line: TLSv1.3 · DMARC
slug: flrish
tags:
- Company
- Technology
- Digital Transformation
- Integration
website: https://equityzen.com/company/flrish
---
