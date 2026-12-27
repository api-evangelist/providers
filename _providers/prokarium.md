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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/prokarium/security/prokarium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prokarium-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.prokarium.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.prokarium.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.prokarium.com/news
- group: other
  href: https://artifacts.apis.io/prokarium/privacy/prokarium-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/prokarium-privacy-policy.yml
coverage:
  checked: '2026-08-26'
  detail: Prokarium is a clinical-stage biopharmaceutical company developing the ZH9 bacterial immunotherapy for bladder cancer; its entire 96-URL sitemap is corporate, pipeline and press-release pages with no developer, docs, API or data section, and github.com/prokarium returns 404, so there is no software product for an API to sit behind.
  evidence:
  - status: 404
    url: https://www.prokarium.com/openapi.json
  - status: 404
    url: https://www.prokarium.com/.well-known/agent-card.json
  - status: 404
    url: https://www.prokarium.com/llms.txt
  - status: 404
    url: https://github.com/prokarium
  - status: 200
    url: https://www.prokarium.com/sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-08-26'
description: Prokarium is a clinical-stage biopharmaceutical company headquartered in London, UK, developing bacterial immunotherapies for solid tumors. Its foundational technology uses a proprietary attenuated strain of Salmonella enterica serovar Typhi (ZH9) as a microbial immunotherapy platform that is naturally tumor-targeting and oncolytic, designed to overcome the suppressive tumor microenvironment and generate anti-tumor immune responses while enabling diverse cargo delivery. The lead program, ZH9 for non-muscle invasive bladder cancer, is in the Phase 1/1b PARADIGM-1 trial, with a muscle-invasive bladder cancer combination arm alongside checkpoint inhibitors, an oral immune fitness agent (IO Prime), and a discovery-stage Living Cures cargo-delivery platform. Prokarium is a therapeutics developer, not a software or data company, and publishes no public API, SDK, developer portal or machine-readable interface of any kind.
layout: provider
modified: '2026-08-26'
name: Prokarium
nav: Providers
network: true
overview: 'Prokarium is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Life Sciences, and Immunotherapy.


  Prokarium''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 7.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.39
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 6.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/prokarium/prokarium-2026-09-02T152133.png
security:
- kind: domain-security
  name: Prokarium Domain Security
  slug: prokarium-domain-security
  summary_line: TLSv1.3 · HSTS
slug: prokarium
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Life Sciences
- Immunotherapy
- Oncology
- Synthetic Biology
- Clinical Trials
- Healthcare
website: https://www.prokarium.com/
---
