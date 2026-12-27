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
  type: Website
  url: https://linc-well.com/en/
- group: company
  title: ''
  type: Blog
  url: https://note.linc-well.com
- group: company
  title: ''
  type: BlogRSS
  url: https://note.com/lincwell/rss
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lincwell
- group: operate
  title: ''
  type: Support
  url: https://linc-well.com/en/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://linc-well.com/en/privacy-policy/
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://linc-well.com/en/security-policy/
- group: company
  title: ''
  type: About
  url: https://linc-well.com/en/company/
- group: other
  title: ''
  type: Products
  url: https://linc-well.com/en/service/
- group: company
  title: ''
  type: News
  url: https://linc-well.com/en/news/
- group: company
  title: ''
  type: Careers
  url: https://linc-well.com/recruit/
- group: auth
  href: https://artifacts.apis.io/lingxi-linc-well/security/lingxi-linc-well-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lingxi-linc-well-domain-security.yml
- group: build
  href: https://artifacts.apis.io/lingxi-linc-well/packages/lingxi-linc-well-packages.yml
  title: ''
  type: Packages
  url: packages/lingxi-linc-well-packages.yml
- group: agent
  href: https://artifacts.apis.io/lingxi-linc-well/llms/lingxi-linc-well-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lingxi-linc-well-llms.txt
created: '2026-07-17'
description: 'Linc''well, Inc. (株式会社Linc''well) is a Tokyo-based healthcare technology company founded in January 2018 whose stated mission is to take healthcare one step further through technology. It operates a healthcare platform that connects medical professionals with patients across online and offline care, organized into three business lines: a telehealth platform licensed to medical institutions, where patients complete everything from booking to consultation on web, smartphone, or tablet, pay by credit card or pay-later, and have medication delivered or dispensed at a local pharmacy; a Smart Clinic clinic-DX service that digitizes core primary-care operations including appointment booking, medical intake, payment, and medical record entry; and a healthcare e-commerce business covering cosmetics, contact lenses, over-the-counter medicines, online medication guidance, and prescription dispensing. Linc''well runs the CLINIC FOR clinic brand and the miteme commerce and pharmacy properties,
  and is backed by DCM Ventures. It publishes no public API, developer portal, or machine-readable API specification; integration is a commercial arrangement with medical institutions.'
image: https://linc-well.com/assets/ogp.png
layout: provider
modified: '2026-07-19'
name: Linc'well
nav: Providers
network: true
overview: 'Linc''well is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Healthcare, Health Tech, and Telehealth.


  Linc''well''s developer surface includes engineering blog, support, product news, and 11 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 12.1
      score: 9.3
      weight: 0.15
    base: 10.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.25
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 10.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lingxi-linc-well/lingxi-linc-well-2026-07-25T225250.png
security:
- kind: domain-security
  name: Linc'well Domain Security
  slug: lingxi-linc-well-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lingxi-linc-well
tags:
- Company
- Consumer
- Healthcare
- Health Tech
- Telehealth
- Digital Health
- Clinics
- Pharmacy
- E-Commerce
- Japan
- Private Company
website: https://linc-well.com/en/
---
