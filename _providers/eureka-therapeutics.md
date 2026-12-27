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
  href: https://artifacts.apis.io/eureka-therapeutics/security/eureka-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eureka-therapeutics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/eureka-therapeutics/llms/eureka-therapeutics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eureka-therapeutics-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.eurekatherapeutics.com/
- group: company
  title: ''
  type: About
  url: https://www.eurekatherapeutics.com/about/
- group: other
  title: ''
  type: Technology
  url: https://www.eurekatherapeutics.com/technology/
- group: other
  title: ''
  type: Pipeline
  url: https://www.eurekatherapeutics.com/pipeline/
- group: company
  title: ''
  type: Blog
  url: https://www.eurekatherapeutics.com/press/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.eurekatherapeutics.com/category/press-releases/feed/
- group: operate
  title: ''
  type: Support
  url: https://www.eurekatherapeutics.com/contact_us/
- group: company
  title: ''
  type: Careers
  url: https://www.eurekatherapeutics.com/careers/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.eurekatherapeutics.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eurekatherapeutics.com/terms-conditions-privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/eureka-therapeutics-inc
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/eureka-therapeutics_stock/
- group: commercial
  href: https://artifacts.apis.io/eureka-therapeutics/terms/eureka-therapeutics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eureka-therapeutics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eureka-therapeutics/privacy/eureka-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eureka-therapeutics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eureka-therapeutics/eligibility/eureka-therapeutics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eureka-therapeutics-eligibility.yml
created: '2026-08-04'
description: 'Eureka Therapeutics, Inc. is a privately held, clinical-stage biopharmaceutical company headquartered in Emeryville, California, developing T-cell therapies for solid tumors and hematologic malignancies. The company was founded by Dr. Cheng Liu and is built on two proprietary platforms: E-ALPHA, a high-throughput human antibody discovery engine used to find binders against cancer-specific targets, and ARTEMIS, an engineered T-cell receptor platform (AbTCR) designed to deliver CAR-T-level potency with a reduced cytokine-release profile. Its clinical programs include ET140203 (ARYA-1 in adults, ARYA-2 in pediatrics) and ECT204 (ARYA-3) in advanced liver cancer, alongside a GPC2 ARTEMIS T-cell program for neuroblastoma licensed from the National Cancer Institute. Eureka publishes a corporate website, pipeline and technology overviews, a press-release archive with an RSS feed, and patient-facing trial information; as of this profile it publishes no public developer portal, API
  documentation, or machine-readable API contract.'
image: https://www.eurekatherapeutics.com/wp-content/uploads/2022/05/logo-1.png
layout: provider
modified: '2026-08-04'
name: Eureka Therapeutics
nav: Providers
network: true
overview: 'Eureka Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Life Sciences, and Cell Therapy.


  Eureka Therapeutics'' developer surface includes engineering blog, support, and 15 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.82
      facet: regulatory
      mean: 12.1
      score: 0.0
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.13
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 5.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eureka-therapeutics/eureka-therapeutics-2026-08-07T165029.png
security:
- kind: domain-security
  name: Eureka Therapeutics Domain Security
  slug: eureka-therapeutics-domain-security
  summary_line: TLSv1.3
slug: eureka-therapeutics
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Life Sciences
- Cell Therapy
- Immuno-Oncology
- Oncology
- Clinical Trials
- Healthcare
website: https://www.eurekatherapeutics.com/
---
