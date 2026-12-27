---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: A web service that allows certified third-party applications to query Electronic Export Information (EEI) filings previously submitted to AESDirect via HTTP POST. Returns shipment status and filing da
  name: AESDirect WebLink Inquiry API
  slug: aesdirect-weblink-inquiry-api
- description: A web service that allows certified third-party Internet applications to pass Electronic Export Information (EEI) data directly into AESDirect via HTTP POST, eliminating double-entry for exporters and
  name: AESDirect WebLink Submission API
  slug: aesdirect-weblink-submission-api
- description: The U.S. Single Window for import and export trade reporting. The Automated Broker Interface (ABI) lets licensed customs brokers and self-filers transmit entry summaries, cargo release requests, and m
  name: Automated Commercial Environment (ACE) — EDI / ABI
  slug: ace-automated-commercial-environment
- description: A CBP web-based application for commercial and private carriers to electronically submit inbound and outbound traveler manifest data. Supports on-screen entry, bulk XML upload, and UN/EDIFACT PAXLST e
  name: eAPIS — Advance Passenger Information System
  slug: eapis-advance-passenger-information
artifact_total: 9
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.cbp.gov/rss.xml
- group: auth
  href: https://artifacts.apis.io/cbp/security/cbp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cbp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cbp.gov
- group: docs
  title: ''
  type: Documentation
  url: https://www.cbp.gov/trade/automated
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/US-CBP
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/customs-and-border-protection
- group: company
  title: ''
  type: Blog
  url: https://www.cbp.gov/newsroom
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cbp.gov/trade/automated/ace-faq
- group: operate
  title: ''
  type: StatusPage
  url: https://www.cbp.gov/trade/automated/ace-support
- group: other
  title: ''
  type: X
  url: https://x.com/CBP
- group: commercial
  href: https://artifacts.apis.io/cbp/plans/cbp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cbp-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cbp/rate-limits/cbp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cbp-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cbp/finops/cbp-finops.yml
  title: ''
  type: FinOps
  url: finops/cbp-finops.yml
- group: company
  title: ''
  type: News
  url: https://www.cbp.gov/newsroom/stats/cbp-public-data-portal
created: '2026-06-13'
description: U.S. Customs and Border Protection (CBP) is the nation's largest law enforcement agency and a major revenue-collecting authority, responsible for facilitating legitimate international trade and travel while enforcing trade laws, collecting duties, and securing the border. CBP provides REST APIs and EDI-based interfaces for trade data, import statistics, tariff schedules, ACE reporting, and automated import/export manifests through the Automated Commercial Environment (ACE), the Automated Export System (AES / AESDirect), and the Advance Passenger Information System (APIS/eAPIS).
finops:
- has_sources: false
  method: generated
  name: CBP Finops
  primary_unit: ''
  service_category: ''
  slug: cbp-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cbp.png
jsonld:
- class_count: 24
  name: Cbp Context
  property_count: 0
  slug: cbp-context
layout: provider
modified: '2026-10-06'
name: CBP
nav: Providers
network: true
overview: 'CBP is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include US Government, Trade, Customs, Import, and Export.


  The CBP catalog on APIs.io includes 1 JSON-LD context.


  CBP''s developer surface includes documentation, engineering blog, pricing, product news, and 10 more developer resources.'
plans:
- name: CBP Plans Pricing
  plan_count: 4
  slug: cbp-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: CBP Rate Limits
  slug: cbp-rate-limits
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.8
      facet: regulatory
      mean: 13.3
      score: 8.0
      weight: 0.15
    base: 20.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.03
  coverage:
    artifact_dirs: 10
    catalog_earned: 51.0
    catalog_earned_first_party: 0.0
    catalog_gap: 64.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 12.7
    developer_ergonomics: 24.4
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 20.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cbp/cbp-2026-06-20T174055.png
security:
- kind: domain-security
  name: CBP Domain Security
  slug: cbp-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cbp
tags:
- US Government
- Trade
- Customs
- Import
- Export
- Border Protection
- Tariffs
- Manifests
website: https://www.cbp.gov
---
