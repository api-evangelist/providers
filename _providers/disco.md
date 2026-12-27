---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'REST API for the DISCO eDiscovery platform providing access to datasets and metrics covering data-usage change events, review database sizes, and organizational data. Used for invoice reconciliation, '
  name: DISCO API
  slug: disco-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/disco/security/disco-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/disco-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/disco/security/disco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/disco-domain-security.yml
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/disco/refs/heads/main/plans/disco-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/disco/refs/heads/main/rate-limits/disco-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/disco/refs/heads/main/finops/disco-finops.yml
- group: company
  title: ''
  type: Website
  url: https://csdisco.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.csdisco.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://csdisco.com/offerings/ediscovery/pricing
- group: company
  title: ''
  type: Blog
  url: https://csdisco.com/blog
- group: operate
  title: ''
  type: Status
  url: https://csdisco.statuspage.io/
- group: operate
  title: ''
  type: Support
  url: https://support.csdisco.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.csdisco.com/hc/en-us/categories/changelog
created: '2026-06-13'
description: DISCO is an AI-powered eDiscovery platform providing a REST API for uploading documents, managing review sets, running AI-assisted review, tagging documents, and exporting productions. The API enables programmatic access to data-usage change events, review database metrics, and organizational data for invoice reconciliation, anomaly detection, and subscription management.
finops:
- has_sources: false
  method: generated
  name: DISCO Finops
  primary_unit: ''
  service_category: ''
  slug: disco-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/disco.png
jsonld:
- class_count: 7
  name: Disco Context
  property_count: 21
  slug: disco-context
layout: provider
modified: '2026-06-13'
name: DISCO
nav: Providers
network: true
overview: 'DISCO is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include eDiscovery, Legal Tech, Artificial Intelligence, Document Review, and Litigation.


  The DISCO catalog on APIs.io includes 1 JSON-LD context.


  DISCO''s developer surface includes documentation, pricing, engineering blog, status page, support, changelog, and 6 more developer resources.'
plans:
- name: DISCO Plans Pricing
  plan_count: 1
  slug: disco-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 1
  name: DISCO Rate Limits
  slug: disco-rate-limits
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.34
      facet: regulatory
      mean: 15.1
      score: 12.8
      weight: 0.15
    base: 28.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.18
  coverage:
    artifact_dirs: 14
    catalog_earned: 58.0
    catalog_earned_first_party: 8.0
    catalog_gap: 57.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 46.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 28.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/disco/disco-2026-06-20T180034.png
security:
- kind: domain-security
  name: DISCO Domain Security
  slug: disco-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: DISCO Trust Center
  slug: disco-trust-center
  summary_line: SOC 2, ISO 27001
slug: disco
tags:
- eDiscovery
- Legal Tech
- Artificial Intelligence
- Document Review
- Litigation
- Legal
website: https://csdisco.com/
---
