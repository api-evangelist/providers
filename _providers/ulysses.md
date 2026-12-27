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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/ulysses/security/ulysses-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ulysses-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kaminashi.jp
- group: other
  title: ''
  type: CorporateSite
  url: https://corp.kaminashi.jp/
- group: company
  title: ''
  type: Blog
  url: https://note.kaminashi.jp/
- group: company
  title: ''
  type: EngineeringBlog
  url: https://kaminashi-developer.hatenablog.jp/
- group: operate
  title: ''
  type: Support
  url: https://kaminashi.jp/about/support
- group: operate
  title: ''
  type: FAQ
  url: https://kaminashi.jp/about/faq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corp.kaminashi.jp/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://corp.kaminashi.jp/security-policy
- group: auth
  href: https://artifacts.apis.io/ulysses/security/ulysses-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ulysses-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://kaminashi.jp/about/security
- group: start
  title: ''
  type: Login
  url: https://kaminashi.jp/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kaminashi-inc
- group: operate
  title: ''
  type: Contact
  url: https://kaminashi.jp/contact/new
- group: other
  title: ''
  type: CaseStudies
  url: https://kaminashi.jp/case/summary
- group: company
  title: ''
  type: Careers
  url: https://careers.kaminashi.jp/
- group: company
  title: ''
  type: News
  url: https://corp.kaminashi.jp/news
- group: agent
  href: https://artifacts.apis.io/ulysses/llms/ulysses-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ulysses-llms.txt
created: '2026-07-17'
description: Kaminashi Inc. (株式会社カミナシ) is a Tokyo-based SaaS company founded in December 2016 under its former corporate name Ulysses Inc. (ユリシーズ株式会社). It builds the Kaminashi frontline-operations DX platform for deskless workers — digital checklists and inspections, equipment maintenance (CMMS), frontline employee management, training and manuals, and reporting — serving food manufacturing, machine manufacturing, logistics, hotels, and building maintenance. Surfaced as a portfolio company of 500 Global and a16z. The company is ISMS (ISO/IEC 27001) certified and publishes no public developer API surface as of July 2026.
image: https://storage.googleapis.com/production-os-assets/assets/132450d6-2b17-4d66-9083-438c2b4df690
layout: provider
modified: '2026-07-21'
name: Ulysses (Kaminashi)
nav: Providers
network: true
overview: 'Ulysses (Kaminashi) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Frontline Operations, Manufacturing, and Food Safety.


  Ulysses (Kaminashi)''s developer surface includes engineering blog, support, FAQ, product news, and 14 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 15.1
      score: 13.9
      weight: 0.15
    base: 15.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.17
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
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
  previous_composite: 15.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ulysses/ulysses-2026-09-02T164807.png
security:
- kind: domain-security
  name: Ulysses (Kaminashi) Domain Security
  slug: ulysses-domain-security
  summary_line: TLSv1.3
- kind: trust-center
  name: Ulysses (Kaminashi) Trust Center
  slug: ulysses-trust-center
  summary_line: ISO 27001
slug: ulysses
tags:
- Company
- Software-as-a-Service
- Frontline Operations
- Manufacturing
- Food Safety
- CMMS
- Training
- Deskless Workforce
- Japan
website: https://kaminashi.jp
---
