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
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/endla/security/endla-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/endla-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/endla/well-known/endla-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/endla-security.txt
- group: agent
  href: https://artifacts.apis.io/endla/well-known/endla-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/endla-well-known.yml
- group: other
  href: https://artifacts.apis.io/endla/hosts/endla-hosts.yml
  title: ''
  type: Hosts
  url: hosts/endla-hosts.yml
- group: other
  href: https://artifacts.apis.io/endla/vendors/endla-vendors.yml
  title: ''
  type: Vendors
  url: vendors/endla-vendors.yml
- group: auth
  href: https://artifacts.apis.io/endla/security/endla-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/endla-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/endla/security/endla-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/endla-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://endla.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://endla.com/privacy-policy/
- group: company
  title: ''
  type: Careers
  url: https://endla.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://endla.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://endla.com/stories/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/endla/
created: '2026-12-15'
description: Endla (Endla Pty Ltd, Australia) builds an industrial intelligence platform for energy and oil and gas operators that connects well databases, GIS, production historians and operations events into a governed asset model and digital twin, with templates for pipeline network modelling, production surveillance, scenario analysis, frac design and auto concept design.
image: https://endla.com/logo.png
layout: provider
modified: '2026-12-15'
name: Endla
nav: Providers
network: true
overview: 'Endla is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Industrial Intelligence, Oil and Gas, Energy, and Digital Twin.


  Endla''s developer surface includes engineering blog and 12 more developer resources.'
plans:
- name: Endla Plans Pricing
  plan_count: 0
  slug: endla-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Endla Rate Limits
  slug: endla-rate-limits
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 13.2
      score: 14.8
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.46
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Endla Domain Security
  slug: endla-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Endla Vulnerability Disclosure
  slug: endla-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: endla
tags:
- Company
- Industrial Intelligence
- Oil and Gas
- Energy
- Digital Twin
- Engineering
- Pipelines
website: https://endla.com
---
