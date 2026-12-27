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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The ScaleOps Platform API provides programmatic access to Kubernetes cost optimization features including workload resource recommendations, real-time optimization controls, cost monitoring dashboards
  name: ScaleOps Platform API
  slug: scaleops-platform-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/scaleops/plans/scaleops-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scaleops-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/scaleops/rate-limits/scaleops-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/scaleops-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/scaleops/finops/scaleops-finops.yml
  title: ''
  type: FinOps
  url: finops/scaleops-finops.yml
- group: auth
  href: https://artifacts.apis.io/scaleops/security/scaleops-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scaleops-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/scaleops-sh
- group: company
  title: ''
  type: Website
  url: https://scaleops.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.scaleops.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/scaleops-sh
- group: company
  title: ''
  type: Blog
  url: https://scaleops.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://scaleops.com/pricing/
- group: commercial
  title: ''
  type: Cost Monitoring
  url: https://scaleops.com/product/kubernetes-cost-monitoring/
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/scaleops/refs/heads/main/vocabulary/scaleops-vocabulary.yml
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/scaleops/refs/heads/main/json-schema/scaleops-workload-schema.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/scaleops/refs/heads/main/json-ld/scaleops-context.jsonld
created: '2026-05-02'
description: ScaleOps is an autonomous Kubernetes cost optimization and resource management platform that continuously manages cloud infrastructure resources in real-time based on actual workload behavior. ScaleOps eliminates the need for manual resource configuration by automatically right-sizing CPU, memory, and replica counts for containers and clusters. The platform integrates natively with AWS, GCP, Azure cost management tools and is deployed via a single Helm command. ScaleOps provides real-time, context-aware optimization for production Kubernetes environments without service disruption.
finops:
- has_sources: false
  method: generated
  name: ScaleOps Finops
  primary_unit: request
  service_category: API
  slug: scaleops-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/scaleops.png
json_schemas:
- name: ScaleOps Workload
  property_count: 10
  slug: scaleops-workload
json_structures:
- name: ScaleOps Workload Structure
  property_count: 0
  slug: scaleops-workload-structure
jsonld:
- class_count: 0
  name: Scaleops Context
  property_count: 17
  slug: scaleops-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.scaleops.com over HTTP.
  name: ScaleOps MCP Server
  slug: scaleops
modified: '2026-05-02'
name: ScaleOps
nav: Providers
network: true
overview: 'ScaleOps is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Amazon Web Services, Microsoft Azure, Cost Optimization, FinOps, and GCP.


  The ScaleOps catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ScaleOps'' developer surface includes documentation, GitHub presence, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: ScaleOps Plans Pricing
  plan_count: 3
  slug: scaleops-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 5
  name: ScaleOps Rate Limits
  slug: scaleops-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: ScaleOps — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: scaleops-jsonschema-spectral-rules
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 19.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.69
  coverage:
    artifact_dirs: 15
    catalog_earned: 53.8
    catalog_earned_first_party: 0.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 23.5
    contract_quality: 12.7
    developer_ergonomics: 12.8
    discoverability: 66.7
    operational_transparency: 11.9
  previous_composite: 18.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/scaleops/scaleops-2026-06-20T193510.png
security:
- kind: domain-security
  name: ScaleOps Domain Security
  slug: scaleops-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scaleops
tags:
- Amazon Web Services
- Microsoft Azure
- Cost Optimization
- FinOps
- GCP
- Helm
- Kubernetes
- Resource Management
website: https://scaleops.com/
---
