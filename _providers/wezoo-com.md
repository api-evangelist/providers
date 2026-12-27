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
    markdown_negotiation: true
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Wezoo provides a marketplace for office space but no public machine‑readable API was discovered.
  name: Wezoo API
  slug: wezoo-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/wezoo-com/conformance/wezoo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wezoo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wezoo-com/well-known/wezoo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wezoo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/wezoo-com/hosts/wezoo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wezoo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/wezoo-com/vendors/wezoo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wezoo-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wezoo.com/docs/terms-and-conditions
- group: operate
  title: ''
  type: StatusPage
  url: https://status.wezoo.com
- group: start
  title: ''
  type: SignUp
  url: https://wezoo.com/insights/registered-office-address-glasgow
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wezoo.com/docs/privacy-statement
- group: auth
  href: https://artifacts.apis.io/wezoo-com/security/wezoo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wezoo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wezoo.com
- group: docs
  title: ''
  type: Documentation
  url: https://book.wezoo.com/mcp
coverage:
  checked: '2026-11-22'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's documented hosts.
  evidence:
  - status: 0
    url: https://api.wezoo.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Wezoo is a global office‑broker platform that helps businesses and individuals find, compare, and book private offices, coworking spaces, and meeting rooms worldwide. Founded in London in 2024 and expanded to New York in 2025, Wezoo aggregates listings from top providers, offering real‑time pricing, flexible lease terms, and a seamless booking experience. The service covers major markets across Europe, North America, and Asia, aiming to simplify workspace procurement for remote teams, freelancers, and growing companies.
image: https://wezoo.com/wp-content/uploads/wezoo-banner.jpg
layout: provider
modified: '2026-11-22'
name: Wezoo
nav: Providers
network: true
overview: 'Wezoo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Office Broker, Real Estate, Marketplace, and Software-as-a-Service.


  Wezoo''s developer surface includes signup flow, documentation, and 9 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 17.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.86
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wezoo Domain Security
  slug: wezoo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wezoo-com
tags:
- Company
- Office Broker
- Real Estate
- Marketplace
- Software-as-a-Service
website: https://wezoo.com
---
