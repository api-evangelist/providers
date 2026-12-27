---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
- group: company
  title: ''
  type: Website
  url: https://www.activsurgical.com/
- group: company
  title: ''
  type: About
  url: https://www.activsurgical.com/about
- group: other
  title: ''
  type: Products
  url: https://www.activsurgical.com/products
- group: company
  title: ''
  type: Blog
  url: https://www.activsurgical.com/news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.activsurgical.com/feed/
- group: operate
  title: Contact Us
  type: Support
  url: https://www.activsurgical.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.activsurgical.com/privacy-policy
- group: auth
  title: Regulatory compliance - EU MDR declarations of conformity, ISO 13485:2016, CE Mark
  type: Compliance
  url: https://www.activsurgical.com/compliance
- group: design
  href: https://artifacts.apis.io/activ-surgical/conformance/activ-surgical-conformance.yml
  title: ''
  type: Conformance
  url: conformance/activ-surgical-conformance.yml
- group: company
  title: ''
  type: Careers
  url: https://apply.workable.com/activ-2/?lng=en
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/activ-surgical/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/ActivSurgical
- group: auth
  href: https://artifacts.apis.io/activ-surgical/security/activ-surgical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/activ-surgical-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/activ-surgical/llms/activ-surgical-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/activ-surgical-llms.txt
- group: other
  title: Forge Global - Activ Surgical stock
  type: SecondaryMarket
  url: https://forgeglobal.com/activ-surgical_stock/
- group: other
  href: https://artifacts.apis.io/activ-surgical/privacy/activ-surgical-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/activ-surgical-privacy-policy.yml
created: '2026-08-02'
description: Activ Surgical is a Boston, Massachusetts digital surgery company building intraoperative surgical intelligence for the operating room. Its flagship product, the ActivSight Intelligent Light imaging module, attaches to existing laparoscopic and robotic surgical systems and renders augmented-reality overlays on a standard monitor, letting surgeons see physiology the naked eye cannot. ActivPerfusion delivers dye-free, real-time blood-perfusion imaging using laser speckle contrast imaging, while ActivICG supports conventional indocyanine green visualization of structures such as bile ducts. The module is powered by the ActivEdge platform, a hardware-agnostic computer-vision, AI and machine-learning stack the company is building to turn intraoperative data into real-time surgical guidance. Activ Surgical performed the first autonomous robotic soft-tissue surgery in 2018, received FDA 510(k) clearance for ActivSight in April 2021 and CE Mark approval in December 2022, and sells on
  a subscription model with no capital-equipment purchase. The company publishes no public developer program, API, SDK or machine-readable API contract as of this profiling pass; its public technical surface is regulatory (EU MDR declarations of conformity, ISO 13485:2016) and clinical (peer-reviewed studies and white papers).
image: https://www.activsurgical.com/wp-content/uploads/2023/11/activ-surgical-og.jpg
layout: provider
modified: '2026-08-02'
name: Activ Surgical
nav: Providers
network: true
overview: 'Activ Surgical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Devices, Surgery, and Surgical Robotics.


  Activ Surgical''s developer surface includes engineering blog, support, and 14 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 12.1
      score: 10.7
      weight: 0.15
    base: 12.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.73
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/activ-surgical/activ-surgical-2026-08-07T160853.png
security:
- kind: domain-security
  name: Activ Surgical Domain Security
  slug: activ-surgical-domain-security
  summary_line: TLSv1.3 · DMARC
slug: activ-surgical
tags:
- Company
- Healthcare
- Medical Devices
- Surgery
- Surgical Robotics
- Medical Imaging
- Artificial Intelligence
- Computer Vision
- Augmented Reality
- Digital Health
website: https://www.activsurgical.com/
---
