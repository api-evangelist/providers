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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: OpenCost Agentic Access
  operation_count: 5
  slug: opencost-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: http://localhost:9003
  baseurl_source: declared
  description: The Allocation API from OpenCost — 1 operation(s) for allocation.
  name: OpenCost Allocation API
  slug: opencost-allocation-api
- baseURL: http://localhost:9003
  baseurl_source: declared
  description: The Assets API from OpenCost — 1 operation(s) for assets.
  name: OpenCost Assets API
  slug: opencost-assets-api
- baseURL: http://localhost:9003
  baseurl_source: declared
  description: The CloudCost API from OpenCost — 1 operation(s) for cloudcost.
  name: OpenCost CloudCost API
  slug: opencost-cloudcost-api
- baseURL: http://localhost:9003
  baseurl_source: declared
  description: The CustomCost API from OpenCost — 2 operation(s) for customcost.
  name: OpenCost CustomCost API
  slug: opencost-customcost-api
artifact_total: 19
collections:
- collection_type: open
  name: OpenCost Allocation API
  slug: open-opencost-allocation-api
- collection_type: open
  name: OpenCost Allocation Assets API
  slug: open-opencost-assets-api
- collection_type: open
  name: OpenCost Allocation CloudCost API
  slug: open-opencost-cloudcost-api
- collection_type: open
  name: OpenCost Allocation CustomCost API
  slug: open-opencost-customcost-api
- collection_type: open
  name: OpenCost API
  slug: open-opencost
common:
- group: commercial
  href: https://artifacts.apis.io/opencost/plans/opencost-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opencost-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/opencost/rate-limits/opencost-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/opencost-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/opencost/finops/opencost-finops.yml
  title: ''
  type: FinOps
  url: finops/opencost-finops.yml
- group: other
  href: https://artifacts.apis.io/opencost/capabilities/opencost-capability-edges.yml
  title: OpenCost Business Capability Map
  type: CapabilityMap
  url: capabilities/opencost-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/opencost/agentic-access/opencost-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/opencost-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/opencost/security/opencost-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opencost-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/opencost
- group: company
  title: ''
  type: Website
  url: https://opencost.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.opencost.io/docs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/opencost/opencost
- group: company
  title: ''
  type: Blog
  url: https://opencost.io/blog/rss.xml
created: '2025-01-01'
description: An open source CNCF specification and reference implementation for real-time cost monitoring of Kubernetes infrastructure and cloud spending, enabling teams to measure, allocate, and optimize cloud costs across workloads.
finops:
- has_sources: false
  method: generated
  name: OpenCost Finops
  primary_unit: request
  service_category: API
  slug: opencost-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/opencost.png
json_schemas:
- name: OpenCost Allocation
  property_count: 13
  slug: opencost-allocation
- name: OpenCost Asset
  property_count: 6
  slug: opencost-asset
- name: OpenCost CloudCost
  property_count: 1
  slug: opencost-cloudcost
jsonld:
- class_count: 0
  name: Opencost Context
  property_count: 3
  slug: opencost-context
layout: provider
modified: '2026-05-19'
name: OpenCost
nav: Providers
network: true
overview: 'OpenCost publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Allocation API, Assets API, CloudCost API, and 1 more. Tagged areas include Cloud Cost Management, CNCF, FinOps, Kubernetes, and Observability.


  The OpenCost catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OpenCost''s developer surface includes documentation, engineering blog, and 9 more developer resources.'
plans:
- name: OpenCost Plans Pricing
  plan_count: 3
  slug: opencost-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 5
  name: OpenCost Rate Limits
  slug: opencost-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: OpenCost — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: opencost-jsonschema-spectral-rules
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 25.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.47
  coverage:
    artifact_dirs: 17
    catalog_earned: 55.3
    catalog_earned_first_party: 0.0
    catalog_gap: 59.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 55.4
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 24.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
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
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/opencost/opencost-2026-06-20T190924.png
security:
- kind: domain-security
  name: OpenCost Domain Security
  slug: opencost-domain-security
  summary_line: TLSv1.3 · HSTS
slug: opencost
tags:
- Cloud Cost Management
- CNCF
- FinOps
- Kubernetes
- Observability
website: https://opencost.io/
---
