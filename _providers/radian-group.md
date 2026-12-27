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
  href: https://artifacts.apis.io/radian-group/security/radian-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/radian-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.radian.com
- group: company
  title: ''
  type: About
  url: https://www.radian.com/who-we-are
- group: other
  title: ''
  type: Products
  url: https://www.radian.com/what-we-do/mortgage-insurance
- group: build
  title: ''
  type: Integrations
  url: https://www.radian.com/technology-integrations
- group: company
  title: ''
  type: Blog
  url: https://www.radian.com/news-and-knowledge
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.radian.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/radian
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/radian
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/RadianGroup
created: '2026-05-23'
description: 'Radian Group Inc. (NYSE: RDN) is a global, multi-line specialty insurer providing private mortgage insurance through Radian Guaranty and specialty insurance through its Inigo subsidiary at Lloyd''s of London. Additional subsidiaries include Radian Mortgage Capital and Radian Settlement Services. Radian sold its homegenius media business in 2024. The company does not publish a public developer portal or API documentation; lender integrations occur through partner loan-origination, pricing, and servicing systems. This repository captures what little machine-readable surface exists for Radian Group.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/radian-group.png
layout: provider
modified: '2026-05-23'
name: Radian Group
nav: Providers
network: true
overview: 'Radian Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Financial Services, Mortgage Insurance, Specialty Insurance, and Real Estate.


  Radian Group''s developer surface includes engineering blog, YouTube channel, and 8 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 16.6
      score: 3.0
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.24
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
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 3.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/radian-group/radian-group-2026-06-20T192525.png
security:
- kind: domain-security
  name: Radian Group Domain Security
  slug: radian-group-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: radian-group
tags:
- Insurance
- Financial Services
- Mortgage Insurance
- Specialty Insurance
- Real Estate
- Mortgage
- Publicly Traded
website: https://www.radian.com
---
