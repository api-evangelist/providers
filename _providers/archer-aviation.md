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
- group: auth
  href: https://artifacts.apis.io/archer-aviation/security/archer-aviation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/archer-aviation-domain-security.yml
- group: company
  title: Archer Aviation Website
  type: Website
  url: https://www.archer.com/
- group: company
  title: About Archer
  type: About
  url: https://www.archer.com/about
- group: company
  title: Newsroom
  type: Blog
  url: https://www.archer.com/news
- group: other
  title: Midnight Aircraft
  type: Product
  url: https://www.archer.com/aircraft
- group: company
  title: Careers
  type: Careers
  url: https://www.archer.com/careers
- group: operate
  title: Contact
  type: Contact
  url: https://www.archer.com/contact
- group: start
  title: Archer Defense
  type: Portal
  url: https://defense.archer.com/
- group: company
  title: Investor Relations
  type: InvestorRelations
  url: https://investors.archer.com/
- group: auth
  title: SEC Filings
  type: Compliance
  url: https://investors.archer.com/financials/sec-filings
- group: operate
  title: Press Releases
  type: PressReleases
  url: https://investors.archer.com/news-events/press-releases
- group: other
  title: Governance
  type: Governance
  url: https://investors.archer.com/governance/governance-documents
- group: other
  title: FAA Newsroom (Certification Tracking)
  type: Regulator
  url: https://www.faa.gov/newsroom
- group: company
  title: LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/archer-aviation/
- group: other
  title: X (Twitter)
  type: X
  url: https://x.com/archeraviation
- group: learn
  title: YouTube
  type: YouTube
  url: https://www.youtube.com/@ArcherAviation
- group: company
  title: Instagram
  type: Instagram
  url: https://www.instagram.com/archeraviation/
- group: company
  title: Facebook
  type: Facebook
  url: https://www.facebook.com/archeraviation
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://www.archer.com/terms
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.archer.com/privacy
- group: other
  href: https://artifacts.apis.io/archer-aviation/privacy/archer-aviation-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/archer-aviation-privacy-policy.yml
created: '2026-05-23'
description: Archer Aviation is a U.S. eVTOL aircraft company developing Midnight, a piloted four-passenger all-electric aircraft designed for rapid back-to-back urban flights of roughly 20-50 miles with a ~10 minute charge between trips. Archer is pursuing FAA Type Certification and operates through commercial and defense business lines. Key partnerships include Stellantis (contract manufacturing at Archer's Covington, Georgia facility), United Airlines (launch routes including the Manhattan-Newark corridor), and a Launch Edition program in the United Arab Emirates with Abu Dhabi Aviation. Archer also has a dedicated defense division (Archer Defense) developing hybrid VTOL platforms with Anduril and supporting U.S. government missions. The company trades on the NYSE under ACHR.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/archer-aviation.png
layout: provider
modified: '2026-05-23'
name: Archer Aviation
nav: Providers
network: true
overview: 'Archer Aviation is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Advanced Air Mobility, Aerospace, Air Taxi, Defense, and eVTOL.


  Archer Aviation''s developer surface includes engineering blog, developer portal, YouTube channel, and 18 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 12.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.91
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 12.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/archer-aviation/archer-aviation-2026-06-20T172403.png
security:
- kind: domain-security
  name: Archer Aviation Domain Security
  slug: archer-aviation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: archer-aviation
tags:
- Advanced Air Mobility
- Aerospace
- Air Taxi
- Defense
- eVTOL
- Electric Aviation
- FAA Certification
- Manufacturing
- Sustainable Aviation
- Urban Air Mobility
website: https://www.archer.com/
---
