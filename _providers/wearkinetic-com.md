---
access_model:
  confidence: low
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
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/wearkinetic-com/hosts/wearkinetic-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wearkinetic-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/wearkinetic-com/vendors/wearkinetic-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wearkinetic-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kineticcomp.com/privacy?hsLang=en
- group: other
  title: ''
  type: Leadership
  url: https://kineticcomp.com/leadership
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.wearkinetic.com/
- group: auth
  href: https://artifacts.apis.io/wearkinetic-com/security/wearkinetic-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wearkinetic-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kineticcomp.com/
- group: company
  title: ''
  type: Blog
  url: https://kineticcomp.com/blog?hsLang=en
- group: operate
  title: ''
  type: Support
  url: https://kineticcomp.com/get-in-touch?hsLang=en
- group: other
  href: https://artifacts.apis.io/wearkinetic-com/privacy/wearkinetic-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wearkinetic-com-privacy-policy.yml
coverage:
  checked: '2026-10-29'
  detail: The provider's developer portal https://portal.wearkinetic.com/ returns HTML with no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://portal.wearkinetic.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Kinetic provides workers' compensation insurance and injury management solutions powered by wearable technology. Their platform combines real-time injury detection, return-to-work coordination, and claims management to help policyholders, brokers, and self-insured businesses reduce costs and improve safety. By integrating reflex wearable devices, Kinetic delivers data-driven insights that enable proactive health monitoring and streamlined compliance for frontline industries.
image: https://kineticcomp.com/hubfs/KineticInsuranceLogo_Full.svg
layout: provider
modified: '2026-10-29'
name: Kinetic
nav: Providers
network: true
overview: 'Kinetic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Workers Compensation, Wearables, and Safety.


  Kinetic''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.4
      facet: regulatory
      mean: 16.6
      score: 7.3
      weight: 0.15
    base: 10.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.43
  coverage:
    artifact_dirs: 21
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.4
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wearkinetic-com/wearkinetic-com-2026-11-03T150035.png
security:
- kind: authentication
  name: Kinetic Authentication
  slug: wearkinetic-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Kinetic Domain Security
  slug: wearkinetic-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wearkinetic-com
tags:
- Company
- Insurance
- Workers Compensation
- Wearables
- Safety
- Technology
website: https://kineticcomp.com/
---
