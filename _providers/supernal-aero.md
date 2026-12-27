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
  href: https://artifacts.apis.io/supernal-aero/hosts/supernal-aero-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/supernal-aero-hosts.yml
- group: other
  href: https://artifacts.apis.io/supernal-aero/vendors/supernal-aero-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/supernal-aero-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.supernal.aero/newsroom/
- group: auth
  href: https://artifacts.apis.io/supernal-aero/security/supernal-aero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/supernal-aero-domain-security.yml
- group: company
  title: Supernal Website
  type: Website
  url: https://www.supernal.aero/
- group: company
  title: About Supernal
  type: About
  url: https://www.supernal.aero/about/
- group: other
  title: Expertise
  type: Technology
  url: https://www.supernal.aero/expertise/
- group: company
  title: Newsroom
  type: Blog
  url: https://www.supernal.aero/newsroom/
- group: operate
  title: Contact
  type: Contact
  url: https://www.supernal.aero/contactus/
- group: company
  title: Careers
  type: Careers
  url: https://jobs.supernal.aero/
- group: other
  title: Hyundai Motor Group (Parent)
  type: Parent
  url: https://www.hyundaimotorgroup.com/
- group: other
  title: FAA Newsroom (Certification Tracking)
  type: Regulator
  url: https://www.faa.gov/newsroom
- group: company
  title: LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/supernalaam/
- group: other
  title: X (Twitter)
  type: X
  url: https://x.com/supernal_aero
- group: learn
  title: YouTube
  type: YouTube
  url: https://www.youtube.com/@supernal_aero
- group: company
  title: Instagram
  type: Instagram
  url: https://www.instagram.com/supernal_aero/
- group: commercial
  title: Terms of Use
  type: TermsOfService
  url: https://www.supernal.aero/terms-of-use/
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.supernal.aero/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/supernal-aero/terms/supernal-aero-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/supernal-aero-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/supernal-aero/eligibility/supernal-aero-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/supernal-aero-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/supernal-aero/ai-preferences/supernal-aero-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/supernal-aero-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/supernal-aero/data-license/supernal-aero-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/supernal-aero-data-license.yml
coverage:
  checked: '2026-12-19'
  detail: Supernal provides no public developer portal or API documentation on its website.
  evidence:
  - status: 200
    url: https://www.supernal.aero
  reason: no-developer-program
  state: none
created: '2026-05-23'
description: Supernal is the Advanced Air Mobility (AAM) company of Hyundai Motor Group, headquartered in Washington, D.C. with engineering operations in California. Supernal is developing the SA-2, an all-electric vertical take-off and landing (eVTOL) aircraft unveiled at CES 2024, designed for short urban and regional trips with a pilot and four passengers, targeting commercial entry later this decade pending FAA Type Certification. Supernal leverages Hyundai Motor Group capabilities in design, manufacturing, batteries, motors, and software, and envisions an integrated AAM ecosystem of vertiports, sky corridors, and last-mile connectivity through robotaxis and rideshare. Supernal is hardware- and ecosystem-focused with no public consumer or developer APIs at this stage.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/supernal-aero.png
layout: provider
modified: '2026-05-23'
name: Supernal
nav: Providers
network: true
overview: 'Supernal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Advanced Air Mobility, Aerospace, Air Taxi, eVTOL, and Electric Aviation.


  Supernal''s developer surface includes engineering blog, YouTube channel, and 20 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.18
  coverage:
    artifact_dirs: 15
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
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/supernal-aero/supernal-aero-2026-06-20T194720.png
security:
- kind: domain-security
  name: Supernal Domain Security
  slug: supernal-aero-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: supernal-aero
tags:
- Advanced Air Mobility
- Aerospace
- Air Taxi
- eVTOL
- Electric Aviation
- FAA Certification
- Hyundai
- Urban Air Mobility
- Vertiports
website: https://www.supernal.aero/
---
