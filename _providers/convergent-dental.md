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
  href: https://artifacts.apis.io/convergent-dental/security/convergent-dental-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/convergent-dental-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/convergent-dental/llms/convergent-dental-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/convergent-dental-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.convergentdental.com/
- group: company
  title: ''
  type: About
  url: https://www.convergentdental.com/our-story
- group: company
  title: ''
  type: Blog
  url: https://www.convergentdental.com/blog
- group: company
  title: ''
  type: BlogFeeds
  url: https://www.convergentdental.com/blog/rss.xml
- group: company
  title: ''
  type: News
  url: https://www.convergentdental.com/news-press
- group: company
  title: ''
  type: Press
  url: https://www.convergentdental.com/press
- group: operate
  title: ''
  type: ContactUs
  url: https://www.convergentdental.com/contact-us
- group: company
  title: ''
  type: Careers
  url: https://www.convergentdental.com/careers
- group: company
  title: ''
  type: Investors
  url: https://www.convergentdental.com/investor-relations
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.convergentdental.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/convergent-dental/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/ConvergentDental/
- group: other
  href: https://artifacts.apis.io/convergent-dental/privacy/convergent-dental-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/convergent-dental-privacy-policy.yml
created: '2026-08-01'
description: Convergent Dental, Inc. is a privately held dental equipment and technology manufacturer headquartered in Waltham, Massachusetts, best known for Solea, a 9.3 micron CO2 all-tissue dental laser cleared by the FDA for hard tissue, soft tissue and osseous indications. The Solea platform is marketed for anesthesia-free, blood-free and suture-free restorative, soft tissue, pediatric, implant and cosmetic procedures, and has been extended with Solea Perioguide for minimally invasive periodontal therapy, Solea Sleep and Solea Protect. The company sells and services through its own commercial organization and a distribution partnership with Patterson Dental, and supports clinicians with training and education, clinical studies, case studies and the annual Solea Summit. Convergent Dental publishes no public developer program, API documentation, machine-readable API contract or agent surface as of this profiling pass.
image: https://www.convergentdental.com/hs-fs/hubfs/convergent_assets_202/Global_Assets/Site_Logo.png
layout: provider
modified: '2026-08-01'
name: Convergent Dental
nav: Providers
network: true
overview: 'Convergent Dental is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Dental, Healthcare, and Lasers.


  Convergent Dental''s developer surface includes engineering blog, product news, and 13 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 8.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.77
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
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
    regions:
    - north-america
  previous_composite: 7.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/convergent-dental/convergent-dental-2026-08-07T163802.png
security:
- kind: domain-security
  name: Convergent Dental Domain Security
  slug: convergent-dental-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: convergent-dental
tags:
- Company
- Medical Devices
- Dental
- Healthcare
- Lasers
- Dental Equipment
- Manufacturing
- Clinical Technology
website: https://www.convergentdental.com/
---
