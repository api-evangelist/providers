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
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/amentum/security/amentum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amentum-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.amentum.com
- group: company
  title: ''
  type: About
  url: https://www.amentum.com/about-us
- group: company
  title: ''
  type: Newsroom
  url: https://www.amentum.com/news
- group: company
  title: ''
  type: Blog
  url: https://www.amentum.com/news
- group: company
  title: ''
  type: Careers
  url: https://www.amentumcareers.com
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.amentum.com
- group: other
  title: ''
  type: SECFilings
  url: https://investors.amentum.com/financials/sec-filings/
- group: operate
  title: ''
  type: Contact
  url: https://www.amentum.com/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/amentum
- group: other
  title: ''
  type: X
  url: https://twitter.com/amentum_corp
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@amentumcorp
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.amentum.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.amentum.com/terms-of-use
- group: other
  title: ''
  type: Customers
  url: ''
- group: auth
  title: ''
  type: Compliance
  url: ''
- group: other
  title: ''
  type: Subsidiaries
  url: ''
- group: other
  title: ''
  type: Headquarters
  url: https://www.amentum.com/contact-us
- group: other
  href: https://artifacts.apis.io/amentum/privacy/amentum-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amentum-privacy-policy.yml
created: '2026-05-23'
description: 'Amentum Holdings, Inc. (NYSE: AMTM) is a global advanced engineering and technology solutions company serving U.S. federal customers across defense, intelligence, energy, space, and civilian missions, with allied work in the United Kingdom and Australia. The company was created from the spin-off of AECOM''s Management Services business in 2020, and on September 27, 2024 completed a Reverse Morris Trust transaction with Jacobs Solutions to merge Jacobs'' Critical Mission Solutions (CMS) and Cyber & Intelligence (C&I) businesses into Amentum. Post-merger Amentum reports approximately $14.4 billion in fiscal year 2025 revenue, a $47.1 billion backlog, ~53,000 employees in 80 countries, and is headquartered in Chantilly, Virginia. The business is organized around six capability areas — Mission Modernization & Sustainment, Space Systems, Digital Transformation, Sustainability & Environment, Advanced Energy Solutions, and Data Analytics & Cyber. Most delivery occurs under contract
  through classified, CAC-gated, or program portals; no public developer portal, OpenAPI, or REST API has been identified.'
features:
- description: Lifecycle engineering, operations, training, logistics, and sustainment support for U.S. and allied military, intelligence, and mission customers across air, land, sea, space, and cyber domains.
  name: Mission Modernization & Sustainment
- description: Mission systems and ground operations for civil and national security space, including prime contracting on NASA's Exploration Ground Systems Program at Kennedy Space Center supporting the Artemis program.
  name: Space Systems
- description: IT modernization, cloud migration, software engineering, data platforms, and managed services for defense, intelligence, and civilian agencies.
  name: Digital Transformation
- description: Environmental remediation, climate resilience, hazardous waste, and munitions response work for federal and state environmental missions.
  name: Sustainability & Environment
- description: Nuclear, clean energy, and energy infrastructure engineering, including Owner's Engineer roles for new Small Modular Reactor programs and support to national laboratories.
  name: Advanced Energy Solutions
- description: Mission cyber, intelligence analytics, AI/ML, and offensive and defensive cyber capabilities inherited from Jacobs' Cyber & Intelligence portfolio.
  name: Data Analytics & Cyber
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amentum.png
layout: provider
modified: '2026-05-23'
name: Amentum
nav: Providers
network: true
overview: 'Amentum is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Federal Services, Defense IT, National Security, Intelligence, and Space Systems.


  Amentum''s developer surface includes engineering blog, YouTube channel, and 14 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 13.2
      score: 10.8
      weight: 0.15
    base: 9.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.63
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 9.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/amentum/amentum-2026-06-20T171901.png
security:
- kind: domain-security
  name: Amentum Domain Security
  slug: amentum-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: amentum
tags:
- Federal Services
- Defense IT
- National Security
- Intelligence
- Space Systems
- Nuclear
- Energy
- Environmental Services
- Engineering Services
- Cyber
- Digital Transformation
- Government Contractor
website: https://www.amentum.com
---
