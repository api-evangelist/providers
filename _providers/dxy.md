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
api_count: 1
apis:
- description: Standardized medical data services from DXY's Open Platform (开放平台) — newly-approved drugs, drug SKU data, drug search, disease search, and hospital/institution search — delivered as REST/JSON endpoint
  name: DXY Medical Data Open Platform
  slug: dxy-medical-data-open-platform
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: http://www.dxy.cn/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://open.dxy.cn/
- group: docs
  title: ''
  type: Documentation
  url: https://open.dxy.cn/doc/8103.html
- group: docs
  title: ''
  type: APIReference
  url: https://open.dxy.cn/doc/8103.html
- group: operate
  title: ''
  type: Support
  url: http://www.dxy.cn/pages/contact.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://3g.dxy.cn/newh5/view/rule/userAgreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://3g.dxy.cn/newh5/view/rule/privacyPolicy
- group: auth
  href: https://artifacts.apis.io/dxy/security/dxy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dxy-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/dxy/terms/dxy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dxy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dxy/privacy/dxy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dxy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dxy/eligibility/dxy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dxy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dxy/ai-preferences/dxy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dxy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dxy/data-license/dxy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dxy-data-license.yml
created: '2026-07-17'
description: 'DXY (丁香园) is China''s leading digital healthcare technology company, founded in 2000 in Harbin and headquartered in Hangzhou. It operates a "D+C" dual strategy: a professional physician community and clinical toolset (drug reference "用药助手", clinical case database, medical education, and the "Insight" pharmaceutical data analytics platform) alongside consumer health services under the "丁香医生" (Dingxiang Doctor) brand. DXY also runs the Biomart / 丁香通 life-sciences supplies marketplace. Its Medical Data Open Platform (open.dxy.cn) exposes standardized healthcare data services — newly-approved drugs, drug SKU and drug search, disease search, and hospital/institution search — as REST/JSON APIs under api.dxy.cn for pharmaceutical, medical, and health-tech partners. This profile was surfaced as a portfolio company of dcm-ventures and enriched by the API Evangelist pipeline.'
image: https://www.dxy.cn/favicon.ico
layout: provider
modified: '2026-07-18'
name: DXY
nav: Providers
network: true
overview: 'DXY is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Healthcare, Medical, and Pharmaceuticals.


  DXY''s developer surface includes documentation, API reference, support, and 10 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 15.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.09
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 14.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dxy/dxy-2026-07-25T212552.png
security:
- kind: domain-security
  name: DXY Domain Security
  slug: dxy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dxy
tags:
- Company
- Enterprise
- Healthcare
- Medical
- Pharmaceuticals
- Life Sciences
- Data
- China
- Drug Data
- Open Platform
website: http://www.dxy.cn/
---
