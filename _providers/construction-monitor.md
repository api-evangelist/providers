---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    consent_identity: signal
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST + JSON service backed by Elasticsearch that lets partners search building permits, retrieve full permit detail records, and pull delta updates on a polling schedule. Authentication is handled wit
  name: Construction Monitor Permits API
  slug: permits-api
- description: Weekly bulk delivery of permit records over secure FTP for partners that prefer batch ingestion to live API polling. Suitable for warehousing millions of permits without operating a live integration.
  name: Construction Monitor Weekly Data Dump (SFTP)
  slug: weekly-ftp
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/construction-monitor/plans/construction-monitor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/construction-monitor-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/construction-monitor/rate-limits/construction-monitor-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/construction-monitor-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/construction-monitor/finops/construction-monitor-finops.yml
  title: ''
  type: FinOps
  url: finops/construction-monitor-finops.yml
- group: auth
  href: https://artifacts.apis.io/construction-monitor/security/construction-monitor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/construction-monitor-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Construction-Monitor
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/construction-monitor
- group: company
  title: ''
  type: Website
  url: https://www.constructionmonitor.com
- group: other
  title: ''
  type: Data Products
  url: https://www.constructionmonitor.com/data
- group: operate
  title: ''
  type: Contact / API Access
  url: https://www.constructionmonitor.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.constructionmonitor.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.constructionmonitor.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.constructionmonitor.com/terms-of-use
created: '2025-02-08'
description: Construction Monitor aggregates building-permit data from county and municipal sources nationwide and resells it as construction leads, contractor intelligence, and historical permit research. Programmatic access is offered through a REST + JSON API backed by Elasticsearch and a weekly data-dump option delivered over secure FTP. Both channels are account-managed; partners receive credentials and a documented endpoint contract directly from Construction Monitor.
finops:
- has_sources: false
  method: generated
  name: Construction Monitor Finops
  primary_unit: request
  service_category: API
  slug: construction-monitor-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/construction-monitor.png
layout: provider
modified: '2026-04-29'
name: Construction Monitor
nav: Providers
network: true
overview: 'Construction Monitor is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Construction, Contractors, Lead Generation, Permits, and Real Estate.


  Construction Monitor''s developer surface includes engineering blog and 11 more developer resources.'
plans:
- name: Construction Monitor Plans Pricing
  plan_count: 3
  slug: construction-monitor-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 5
  name: Construction Monitor Rate Limits
  slug: construction-monitor-rate-limits
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 10.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.92
  coverage:
    artifact_dirs: 8
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 8.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/construction-monitor/construction-monitor-2026-06-20T174915.png
security:
- kind: domain-security
  name: Construction Monitor Domain Security
  slug: construction-monitor-domain-security
  summary_line: TLSv1.3 · DMARC
slug: construction-monitor
tags:
- Construction
- Contractors
- Lead Generation
- Permits
- Real Estate
website: https://www.constructionmonitor.com
---
