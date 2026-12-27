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
  href: https://artifacts.apis.io/sophiagenetics/security/sophiagenetics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sophiagenetics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sophiagenetics.com/home.html
- group: start
  title: ''
  type: Login
  url: https://platform.sophiagenetics.com/web/gateway/auth/navigate
- group: operate
  title: ''
  type: Support
  url: https://www.sophiagenetics.com/support/
- group: company
  title: ''
  type: Blog
  url: https://www.sophiagenetics.com/news-room/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sophiagenetics.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sophiagenetics.com/terms-of-use/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sophiagenetics
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sophiagenetics.com/
- group: commercial
  href: https://artifacts.apis.io/sophiagenetics/terms/sophiagenetics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sophiagenetics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sophiagenetics/privacy/sophiagenetics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sophiagenetics-privacy-policy.yml
created: '2026-07-17'
description: SOPHiA GENETICS (NASDAQ SOPH) is a healthcare technology company democratizing data-driven medicine through its cloud-based SOPHiA DDM Platform, which analyzes genomic, radiomic, and multimodal data to support clinicians and researchers across oncology, hereditary disorders, rare diseases, and precision medicine. The platform spans SOPHiA DDM for Genomics, Multimodal, and Radiomics, plus Alamut Visual Plus for variant interpretation and the OncoPortal knowledge base. The product is delivered as a login-gated SaaS platform; no public developer API or portal is currently published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sophiagenetics.png
layout: provider
modified: '2026-07-21'
name: sophiagenetics
nav: Providers
network: true
overview: 'sophiagenetics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Genomics, Healthcare, Bioinformatics, and Precision Medicine.


  sophiagenetics'' developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 12.1
      score: 9.6
      weight: 0.15
    base: 16.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.28
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 16.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sophiagenetics/sophiagenetics-2026-09-02T160231.png
security:
- kind: domain-security
  name: sophiagenetics Domain Security
  slug: sophiagenetics-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sophiagenetics
tags:
- Company
- Genomics
- Healthcare
- Bioinformatics
- Precision Medicine
- Oncology
- Data Analytics
- Radiomics
- Life Sciences
- Software-as-a-Service
website: https://www.sophiagenetics.com/home.html
---
