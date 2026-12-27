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
  href: https://artifacts.apis.io/entangl/hosts/entangl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/entangl-hosts.yml
- group: other
  href: https://artifacts.apis.io/entangl/vendors/entangl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/entangl-vendors.yml
- group: auth
  href: https://artifacts.apis.io/entangl/security/entangl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/entangl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.entangl.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.entangl.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.entangl.com/privacy.html
created: '2026-12-15'
description: 'Entangl (Entangl, Inc.) is a Y Combinator-backed company building operating intelligence for critical infrastructure, starting with data centers. Its platform wires the life of a facility into one living model: before energization it maps schematics, assets and hidden dependencies to clear commissioning readiness gates, and in live operations it fuses real-time signals from BMS, EPMS and SCADA systems to isolate root causes, detect anomalous behavior across physical and digital (OT) boundaries, and guide operator actions. Entangl does not publish a public developer API or developer documentation on its website.'
image: https://framerusercontent.com/images/wSIED5KBc1pwnizPP6nroowo4J4.png
layout: provider
modified: '2026-12-15'
name: Entangl
nav: Providers
network: true
overview: Entangl is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Center, Critical Infrastructure, Operational Technology, and Industrial Monitoring.
plans:
- name: Entangl Plans Pricing
  plan_count: 0
  slug: entangl-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Entangl Rate Limits
  slug: entangl-rate-limits
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.99
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 17.0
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
  previous_composite: 7.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Entangl Domain Security
  slug: entangl-domain-security
  summary_line: TLSv1.3
slug: entangl
tags:
- Company
- Data Center
- Critical Infrastructure
- Operational Technology
- Industrial Monitoring
- Artificial Intelligence
- Y Combinator
website: https://www.entangl.com/
---
