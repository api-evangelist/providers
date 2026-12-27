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
  href: https://artifacts.apis.io/histosonics/security/histosonics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/histosonics-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/histosonics/security/histosonics-domain-security.yml
  title: HistoSonics domain security probe
  type: DomainSecurity
  url: security/histosonics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/histosonics/llms/histosonics-llms.txt
  title: HistoSonics llms.txt
  type: LLMsTxt
  url: llms/histosonics-llms.txt
- group: company
  title: HistoSonics
  type: Website
  url: https://histosonics.com/
- group: company
  title: About HistoSonics
  type: About
  url: https://histosonics.com/about-us/
- group: company
  title: HistoSonics News
  type: News
  url: https://histosonics.com/resources/news/
- group: company
  title: HistoSonics news RSS feed
  type: BlogFeeds
  url: https://histosonics.com/resources/news/feed/
- group: operate
  title: Let's Talk
  type: Contact
  url: https://histosonics.com/lets-talk/
- group: company
  title: Careers at HistoSonics
  type: Careers
  url: https://histosonics.com/careers/
- group: other
  title: HistoSonics Education
  type: Education
  url: https://histosonics.com/education/
- group: other
  title: HistoSonics Events
  type: Events
  url: https://histosonics.com/events/
- group: learn
  title: HistoSonics Resource Videos
  type: Videos
  url: https://histosonics.com/resources/videos/
- group: other
  title: HistoSonics Patents
  type: Patents
  url: https://histosonics.com/patents/
- group: commercial
  title: Terms of Use
  type: TermsOfService
  url: https://histosonics.com/terms-of-use/
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://histosonics.com/privacy-policy/
- group: company
  title: HistoSonics on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/histosonics-inc-/
- group: company
  title: HistoSonics on X
  type: Twitter
  url: https://twitter.com/histosonics
- group: company
  title: HistoSonics on Forge Global (secondary market)
  type: InvestorProfile
  url: https://forgeglobal.com/histosonics_stock/
- group: commercial
  href: https://artifacts.apis.io/histosonics/terms/histosonics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/histosonics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/histosonics/privacy/histosonics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/histosonics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/histosonics/eligibility/histosonics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/histosonics-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/histosonics/data-license/histosonics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/histosonics-data-license.yml
created: '2026-08-04'
description: HistoSonics is a medical device company commercializing histotripsy, a non-invasive, non-thermal and non-ionizing sonic beam therapy that uses focused ultrasound to form a controlled bubble cloud which mechanically destroys and liquefies targeted tissue at a sub-cellular level. Its robotically assisted Edison Histotripsy System received U.S. FDA marketing authorization through the De Novo Classification Request process in October 2023 for the non-invasive destruction of liver tumors, making it the first histotripsy platform authorized anywhere in the world, and has since added CE Mark authorization in Europe and an FDA submission covering kidney tumors. The underlying science originated with researchers at the University of Michigan, and the company maintains clinical partnerships with the University of Michigan and the University of Wisconsin. HistoSonics publishes no public developer portal, API documentation, SDK, or machine-readable API specification; its public web surface
  is a marketing, clinical-evidence, physician-education and eIFU site rather than an API platform.
image: https://histosonics.com/wp-content/uploads/2023/10/logo.svg
layout: provider
modified: '2026-08-04'
name: HistoSonics
nav: Providers
network: true
overview: 'HistoSonics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Healthcare, Health Tech, and Oncology.


  HistoSonics'' developer surface includes product news and 21 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 10.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.32
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 10.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/histosonics/histosonics-2026-08-07T170230.png
security:
- kind: domain-security
  name: HistoSonics Domain Security
  slug: histosonics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: histosonics
tags:
- Company
- Medical Devices
- Healthcare
- Health Tech
- Oncology
- Focused Ultrasound
- Surgical Robotics
- Medical Imaging
website: https://histosonics.com/
---
