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
- group: other
  href: https://artifacts.apis.io/healthy-eating-index/hosts/healthy-eating-index-hosts.yml
  title: ''
  type: Hosts
  url: hosts/healthy-eating-index-hosts.yml
- group: other
  href: https://artifacts.apis.io/healthy-eating-index/vendors/healthy-eating-index-vendors.yml
  title: ''
  type: Vendors
  url: vendors/healthy-eating-index-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.fna.usda.gov/newsroom
- group: company
  title: ''
  type: Blog
  url: https://www.usda.gov/about-usda/news/blog
- group: auth
  href: https://artifacts.apis.io/healthy-eating-index/security/healthy-eating-index-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/healthy-eating-index-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fns.usda.gov/cnpp/healthy-eating-index-hei
- group: docs
  title: ''
  type: Documentation
  url: https://epi.grants.cancer.gov/hei/
- group: start
  title: ''
  type: GettingStarted
  url: https://epi.grants.cancer.gov/hei/calculating-hei-scores.html
- group: build
  title: ''
  type: SourceCode
  url: https://epi.grants.cancer.gov/hei/sas-code.html
- group: operate
  title: ''
  type: Support
  url: https://www.fna.usda.gov/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.usda.gov/privacy-policy
coverage:
  checked: '2026-10-30'
  detail: The Healthy Eating Index is a diet-quality score published by USDA and the National Cancer Institute as web pages, PDFs and downloadable SAS macros, and its pages name no API, contract or developer program.
  evidence:
  - status: 200
    url: https://www.fns.usda.gov/cnpp/healthy-eating-index-hei
  - status: 200
    url: https://epi.grants.cancer.gov/hei/sas-code.html
  - status: 404
    url: https://www.fna.usda.gov/openapi.json
  - status: 404
    url: https://epi.grants.cancer.gov/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-10-30'
description: 'The Healthy Eating Index (HEI) is a measure of diet quality, scored 0 to 100, that assesses how well a set of foods aligns with the Dietary Guidelines for Americans. It is not a company: it is a federal research instrument developed by USDA''s Center for Nutrition Policy and Promotion with the National Cancer Institute, which publish its scoring standards, SAS code and population scores as web pages, PDFs and ZIP downloads, with no API.'
layout: provider
modified: '2026-10-30'
name: Healthy Eating Index
nav: Providers
network: true
overview: 'Healthy Eating Index is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Nutrition, Diet Quality, Public Health, Federal Government, and Research.


  Healthy Eating Index''s developer surface includes engineering blog, documentation, getting-started guide, support, and 7 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.6
      facet: regulatory
      mean: 13.3
      score: 9.3
      weight: 0.15
    base: 12.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.94
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 46.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/healthy-eating-index/healthy-eating-index-2026-12-08T214103.png
security:
- kind: domain-security
  name: Healthy Eating Index Domain Security
  slug: healthy-eating-index-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: healthy-eating-index
tags:
- Nutrition
- Diet Quality
- Public Health
- Federal Government
- Research
- Dietary Guidelines
website: https://www.fns.usda.gov/cnpp/healthy-eating-index-hei
---
