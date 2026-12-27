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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Kubecost Agentic Access
  operation_count: 18
  slug: kubecost-agentic-access
  summary_line: 18 operations · 3 acting
api_count: 6
apis:
- baseURL_template: http://{kubecost-address}
  baseurl_source: spec_template
  description: The Model API from Kubecost — 15 operation(s) for model.
  name: Kubecost Model API
  slug: kubecost-model-api
artifact_total: 30
collections:
- collection_type: open
  name: Kubecost Allocation API
  slug: open-kubecost-allocation
- collection_type: open
  name: Kubecost Assets API
  slug: open-kubecost-assets
- collection_type: open
  name: Kubecost Budget API
  slug: open-kubecost-budget
- collection_type: open
  name: Kubecost Cloud Cost API
  slug: open-kubecost-cloud-cost
- collection_type: open
  name: Kubecost Forecast API
  slug: open-kubecost-forecast
- collection_type: open
  name: Kubecost Allocation Model API
  slug: open-kubecost-model-api
- collection_type: open
  name: Kubecost Savings API
  slug: open-kubecost-savings
common:
- group: commercial
  href: https://artifacts.apis.io/kubecost/plans/kubecost-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kubecost-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kubecost/rate-limits/kubecost-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kubecost-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kubecost/finops/kubecost-finops.yml
  title: ''
  type: FinOps
  url: finops/kubecost-finops.yml
- group: company
  title: ''
  type: Website
  url: https://kubecost.com
- group: other
  href: https://artifacts.apis.io/kubecost/capabilities/kubecost-capability-edges.yml
  title: Kubecost Business Capability Map
  type: CapabilityMap
  url: capabilities/kubecost-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kubecost/agentic-access/kubecost-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kubecost-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kubecost/security/kubecost-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kubecost-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kubecost
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kubecost
created: '2024-11-13'
description: Kubecost provides real-time cost monitoring and management for Kubernetes environments. Its APIs enable programmatic access to cost allocation data, asset costs, cloud provider spend, budget governance, cost forecasting, and savings recommendations for optimizing Kubernetes and cloud infrastructure spending.
finops:
- has_sources: true
  method: generated
  name: Kubecost Finops
  primary_unit: ''
  service_category: Cloud Cost Management
  slug: kubecost-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kubecost.png
json_schemas:
- name: Kubecost Allocation
  property_count: 37
  slug: allocation
- name: Kubecost Asset
  property_count: 8
  slug: asset
- name: Kubecost Budget Action
  property_count: 3
  slug: budget-action
- name: Kubecost Budget
  property_count: 10
  slug: budget
- name: Kubecost Cloud Cost
  property_count: 10
  slug: cloud-cost
- name: Kubecost Forecast
  property_count: 3
  slug: forecast
- name: Allocation
  property_count: 37
  slug: kubecost-allocation
- name: Asset
  property_count: 8
  slug: kubecost-asset
- name: Budget
  property_count: 10
  slug: kubecost-budget
- name: BudgetAction
  property_count: 3
  slug: kubecost-budgetaction
- name: BudgetInput
  property_count: 6
  slug: kubecost-budgetinput
- name: ClusterSizingRecommendation
  property_count: 8
  slug: kubecost-clustersizingrecommendation
- name: RequestSizingRecommendation
  property_count: 10
  slug: kubecost-requestsizingrecommendation
- name: Kubecost Savings Recommendation
  property_count: 16
  slug: savings-recommendation
json_structures:
- name: Kubecost Structure
  property_count: 0
  slug: kubecost-structure
jsonld:
- class_count: 0
  name: Kubecost Context
  property_count: 7
  slug: kubecost-context
layout: provider
modified: '2026-09-16'
name: Kubecost
nav: Providers
network: true
overview: 'Kubecost publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 1 API: Model API. Tagged areas include Cloud Cost, Cost Monitoring, Kubernetes, Optimization, and Spending.


  The Kubecost catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
plans:
- name: Kubecost Plans Pricing
  plan_count: 3
  slug: kubecost-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 2
  name: Kubecost Rate Limits
  slug: kubecost-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Kubecost — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: kubecost-jsonschema-spectral-rules
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.06
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.3
    catalog_earned_first_party: 0.0
    catalog_gap: 57.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 61.5
    developer_ergonomics: 9.3
    discoverability: 62.5
    operational_transparency: 9.5
  previous_composite: 25.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kubecost/kubecost-2026-06-20T184207.png
security:
- kind: domain-security
  name: Kubecost Domain Security
  slug: kubecost-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kubecost
tags:
- Cloud Cost
- Cost Monitoring
- Kubernetes
- Optimization
- Spending
website: https://kubecost.com
---
