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
  href: https://artifacts.apis.io/carrick-therapeutics/security/carrick-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carrick-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.carricktherapeutics.com
- group: company
  title: ''
  type: Blog
  url: https://www.carricktherapeutics.com/news-media/press-releases
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.carricktherapeutics.com/privacy-policy
- group: other
  href: https://artifacts.apis.io/carrick-therapeutics/privacy/carrick-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/carrick-therapeutics-privacy-policy.yml
created: '2026-07-17'
description: Carrick Therapeutics is a clinical-stage biopharmaceutical company headquartered in Boston, Massachusetts, developing novel oncology therapies aimed at improving outcomes for patients with aggressive and treatment-resistant cancers. Its pipeline centers on transcriptional CDK inhibition, led by samuraciclib (a CDK7 inhibitor in Phase 2) and CT7439 (a CDK12/13 inhibitor in Phase 1), pursued as combination therapies across advanced hormone-receptor-positive/HER2-negative breast cancer, prostate cancer, ovarian cancer, and additional indications. The company is backed by GV (Google Ventures) and was added to the API Evangelist network as a life-sciences company profile; it publishes no developer API, SDK, or documentation surface at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/carrick-therapeutics.png
layout: provider
modified: '2026-07-18'
name: Carrick Therapeutics
nav: Providers
network: true
overview: 'Carrick Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Biotechnology, Pharmaceuticals, and Oncology.


  Carrick Therapeutics'' developer surface includes engineering blog and 4 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 7.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.88
  coverage:
    artifact_dirs: 7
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.9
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
screenshot: https://apis.io/screenshots/carrick-therapeutics/carrick-therapeutics-2026-07-25T204636.png
security:
- kind: domain-security
  name: Carrick Therapeutics Domain Security
  slug: carrick-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: carrick-therapeutics
tags:
- Company
- Life Sciences
- Biotechnology
- Pharmaceuticals
- Oncology
- Clinical Stage
- Drug Development
website: https://www.carricktherapeutics.com
---
