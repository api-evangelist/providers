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
  href: https://artifacts.apis.io/avistone/security/avistone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avistone-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://en.avistonebio.com
- group: company
  title: ''
  type: Website
  url: https://www.avistonebio.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.avistonebio.com/privacy_policy.html
- group: company
  title: ''
  type: Careers
  url: https://www.avistonebio.com/join_index.html
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.avistonebio.com/investor_index.html
- group: other
  href: https://artifacts.apis.io/avistone/privacy/avistone-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/avistone-privacy-policy.yml
created: '2026-07-17'
description: 'Beijing Avistone Biotechnology Co., Ltd. is a commercial-stage innovative biopharmaceutical company headquartered in Beijing, China, focused on the research, development, and commercialization of first-in-class and best-in-class oncology therapies. Founded in 2012 (originally Beijing Pearl Biotechnology) and renamed Avistone in 2018, the company has two approved cancer drugs on the market: Vebreltinib (万比锐®), a MET inhibitor approved for non-small cell lung cancer and glioma indications and included in China''s National Reimbursement Drug List, and Andamertinib (安比锐®), an EGFR exon 20 insertion inhibitor approved in 2026 for advanced NSCLC. Avistone maintains a pipeline of additional candidates (ANS01 through ANS09) across solid-tumor indications and is backed by IDG Capital. The company publishes no public developer API or programmatic surface; this profile captures its corporate and investor identity.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/avistone.png
layout: provider
modified: '2026-07-18'
name: Avistone
nav: Providers
network: true
overview: Avistone is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Biopharmaceutical, Oncology, and Pharmaceuticals.
random_paper: 33
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 8.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.87
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 6.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/avistone/avistone-2026-07-25T201949.png
security:
- kind: domain-security
  name: Avistone Domain Security
  slug: avistone-domain-security
  summary_line: TLSv1.3
slug: avistone
tags:
- Company
- Healthcare
- Biopharmaceutical
- Oncology
- Pharmaceuticals
- Drug Development
- Biotechnology
- Cancer Therapeutics
- China
website: https://en.avistonebio.com
---
