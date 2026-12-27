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
api_count: 2
apis:
- description: OLM extends Kubernetes with CRDs for operator lifecycle management including ClusterServiceVersion for describing operator capabilities and requirements, Subscription for tracking update channels, Ins
  name: Operator Lifecycle Manager API
  slug: olm-api
- description: The Operator SDK provides tools for building Kubernetes operators. It includes scaffolding commands, code generation for CRD types and controllers, integration testing harness, scorecard for validatin
  name: Operator SDK
  slug: operator-sdk
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/operator-framework/plans/operator-framework-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/operator-framework-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/operator-framework/rate-limits/operator-framework-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/operator-framework-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/operator-framework/finops/operator-framework-finops.yml
  title: ''
  type: FinOps
  url: finops/operator-framework-finops.yml
- group: company
  title: ''
  type: Website
  url: https://operatorframework.io
- group: auth
  href: https://artifacts.apis.io/operator-framework/security/operator-framework-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/operator-framework-domain-security.yml
- group: docs
  title: Operator Framework Documentation
  type: Documentation
  url: https://operatorframework.io/
- group: build
  title: Operator Framework GitHub
  type: GitHubOrg
  url: https://github.com/operator-framework
created: '2026-03-16'
description: The Operator Framework is a CNCF incubating toolkit for building and managing Kubernetes Operators. It includes the Operator SDK for scaffolding and building operators using Go, Ansible, or Helm, the Operator Lifecycle Manager (OLM) for installing and managing operators on clusters, and OperatorHub for discovering and sharing operators. The framework codifies operational knowledge into software.
finops:
- has_sources: false
  method: generated
  name: Operator Framework Finops
  primary_unit: request
  service_category: API
  slug: operator-framework-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/operator-framework.png
layout: provider
modified: '2026-09-16'
name: Operator Framework
nav: Providers
network: true
overview: 'Operator Framework is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Automation, Cloud-Native, Incubating, Kubernetes, and Lifecycle Management.


  Operator Framework''s developer surface includes documentation and 6 more developer resources.'
plans:
- name: Operator Framework Plans Pricing
  plan_count: 3
  slug: operator-framework-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 5
  name: Operator Framework Rate Limits
  slug: operator-framework-rate-limits
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 10.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.3
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 8.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/operator-framework/operator-framework-2026-06-20T191058.png
security:
- kind: domain-security
  name: Operator Framework Domain Security
  slug: operator-framework-domain-security
  summary_line: TLSv1.3 · HSTS
slug: operator-framework
tags:
- Automation
- Cloud-Native
- Incubating
- Kubernetes
- Lifecycle Management
- Operator
website: https://operatorframework.io
---
