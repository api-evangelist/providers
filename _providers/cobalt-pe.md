---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
api_count: 0
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/cobalt-pe/hosts/cobalt-pe-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cobalt-pe-hosts.yml
- group: other
  href: https://artifacts.apis.io/cobalt-pe/vendors/cobalt-pe-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cobalt-pe-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cobalt-pe/security/cobalt-pe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cobalt-pe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cobalt.pe/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://cobalt.pe/
  reason: no-developer-program
  state: none
created: '2026-10-29'
description: 'Cobalt is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by techstars) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-10-29'
name: Cobalt
nav: Providers
network: true
overview: Cobalt is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
plans:
- name: Cobalt Plans Pricing
  plan_count: 3
  slug: cobalt-pe-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 2
  name: Cobalt Rate Limits
  slug: cobalt-pe-rate-limits
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 11.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.47
  coverage:
    artifact_dirs: 20
    catalog_earned: 35.0
    catalog_earned_first_party: 20.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 38.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.5
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/cobalt-pe/cobalt-pe-2026-11-03T124655.png
security:
- kind: authentication
  name: Cobalt Authentication
  slug: cobalt-pe-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Cobalt Domain Security
  slug: cobalt-pe-domain-security
  summary_line: DMARC
- kind: trust-center
  name: Cobalt Trust Center
  slug: cobalt-pe-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA
slug: cobalt-pe
tags:
- Company
website: https://cobalt.pe/
---
