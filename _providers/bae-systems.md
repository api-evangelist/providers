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
artifact_total: 10
common:
- group: auth
  href: https://artifacts.apis.io/bae-systems/security/bae-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bae-systems-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/baesystemsdigital
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bae-systems
- group: company
  title: ''
  type: Website
  url: https://www.baesystems.com/
- group: other
  title: ''
  type: Suppliers
  url: https://www.baesystems.com/en/our-company/suppliers
- group: company
  title: ''
  type: Careers
  url: https://www.baesystems.com/en/careers
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.baesystems.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.baesystems.com/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.baesystems.com/en/terms-and-conditions
- group: operate
  title: ''
  type: Contact
  url: https://www.baesystems.com/en/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.baesystems.com/en/newsroom
- group: auth
  title: ''
  type: Compliance
  url: ''
created: '2026-05-05'
description: BAE Systems is a British multinational defense, security, and aerospace company and one of the largest defense contractors globally. BAE Systems does not publish public developer APIs; technology integration is delivered through classified and ITAR-controlled customer programs, the Discover supplier portal, defense-program-specific data exchanges (e.g. F-35 ALIS / ODIN, Eurofighter), and FMS / government-to-government channels.
features:
- description: Major platforms (Typhoon, F-35 partnership content, Astute, Type 26, Howitzers) integrate with sovereign customer logistics, mission, and training systems under government contracts.
  name: Defense Program Integration
- description: BAE Systems' Discover portal is used by registered suppliers for purchase orders, receipts, invoicing, and quality data exchange.
  name: Supplier Portal (Discover)
- description: BAE Systems Digital Intelligence delivers managed cybersecurity, threat intelligence, financial crime (NetReveal), and intelligence-mission systems to government and regulated customers.
  name: Cybersecurity Services
- description: Long-term support contracts (UK MoD, Australian DoD, US DoD) drive private data exchange for maintenance, configuration management, and obsolescence.
  name: Through-Life Support
- description: Technical data is governed by UK Export Control, EU dual-use, and US ITAR/EAR and is not released through public APIs.
  name: Export-Controlled Releases
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bae-systems.png
layout: provider
modified: '2026-05-16'
name: BAE Systems
nav: Providers
network: true
overview: 'BAE Systems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Defense, Aerospace, Security, and Manufacturing.


  BAE Systems'' developer surface includes engineering blog and 10 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 15.1
      score: 16.5
      weight: 0.15
    base: 9.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.9
  coverage:
    artifact_dirs: 6
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 9.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bae-systems/bae-systems-2026-10-11T182032.png
security:
- kind: domain-security
  name: BAE Systems Domain Security
  slug: bae-systems-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bae-systems
tags:
- Defense
- Aerospace
- Security
- Manufacturing
use_cases:
- description: Deliver and sustain combat aircraft, naval, land, munitions, and electronics platforms for sovereign customers.
  name: Sovereign Defense Programs
- description: Tier-1 and tier-2 suppliers integrate into BAE Systems' supply chain via the Discover portal and program-specific data exchanges.
  name: Supplier Onboarding and Quality
- description: Government and regulated commercial customers consume BAE Systems Digital Intelligence offerings for threat detection, fraud analytics, and intelligence missions.
  name: Cyber and Intelligence Solutions
- description: Aircrew, ship's crew, and land force training is delivered through immersive simulators and synthetic training environments.
  name: Mission Training and Simulation
website: https://www.baesystems.com/
---
