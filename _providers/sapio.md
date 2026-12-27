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
- description: The Sapio REST API provides programmatic access to the Sapio Informatics Platform, enabling developers to query and create records, manage laboratory workflows, handle experimental data, configure dat
  name: Sapio REST API
  slug: sapio-rest-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/sapio/security/sapio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sapio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sapiosciences.com/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/sapiosciences/sapio-py-tutorials
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/sapiosciences
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/sapio-sciences-llc
- group: company
  title: ''
  type: Blog
  url: https://www.sapiosciences.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sapiosciences.com/sapio-pricing/
- group: other
  title: ''
  type: X
  url: https://x.com/sapiosciences
- group: commercial
  href: https://artifacts.apis.io/sapio/plans/sapio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sapio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sapio/rate-limits/sapio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sapio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sapio/finops/sapio-finops.yml
  title: ''
  type: FinOps
  url: finops/sapio-finops.yml
created: '2026-06-13'
description: Sapio Sciences provides an AI-native lab informatics platform that unifies LIMS, ELN, and Scientific Data Cloud capabilities for life sciences research. The platform exposes a RESTful API enabling programmatic access to laboratory workflows, experimental data, LIMS processes, sample management, and instrument integrations. The official Python client library sapiopylib wraps all REST API functions, supporting data record manipulation, picklist services, notebook experiments, webhook servers, and batch request processing for high-performance lab automation.
finops:
- has_sources: false
  method: generated
  name: Sapio Sciences Finops
  primary_unit: ''
  service_category: ''
  slug: sapio-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sapio.png
layout: provider
modified: '2026-06-13'
name: Sapio Sciences
nav: Providers
network: true
overview: 'Sapio Sciences is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include LIMS, ELN, Laboratory Informatics, Life Sciences, and Scientific Data.


  Sapio Sciences'' developer surface includes documentation, engineering blog, pricing, and 8 more developer resources.'
plans:
- name: Sapio Sciences Plans Pricing
  plan_count: 3
  slug: sapio-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 2
  name: Sapio Sciences Rate Limits
  slug: sapio-rate-limits
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 12.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.75
  coverage:
    artifact_dirs: 9
    catalog_earned: 42.0
    catalog_earned_first_party: 0.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 10.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sapio/sapio-2026-06-20T193445.png
security:
- kind: domain-security
  name: Sapio Sciences Domain Security
  slug: sapio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sapio
tags:
- LIMS
- ELN
- Laboratory Informatics
- Life Sciences
- Scientific Data
- Lab Automation
- Instrument Integration
- Biotechnology
- Pharma
website: https://www.sapiosciences.com/
---
