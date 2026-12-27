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
  href: https://artifacts.apis.io/peel-therapeutics/security/peel-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peel-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://peeltx.com/
- group: company
  title: ''
  type: About
  url: https://peeltx.com/about/
- group: company
  title: ''
  type: Blog
  url: https://peeltx.com/news/
- group: operate
  title: ''
  type: Support
  url: https://peeltx.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://peeltx.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://peeltx.com/site-terms/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/peel-therapeutics/
- group: agent
  href: https://artifacts.apis.io/peel-therapeutics/llms/peel-therapeutics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/peel-therapeutics-llms.txt
- group: commercial
  href: https://artifacts.apis.io/peel-therapeutics/terms/peel-therapeutics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/peel-therapeutics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/peel-therapeutics/privacy/peel-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/peel-therapeutics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/peel-therapeutics/eligibility/peel-therapeutics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/peel-therapeutics-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/peel-therapeutics/data-license/peel-therapeutics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/peel-therapeutics-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: Peel Therapeutics is a clinical-stage drug developer whose product is a therapeutic pipeline (EP53 nanoparticles, PEEL-224); peeltx.com is a nine-page WordPress marketing site where every developer path — /api, /developers, /docs, /openapi.json, /swagger.json, /graphql — returns the theme's 404, the Darwin.AI discovery platform is internal-only and never exposed, and the sole machine-readable surface is the CMS's default, unadvertised /wp-json/ endpoint rather than a product API.
  evidence:
  - status: 404
    url: https://peeltx.com/openapi.json
  - status: 404
    url: https://peeltx.com/developers
  - status: 404
    url: https://peeltx.com/graphql
  - status: 404
    url: https://peeltx.com/.well-known/api-catalog
  - status: 404
    url: https://peeltx.com/.well-known/agent-card.json
  - status: 200
    url: https://peeltx.com/llms.txt
  - status: 200
    url: https://peeltx.com/
  reason: not-a-software-company
  state: none
created: '2026-08-26'
description: 'Peel Therapeutics is an evolutionary-medicine biotechnology company headquartered in Salt Lake City, Utah, with research teams in the United States and Israel. Co-founded in 2015 by pediatric oncologist Dr. Joshua Schiffman, the company translates molecules that evolution has already validated in nature into therapeutics for patients with cancer and inflammatory disease. Its founding program is built on elephant p53 (EP53) — elephants carry roughly forty copies of the p53 tumor-suppressor gene against the human two — delivered as liposomal protein nanoparticles, alongside PEEL-224, a TOP1 inhibitor in clinical development. Discovery runs on the company''s proprietary, internal Darwin.AI platform and the Darwin Biobank, a comparative-oncology sample collection. Peel is a therapeutics developer rather than a software vendor: it publishes no developer program, no public API, and no machine-readable API contract.'
image: https://peeltx.com/wp-content/uploads/peel_facebook_card-scaled.jpg
layout: provider
modified: '2026-08-26'
name: Peel Therapeutics
nav: Providers
network: true
overview: 'Peel Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Life Sciences, and Healthcare.


  Peel Therapeutics'' developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 11.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.18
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/peel-therapeutics/peel-therapeutics-2026-09-02T150938.png
security:
- kind: domain-security
  name: Peel Therapeutics Domain Security
  slug: peel-therapeutics-domain-security
  summary_line: TLSv1.3
slug: peel-therapeutics
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Life Sciences
- Healthcare
- Oncology
- Drug Discovery
- Clinical Trials
- Research
website: https://peeltx.com/
---
