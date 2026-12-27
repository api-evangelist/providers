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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/kailera-therapeutics/security/kailera-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kailera-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kailera.com/
- group: company
  title: ''
  type: About
  url: https://www.kailera.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://investors.kailera.com/news-events/news-releases
- group: operate
  title: ''
  type: Support
  url: https://www.kailera.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kailera.com/kailera-privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kailera.com/terms-of-use/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kaileratx/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/kaileratx
- group: commercial
  href: https://artifacts.apis.io/kailera-therapeutics/terms/kailera-therapeutics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kailera-therapeutics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kailera-therapeutics/privacy/kailera-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kailera-therapeutics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kailera-therapeutics/eligibility/kailera-therapeutics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kailera-therapeutics-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/kailera-therapeutics/data-license/kailera-therapeutics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kailera-therapeutics-data-license.yml
created: '2026-07-17'
description: 'Kailera Therapeutics is a clinical-stage biopharmaceutical company focused on the next generation of obesity and cardiometabolic care through a diversified pipeline of GLP-1 based therapies. Founded in 2024 and headquartered in Waltham, Massachusetts, its lead candidate ribupatide (KAI-9531) is a once-weekly injectable GLP-1/GIP receptor dual agonist in a global Phase 3 program, alongside oral small-molecule GLP-1 candidates and tri-agonist programs licensed in part from Jiangsu Hengrui Pharmaceuticals. Kailera has raised a $400M Series A and a $600M Series B led by Bain Capital, and priced its IPO in April 2026 (NASDAQ: KLRA). This is a corporate/portfolio company profile in the API Evangelist network; Kailera publishes no public developer API surface.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kailera-therapeutics.png
layout: provider
modified: '2026-07-19'
name: Kailera Therapeutics
nav: Providers
network: true
overview: 'Kailera Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biopharmaceutical, Biotechnology, Pharmaceuticals, and Obesity.


  Kailera Therapeutics'' developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.67
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kailera-therapeutics/kailera-therapeutics-2026-07-25T223415.png
security:
- kind: domain-security
  name: Kailera Therapeutics Domain Security
  slug: kailera-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kailera-therapeutics
tags:
- Company
- Biopharmaceutical
- Biotechnology
- Pharmaceuticals
- Obesity
- Metabolic Health
- GLP-1
- Clinical Stage
- Healthcare
website: https://www.kailera.com/
---
