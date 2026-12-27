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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: piscesCSM Agentic Access
  operation_count: 2
  slug: piscescsm-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://biosig.lab.uq.edu.au/piscescsm/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Predict API from piscesCSM — 1 operation(s) for predict.
  name: piscesCSM Predict API
  slug: piscescsm-predict-api
artifact_total: 9
collections:
- collection_type: open
  name: piscesCSM Predict API
  slug: open-piscescsm-predict-api
- collection_type: open
  name: piscesCSM API
  slug: open-piscescsm
common:
- group: commercial
  href: https://artifacts.apis.io/piscescsm/plans/piscescsm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/piscescsm-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/piscescsm/rate-limits/piscescsm-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/piscescsm-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/piscescsm/finops/piscescsm-finops.yml
  title: ''
  type: FinOps
  url: finops/piscescsm-finops.yml
- group: other
  href: https://artifacts.apis.io/piscescsm/capabilities/piscescsm-capability-edges.yml
  title: piscesCSM Business Capability Map
  type: CapabilityMap
  url: capabilities/piscescsm-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/piscescsm/agentic-access/piscescsm-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/piscescsm-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/piscescsm/security/piscescsm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/piscescsm-domain-security.yml
created: '2025-03-01'
description: Here we offer an API (Application Programming Interface) to assist users in integrating piscesCSM into their research pipelines.In summary, all jobs submitted to our server are labelled with a unique ID which is used to query the status of the job.
finops:
- has_sources: false
  method: generated
  name: piscesCSM Finops
  primary_unit: request
  service_category: API
  slug: piscescsm-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/piscescsm.png
layout: provider
modified: '2026-05-19'
name: piscesCSM
nav: Providers
network: true
overview: 'piscesCSM publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Predict API. Tagged areas include Bioinformatics, Drug Discovery, and Cancer.


  The piscesCSM catalog on APIs.io includes 1 Spectral governance ruleset.'
plans:
- name: piscesCSM Plans Pricing
  plan_count: 3
  slug: piscescsm-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 5
  name: piscesCSM Rate Limits
  slug: piscescsm-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: piscesCSM API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: piscescsm-rules
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.1
  coverage:
    artifact_dirs: 12
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 52.7
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 22.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/piscescsm/piscescsm-2026-06-20T191731.png
security:
- kind: domain-security
  name: piscesCSM Domain Security
  slug: piscescsm-domain-security
  summary_line: TLSv1.3 · DMARC
slug: piscescsm
tags:
- Bioinformatics
- Drug Discovery
- Cancer
---
