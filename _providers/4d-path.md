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
  href: https://artifacts.apis.io/4d-path/security/4d-path-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/4d-path-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://4dpath.com/
- group: company
  title: ''
  type: About
  url: https://4dpath.com/about-us/
- group: other
  title: ''
  type: Team
  url: https://4dpath.com/our-teams/
- group: other
  title: ''
  type: Platform
  url: https://4dpath.com/platform/
- group: other
  title: ''
  type: Solutions
  url: https://4dpath.com/solutions/
- group: other
  title: ''
  type: Research
  url: https://4dpath.com/publications-posters/
- group: other
  title: ''
  type: Validation
  url: https://4dpath.com/clinical-validation/
- group: company
  title: ''
  type: Blog
  url: https://4dpath.com/news-events/
- group: company
  title: ''
  type: BlogFeeds
  url: https://4dpath.com/feed/
- group: company
  title: ''
  type: Investors
  url: https://4dpath.com/investors/
- group: operate
  title: ''
  type: Contact
  url: https://4dpath.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://4dpath.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://4dpath.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/4d-path/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/4DPath
- group: agent
  href: https://artifacts.apis.io/4d-path/llms/4d-path-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/4d-path-llms.txt
- group: commercial
  href: https://artifacts.apis.io/4d-path/terms/4d-path-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/4d-path-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/4d-path/privacy/4d-path-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/4d-path-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/4d-path/eligibility/4d-path-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/4d-path-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/4d-path/data-license/4d-path-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/4d-path-data-license.yml
coverage:
  checked: '2026-09-05'
  detail: 4D Path ships the QPOR reader as a software-as-a-medical-device product consumed by pathologists inside PathPresenter's ClinPx whole-slide viewer, and 4dpath.com is a WordPress marketing site with no developer, API, documentation or integration section anywhere in its nav or sitemap; the one API-shaped host that resolves in DNS, api.4dpath.com, is an Azure Web App that answers Microsoft's stock 404 page for its own root and for every contract path probed, including /openapi.json and /swagger/v1/swagger.json.
  evidence:
  - status: 200
    url: https://4dpath.com/
  - status: 404
    url: https://4dpath.com/openapi.json
  - status: 404
    url: https://4dpath.com/llms.txt
  - status: 404
    url: https://4dpath.com/.well-known/agent-card.json
  - status: 404
    url: https://api.4dpath.com/
  - status: 404
    url: https://api.4dpath.com/swagger/v1/swagger.json
  - status: 404
    url: https://api.github.com/orgs/4dpath
  reason: no-developer-program
  state: none
created: '2026-09-05'
description: 4D Path, Inc. is a Newton, Massachusetts computational-pathology company founded in 2016 that builds the Q-plasia OncoReader (QPOR) platform, a patented, cloud-based precision oncology and computer-aided cancer diagnostic system. Rather than conventional image-classification AI, QPOR applies statistical physics and cancer biology to digitized H&E-stained whole-slide biopsy and resection images to measure and quantify cell-cycle deregulation and tumor immune microenvironment dynamics, producing biomarker profiling, grading and therapy-response prediction without additional molecular assays such as IHC, FISH, RNA-Seq or NGS. Its lead software-as-a-medical-device product, 4D Q-plasia OncoReader Breast, received FDA Breakthrough Device Designation in November 2020, and the company has partnered with PathPresenter to distribute the reader inside the ClinPx clinical workflow platform. 4D Path publishes no public developer program, API reference, SDK or machine-readable contract of
  any kind — see x-coverage.
image: https://4dpath.com/wp-content/uploads/2024/06/4D-Path_logo.png
layout: provider
modified: '2026-09-05'
name: 4D Path
nav: Providers
network: true
overview: '4D Path is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Digital Pathology, Oncology, and Cancer Diagnostics.


  4D Path''s developer surface includes engineering blog and 20 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.66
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/4d-path/4d-path-2026-10-11T092109.png
security:
- kind: domain-security
  name: 4D Path Domain Security
  slug: 4d-path-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: 4d-path
tags:
- Company
- Healthcare
- Digital Pathology
- Oncology
- Cancer Diagnostics
- Medical Imaging
- Artificial Intelligence
- Precision Medicine
- Software as a Medical Device
- Life Sciences
- Massachusetts
website: https://4dpath.com/
---
