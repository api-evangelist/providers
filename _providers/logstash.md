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
api_count: 1
apis:
- description: The Logstash Monitoring API exposes node info, plugin info, node stats, hot threads, and a health report endpoint over HTTP on port 9600 by default. There is no published OpenAPI specification; see El
  name: Logstash Monitoring API
  slug: logstash-monitoring-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/logstash/plans/logstash-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/logstash-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/logstash/rate-limits/logstash-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/logstash-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/logstash/finops/logstash-finops.yml
  title: ''
  type: FinOps
  url: finops/logstash-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/elastic/logstash/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/elastic/logstash/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/elastic/logstash/blob/main/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/logstash/security/logstash-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/logstash-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/logstash/security/logstash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/logstash-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.elastic.co/logstash
- group: docs
  title: ''
  type: Documentation
  url: https://www.elastic.co/guide/en/logstash/current/index.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/elastic/logstash
- group: build
  title: ''
  type: Integrations
  url: https://www.elastic.co/integrations
- group: company
  title: ''
  type: Blog
  url: https://www.elastic.co/blog/feed
- group: other
  href: https://artifacts.apis.io/logstash/compliance/logstash-compliance.yml
  title: ''
  type: Attestations
  url: compliance/logstash-compliance.yml
created: '2025-01-01'
description: Open source server-side data processing pipeline that ingests data from multiple sources, transforms it, and sends it to a specified destination. Part of the Elastic Stack.
finops:
- has_sources: false
  method: generated
  name: Logstash Finops
  primary_unit: request
  service_category: API
  slug: logstash-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/logstash.png
layout: provider
modified: '2026-04-28'
name: Logstash
nav: Providers
network: true
overview: 'Logstash is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Data Processing, ETL, Log Management, and Pipelines.


  Logstash''s developer surface includes documentation, engineering blog, and 12 more developer resources.'
plans:
- name: Logstash Plans Pricing
  plan_count: 3
  slug: logstash-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 5
  name: Logstash Rate Limits
  slug: logstash-rate-limits
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 13.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.54
  coverage:
    artifact_dirs: 9
    catalog_earned: 28.0
    catalog_earned_first_party: 0.0
    catalog_gap: 87.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 46.4
    operational_transparency: 26.2
  previous_composite: 12.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/logstash/logstash-2026-06-20T184700.png
security:
- kind: domain-security
  name: Logstash Domain Security
  slug: logstash-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Logstash Trust Center
  slug: logstash-trust-center
  summary_line: GDPR
slug: logstash
tags:
- Data Processing
- ETL
- Log Management
- Pipelines
website: https://www.elastic.co/logstash
---
