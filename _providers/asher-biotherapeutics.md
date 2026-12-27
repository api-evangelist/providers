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
- group: company
  title: ''
  type: BlogRSS
  url: https://asherbio.com/feed/
- group: company
  title: ''
  type: Website
  url: https://asherbio.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://asherbio.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://asherbio.com/terms-of-use/
- group: company
  title: ''
  type: Blog
  url: https://asherbio.com/news/press-releases/
- group: company
  title: ''
  type: BlogRSS
  url: https://asherbio.com/news/press-releases/feed/
- group: operate
  title: ''
  type: Contact
  url: https://asherbio.com/contact-us/
- group: company
  title: ''
  type: Careers
  url: https://asherbio.com/careers/
- group: company
  title: ''
  type: About
  url: https://asherbio.com/about-us/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/asher-biotherapeutics_stock/
- group: auth
  href: https://artifacts.apis.io/asher-biotherapeutics/security/asher-biotherapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asher-biotherapeutics-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/asher-biotherapeutics/terms/asher-biotherapeutics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/asher-biotherapeutics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/asher-biotherapeutics/privacy/asher-biotherapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/asher-biotherapeutics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/asher-biotherapeutics/eligibility/asher-biotherapeutics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/asher-biotherapeutics-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/asher-biotherapeutics/data-license/asher-biotherapeutics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/asher-biotherapeutics-data-license.yml
coverage:
  checked: '2026-08-06'
  detail: Asher Bio is a clinical-stage biologics developer whose product is a drug, not software — its entire WordPress site is four sections (platform, pipeline, news, careers) with no developer, API, or docs path; asherbio.com/api, /developers and /docs all return the site's 404 page.
  evidence:
  - status: 404
    url: https://asherbio.com/api
  - status: 404
    url: https://asherbio.com/developers
  - status: 404
    url: https://asherbio.com/openapi.json
  - status: 404
    url: https://asherbio.com/.well-known/agent-card.json
  - status: 404
    url: https://asherbio.com/llms.txt
  - status: 200
    url: https://asherbio.com/sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-08-06'
description: 'Asher Biotherapeutics (Asher Bio) is a privately held, clinical-stage biotechnology company founded in 2019 and headquartered at 650 Gateway Blvd. in South San Francisco, California. The company develops cis-targeted immunotherapies — engineered biologics that simultaneously engage an immunomodulatory receptor and a cell-type-specific target on the same immune cell, so a cytokine is only activated on the intended cell population rather than acting indiscriminately across immune subsets. Its lead candidate, etakafusp alfa (AB248), is a cis-targeted IL-2 directed at CD8+ effector T cells and is in Phase 1a/1b clinical development in cancer, alongside earlier-stage programs AB821 and AB359 and a cis-targeted cytokine augmentation program for cell therapies. Asher Bio is a therapeutics developer, not a software or platform company: it publishes no developer program, public API, SDK, or machine-readable interface.'
image: https://asherbio.com/wp-content/uploads/2021/03/home-page-card-Asher-032221.jpg
layout: provider
modified: '2026-10-06'
name: Asher Biotherapeutics
nav: Providers
network: true
overview: 'Asher Biotherapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Immunotherapy, Oncology, and Therapeutics.


  Asher Biotherapeutics'' developer surface includes engineering blog and 14 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.6
  coverage:
    artifact_dirs: 10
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
  previous_composite: 10.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/asher-biotherapeutics/asher-biotherapeutics-2026-08-07T161754.png
security:
- kind: domain-security
  name: Asher Biotherapeutics Domain Security
  slug: asher-biotherapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: asher-biotherapeutics
tags:
- Company
- Biotechnology
- Immunotherapy
- Oncology
- Therapeutics
- Clinical Stage
- Life Sciences
- Cytokines
website: https://asherbio.com/
---
