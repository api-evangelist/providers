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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/factorial-electrical-equipment/well-known/factorial-electrical-equipment-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/factorial-electrical-equipment-well-known.yml
- group: other
  href: https://artifacts.apis.io/factorial-electrical-equipment/hosts/factorial-electrical-equipment-hosts.yml
  title: ''
  type: Hosts
  url: hosts/factorial-electrical-equipment-hosts.yml
- group: other
  href: https://artifacts.apis.io/factorial-electrical-equipment/vendors/factorial-electrical-equipment-vendors.yml
  title: ''
  type: Vendors
  url: vendors/factorial-electrical-equipment-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://factorialenergy.com/blog/tour-d-electrolytes/
- group: auth
  href: https://artifacts.apis.io/factorial-electrical-equipment/security/factorial-electrical-equipment-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/factorial-electrical-equipment-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://factorialenergy.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://factorialenergy.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://factorialenergy.com/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://factorialenergy.com/contact-us/
coverage:
  checked: '2026-12-13'
  detail: No OpenAPI, AsyncAPI, GraphQL or other machine‑readable contract was found on the provider's API hosts.
  evidence:
  - status: DNS_ERROR
    url: https://api.factorialenergy.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: Factorial Energy develops high‑performing solid‑state batteries for e‑mobility, defense, AI and robotics. Based in Billerica, MA, the company focuses on scalable, drop‑in compatible battery technology that enhances safety, energy density and power output, aiming to accelerate the transition to cleaner transportation and advanced autonomous systems.
image: https://factorialenergy.com/wp-content/uploads/2026/04/Website-Thumbnail-Facebook.webp
layout: provider
modified: '2026-12-13'
name: Factorial Electrical Equipment
nav: Providers
network: true
overview: 'Factorial Electrical Equipment is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Batteries, Solid-State, and Mobility.


  Factorial Electrical Equipment''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.02
      facet: regulatory
      mean: 13.2
      score: 13.3
      weight: 0.15
    base: 9.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.64
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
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
  previous_composite: 9.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Factorial Electrical Equipment Domain Security
  slug: factorial-electrical-equipment-domain-security
  summary_line: TLSv1.3 · DMARC
slug: factorial-electrical-equipment
tags:
- Company
- Energy
- Batteries
- Solid-State
- Mobility
website: https://factorialenergy.com
---
