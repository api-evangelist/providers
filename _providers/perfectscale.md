---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 19.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: PerfectScale Agentic Access
  operation_count: 6
  slug: perfectscale-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.app.perfectscale.io/public/v1
  baseurl_source: declared
  description: Authentication and access tokens
  name: PerfectScale Authentication API
  slug: perfectscale-authentication-api
- baseURL: https://api.app.perfectscale.io/public/v1
  baseurl_source: declared
  description: Automation audit logs
  name: PerfectScale Automation API
  slug: perfectscale-automation-api
- baseURL: https://api.app.perfectscale.io/public/v1
  baseurl_source: declared
  description: Kubernetes cluster operations
  name: PerfectScale Clusters API
  slug: perfectscale-clusters-api
- baseURL: https://api.app.perfectscale.io/public/v1
  baseurl_source: declared
  description: Workload metrics and analysis
  name: PerfectScale Workloads API
  slug: perfectscale-workloads-api
artifact_total: 16
collections:
- collection_type: open
  name: PerfectScale Public Authentication API
  slug: open-perfectscale-authentication-api
- collection_type: open
  name: PerfectScale Public Authentication Automation API
  slug: open-perfectscale-automation-api
- collection_type: open
  name: PerfectScale Public Authentication Clusters API
  slug: open-perfectscale-clusters-api
- collection_type: open
  name: PerfectScale Public API
  slug: open-perfectscale-perfectscale
- collection_type: open
  name: PerfectScale Public Authentication Workloads API
  slug: open-perfectscale-workloads-api
common:
- group: commercial
  href: https://artifacts.apis.io/perfectscale/plans/perfectscale-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/perfectscale-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/perfectscale/rate-limits/perfectscale-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/perfectscale-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/perfectscale/finops/perfectscale-finops.yml
  title: ''
  type: FinOps
  url: finops/perfectscale-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.perfectscale.io/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.perfectscale.io/blog/feed.xml
- group: other
  href: https://artifacts.apis.io/perfectscale/capabilities/perfectscale-capability-edges.yml
  title: PerfectScale Business Capability Map
  type: CapabilityMap
  url: capabilities/perfectscale-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/perfectscale/agentic-access/perfectscale-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/perfectscale-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/perfectscale/security/perfectscale-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perfectscale-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/perfectscale/authentication/perfectscale-authentication.yml
  title: ''
  type: Authentication
  url: authentication/perfectscale-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/perfectscale-io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/perfectscale
- group: company
  title: ''
  type: Website
  url: https://www.perfectscale.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.perfectscale.io/
- group: build
  title: ''
  type: Integrations
  url: https://www.perfectscale.io/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.perfectscale.io/llms.txt
created: '2026-03-27'
description: PerfectScale is a Kubernetes cost optimization platform providing autonomous scaling and resource rightsizing.
finops:
- has_sources: false
  method: generated
  name: PerfectScale Finops
  primary_unit: request
  service_category: API
  slug: perfectscale-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/perfectscale.png
layout: provider
modified: '2026-10-06'
name: PerfectScale
nav: Providers
network: true
overview: 'PerfectScale publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Authentication API, Automation API, Clusters API, and 1 more. Tagged areas include FinOps, Kubernetes, and Cost Optimization.


  The PerfectScale catalog on APIs.io includes 1 Spectral governance ruleset.


  PerfectScale''s developer surface includes engineering blog, authentication, documentation, and 12 more developer resources.'
plans:
- name: PerfectScale Plans Pricing
  plan_count: 3
  slug: perfectscale-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 5
  name: PerfectScale Rate Limits
  slug: perfectscale-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: PerfectScale API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: perfectscale-rules
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.43
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.5
    catalog_earned_first_party: 0.0
    catalog_gap: 77.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 57.0
    developer_ergonomics: 34.9
    discoverability: 55.4
    operational_transparency: 11.9
  previous_composite: 29.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/perfectscale/perfectscale-2026-06-20T191600.png
security:
- kind: authentication
  name: PerfectScale Authentication
  slug: perfectscale-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PerfectScale Domain Security
  slug: perfectscale-domain-security
  summary_line: TLSv1.3 · DMARC
slug: perfectscale
tags:
- FinOps
- Kubernetes
- Cost Optimization
website: https://www.perfectscale.io/
---
