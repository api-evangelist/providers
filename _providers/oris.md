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
  href: https://artifacts.apis.io/oris/hosts/oris-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/oris-hosts.yml
- group: other
  href: https://artifacts.apis.io/oris/vendors/oris-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/oris-vendors.yml
- group: auth
  href: https://artifacts.apis.io/oris/security/oris-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oris-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.oris-space.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oris-space.com/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.oris-space.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.oris-space.com/updates
- group: operate
  title: ''
  type: Contact
  url: https://www.oris-space.com/contact
- group: company
  title: ''
  type: Careers
  url: https://oris-space.factorialhr.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/oris-orbital-recharge-in-space/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@oris-orbitalrechargeinspace
coverage:
  checked: '2026-12-23'
  detail: ORIS S.r.l. builds laser wireless power transmission hardware for satellites, drones and lunar infrastructure; its Webflow site (technology, who-we-are, updates, contact, privacy) links no docs, developer portal, API host or contract, and pre-flight contract discovery on www and api.oris-space.com found nothing.
  evidence:
  - status: 200
    url: https://www.oris-space.com/
  - status: 200
    url: https://www.oris-space.com/technology
  - status: 200
    url: https://www.oris-space.com/who-we-are
  - status: 404
    url: https://www.oris-space.com/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: ORiS (Orbital Recharge in Space; legal entity ORIS S.r.l., Turin, Italy) develops laser-based wireless energy transmission for satellites, drones and lunar infrastructure, aiming at an in-orbit energy distribution grid for the space economy. It is backed by Earlybird and supported by ESA BIC Turin, NATO DIANA and the Thales Alenia Space Space Business Catalyst. It is a hardware and deep-tech company and publishes no public API, developer portal or machine-readable contract.
image: https://cdn.prod.website-files.com/67f564c0961218407f7c485a/6852750e9789cc04e5da5d9f_11.png
layout: provider
modified: '2026-12-23'
name: ORiS
nav: Providers
network: true
overview: 'ORiS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Wireless Power Transmission, Satellite, Drones, Space, and Defence.


  ORiS''s developer surface includes YouTube channel and 10 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.09
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ORiS Domain Security
  slug: oris-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oris
tags:
- Wireless Power Transmission
- Satellite
- Drones
- Space
- Defence
website: https://www.oris-space.com/
---
