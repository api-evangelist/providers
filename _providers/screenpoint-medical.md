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
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://screenpoint-medical.com/insights/rss.xml
- group: company
  title: ''
  type: Website
  url: https://screenpoint-medical.com/
- group: company
  title: ''
  type: Blog
  url: https://screenpoint-medical.com/insights
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://screenpoint-medical.com/privacy-policy-screenpoint-medical
- group: auth
  title: ''
  type: Security
  url: https://screenpoint-medical.com/security-reporting
- group: auth
  title: ''
  type: Compliance
  url: https://screenpoint-medical.com/security-reporting
- group: auth
  href: https://artifacts.apis.io/screenpoint-medical/security/screenpoint-medical-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/screenpoint-medical-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/screenpoint-medical/security/screenpoint-medical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/screenpoint-medical-domain-security.yml
- group: design
  href: https://artifacts.apis.io/screenpoint-medical/conformance/screenpoint-medical-conformance.yml
  title: ''
  type: Conformance
  url: conformance/screenpoint-medical-conformance.yml
- group: other
  href: https://artifacts.apis.io/screenpoint-medical/privacy/screenpoint-medical-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/screenpoint-medical-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/screenpoint-medical/compliance/screenpoint-medical-compliance.yml
  title: ''
  type: Attestations
  url: compliance/screenpoint-medical-compliance.yml
created: '2026-07-17'
description: 'ScreenPoint Medical is a Netherlands-based healthcare AI company, founded in 2014 by Professor Nico Karssemeijer and Professor Sir Michael Brady, that develops Transpara Breast AI for earlier detection of breast cancer in 2D (FFDM) and 3D (DBT) mammography. Transpara is vendor-agnostic, integrates into PACS and reading workflows via medical-imaging (DICOM) pipelines rather than a public developer API, and is FDA cleared (K241831, K232096) and CE marked (0344). The product is used in over 200 clinics across 25+ countries and is backed by three randomized controlled trials (including MASAI in The Lancet). The company is backed by Insight Partners. This profile was enriched by the API Evangelist pipeline: no public developer/API surface exists, but real security-disclosure and compliance posture were captured.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/screenpoint-medical.png
layout: provider
modified: '2026-10-06'
name: ScreenPoint Medical
nav: Providers
network: true
overview: 'ScreenPoint Medical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Medical Imaging, and Mammography.


  ScreenPoint Medical''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 12.1
      score: 20.0
      weight: 0.15
    base: 13.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.56
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 14.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/screenpoint-medical/screenpoint-medical-2026-09-02T154610.png
security:
- kind: domain-security
  name: ScreenPoint Medical Domain Security
  slug: screenpoint-medical-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ScreenPoint Medical Vulnerability Disclosure
  slug: screenpoint-medical-vulnerability-disclosure
  summary_line: contact published
slug: screenpoint-medical
tags:
- Company
- Healthcare
- Artificial Intelligence
- Medical Imaging
- Mammography
- Breast Cancer
- Radiology
- Machine Learning
website: https://screenpoint-medical.com/
---
