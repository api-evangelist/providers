---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
- group: company
  title: ''
  type: Website
  url: https://www.chemify.io/
- group: company
  title: ''
  type: Blog
  url: https://www.chemify.io/news-and-articles
- group: operate
  title: ''
  type: Support
  url: https://www.chemify.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.chemify.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.chemify.io/privacy-policy
- group: auth
  href: https://artifacts.apis.io/chemify/security/chemify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chemify-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/chemify/terms/chemify-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chemify-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chemify/privacy/chemify-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chemify-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chemify/eligibility/chemify-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chemify-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/chemify/data-license/chemify-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chemify-data-license.yml
created: '2026-07-17'
description: Chemify is a Glasgow-based programmable-chemistry company, spun out of the University of Glasgow in 2022 by chemist Lee Cronin, that digitizes the creation of molecules through what it calls "Chemputation." The platform fuses AI/ML-driven molecular design, a universal chemical programming language, and robotic synthesis so pharmaceutical, biotech, and industrial partners can move from a novel concept to a makeable compound end to end. In 2025 Chemify opened its first Chemifarm, a fully automated chemistry facility in Glasgow's Maryhill district that pairs its molecular-design engine with industrial-scale robotic synthesis, and closed a $50M Series B co-led by Wing Venture Capital and Insight Partners, with backing from DCVC. Chemify does not currently publish a public developer API, documentation, or SDKs; engagement runs through its partner program.
image: https://cdn.prod.website-files.com/68e42181973c7c8a774a8be9/6905222fee6fed8a244a8a7f_webclip.png
layout: provider
modified: '2026-07-18'
name: Chemify
nav: Providers
network: true
overview: 'Chemify is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Chemistry, Programmable Chemistry, Robotics, and Artificial Intelligence.


  Chemify''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 11.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.96
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chemify/chemify-2026-07-25T205143.png
security:
- kind: domain-security
  name: Chemify Domain Security
  slug: chemify-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: chemify
tags:
- Company
- Chemistry
- Programmable Chemistry
- Robotics
- Artificial Intelligence
- Machine Learning
- Drug Discovery
- Materials Science
- Automation
- Molecular Design
website: https://www.chemify.io/
---
