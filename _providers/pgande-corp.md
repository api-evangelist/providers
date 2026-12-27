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
  href: https://artifacts.apis.io/pgande-corp/security/pgande-corp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pgande-corp-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pgetech
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pacificgasandelectric
- group: company
  title: ''
  type: Website
  url: https://www.pgecorp.com
description: PG&E Corporation is the parent company of Pacific Gas and Electric Company, an electric and natural gas utility serving customers in northern and central California. Operational APIs and developer resources for the utility are surfaced under the Pacific Gas and Electric Company (pg-and-e) listing.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pgande-corp.png
layout: provider
modified: '2026-04-28'
name: PG&E
nav: Providers
network: true
overview: PG&E is profiled on the [APIs.io](https://apis.io/) network.
press:
- date: ''
  title: PG&E Unveils $73 Bln Plan To Power AI-Driven Data ...
  url: https://www.rttnews.com/3578098/pg-e-unveils-73-bln-plan-to-power-ai-driven-data-center-boom.aspx
- date: ''
  title: Pacific Gas and Electric Company
  url: https://www.facebook.com/pacificgasandelectric/posts/on-the-frontlines-you-see-the-problem-before-it-becomes-one-were-using-hd-camera/1316449217184803/
- date: ''
  title: Wildfire Prevention Today and Tomorrow - PCG
  url: https://www.stocktitan.net/news/PCG/wildfire-prevention-today-and-tomorrow-pg-e-shares-2025-wildfire-coh9nkq7j143.html
- date: ''
  title: PG&E plans to become an 'AI-enabled utility' to meet ...
  url: https://dailyenergyinsider.com/featured/46074-pge-plans-to-become-an-ai-enabled-utility-to-meet-industrys-growing-energy-demands/
- date: ''
  title: PG&E Corporation – Digital Transformation Strategies
  url: https://www.globaldata.com/store/report/pg-and-e-corporation-enterprise-tech-analysis/
random_paper: 24
score:
  band: minimal
  composite: 2.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 4.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.24
  coverage:
    artifact_dirs: 6
    catalog_earned: 19.0
    catalog_earned_first_party: 0.0
    catalog_gap: 96.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 33.9
    operational_transparency: 4.8
  previous_composite: 2.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pgande-corp/pgande-corp-2026-06-20T191631.png
security:
- kind: domain-security
  name: PG&E Domain Security
  slug: pgande-corp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pgande-corp
website: https://www.pgecorp.com
---
