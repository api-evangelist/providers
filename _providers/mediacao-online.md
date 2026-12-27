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
  href: https://artifacts.apis.io/mediacao-online/security/mediacao-online-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mediacao-online-domain-security.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://academia.mol.legal/feed/
- group: company
  title: ''
  type: Website
  url: https://mol.legal
- group: company
  title: ''
  type: Blog
  url: https://academia.mol.legal/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mediacaonline.com/termos
- group: operate
  title: ''
  type: Support
  url: https://www.mediacaonline.com/faq
- group: company
  title: ''
  type: LinkedIn
  url: https://br.linkedin.com/company/media%C3%A7%C3%A3o-online
created: '2026-07-17'
description: MOL (Mediacao Online) is Brazil's first online dispute resolution (ODR) platform, founded in 2014 in Sao Paulo. It is a 100% digital, automated platform for negotiation, conciliation, and mediation that lets individuals, companies, and institutions resolve conflicts extrajudicially without going to court. The CNJ-compliant platform covers the full flow, from capturing cases in the courts, building agreement policies, sanitizing and enriching data, through to agreement approval and payment. MOL has facilitated tens of thousands of agreements and counts Magazine Luiza, Itau, and Caixa Economica among its clients. It is backed by 500 Global, Wayra, Canary, and Redpoint eventures. MOL exposes no public developer API or documentation surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mediacao-online.png
layout: provider
modified: '2026-10-06'
name: Mediacao Online
nav: Providers
network: true
overview: 'Mediacao Online is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal Tech, Online Dispute Resolution, Mediation, and Conflict Resolution.


  Mediacao Online''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.68
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 3.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mediacao-online/mediacao-online-2026-08-07T172328.png
security:
- kind: domain-security
  name: Mediacao Online Domain Security
  slug: mediacao-online-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: mediacao-online
tags:
- Company
- Legal Tech
- Online Dispute Resolution
- Mediation
- Conflict Resolution
- Conciliation
- Legal
- Brazil
- Software-as-a-Service
website: https://mol.legal
---
