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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/wellintel-app/plans/wellintel-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wellintel-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/wellintel-app/well-known/wellintel-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wellintel-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/wellintel-app/hosts/wellintel-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wellintel-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/wellintel-app/vendors/wellintel-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wellintel-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/wellintel-app/security/wellintel-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wellintel-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wellintel.app/
- group: docs
  title: ''
  type: Documentation
  url: https://www.wellintel.app/help
- group: commercial
  title: ''
  type: Pricing
  url: https://www.wellintel.app/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wellintel.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wellintel.app/terms
- group: start
  title: ''
  type: SignUp
  url: https://www.wellintel.app/sign-up
coverage:
  checked: '2026-11-28'
  detail: Docs are rendered via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://www.wellintel.app/help
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: Well-Intel provides drilling permit intelligence for Texas, Oklahoma, New Mexico and Louisiana. The platform aggregates data from state registers such as the RRC, OCC, NM OGRID and LDNR, offering searchable permits, email alerts, and a clean web interface. Users can monitor new filings, receive notifications, and access historical permit information without complex setups, supporting both free and paid plans for varied needs.
image: https://www.wellintel.app/og.png
layout: provider
modified: '2026-11-28'
name: Well-Intel
nav: Providers
network: true
overview: 'Well-Intel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Oil and Gas, Data, Permits, and Alerts.


  Well-Intel''s developer surface includes documentation, pricing, signup flow, and 8 more developer resources.'
plans:
- name: Well-Intel Plans Pricing
  plan_count: 2
  slug: wellintel-app-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 13.2
      score: 13.8
      weight: 0.15
    base: 17.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.41
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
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
  previous_composite: 17.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Well-Intel Domain Security
  slug: wellintel-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wellintel-app
tags:
- Energy
- Oil and Gas
- Data
- Permits
- Alerts
website: https://wellintel.app/
---
