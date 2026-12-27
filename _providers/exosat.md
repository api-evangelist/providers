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
  href: https://artifacts.apis.io/exosat/hosts/exosat-hosts.yml
  title: ''
  type: Hosts
  url: hosts/exosat-hosts.yml
- group: other
  href: https://artifacts.apis.io/exosat/vendors/exosat-vendors.yml
  title: ''
  type: Vendors
  url: vendors/exosat-vendors.yml
- group: auth
  href: https://artifacts.apis.io/exosat/security/exosat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exosat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.exosat.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.exosat.com/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://www.exosat.com/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/exosatorbit/
- group: other
  title: ''
  type: X
  url: https://x.com/Exosat_
created: '2026-12-16'
description: Exosat builds sovereign low Earth orbit (LEO) satellite infrastructure for direct-to-device, IoT and broadband connectivity, helping operators expand coverage without borders. Its satellites work with standard 3GPP modulations, existing spectrum and locally-owned gateways, connecting NTN-capable phones for text, voice and internet, IoT sensors at Mbps-class rates, and fixed Ka-band gateways at Gbps-class rates. The company designs satellites with zero ITAR/EAR-controlled content and states a first launch in April 2027. Backed by Y Combinator. Exosat publishes no public API, developer portal or API documentation on exosat.com.
image: https://cdn.prod.website-files.com/69a9393069f4e1808f3b80fb/6a883caa664d5a9ad847b0d7_OpenGraph.png
layout: provider
modified: '2026-12-16'
name: Exosat
nav: Providers
network: true
overview: Exosat is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Satellite, Satellite Connectivity, Low Earth Orbit, and Direct-to-Device.
random_paper: 20
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 20.4
      score: 6.7
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.47
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
  facets:
    access_clarity: 8.5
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
  previous_composite: 4.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Exosat Domain Security
  slug: exosat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: exosat
tags:
- Company
- Satellite
- Satellite Connectivity
- Low Earth Orbit
- Direct-to-Device
- IoT
- Broadband
- Telecommunications
- Space
website: https://www.exosat.com
---
