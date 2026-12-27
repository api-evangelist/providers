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
- description: ServiceNow Flow Designer is an enterprise workflow automation tool for building automated processes within the ServiceNow platform.
  name: ServiceNow Flow Designer
  slug: servicenow-flow-designer
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/servicenow-flow-designer/plans/servicenow-flow-designer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/servicenow-flow-designer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/servicenow-flow-designer/rate-limits/servicenow-flow-designer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/servicenow-flow-designer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/servicenow-flow-designer/finops/servicenow-flow-designer-finops.yml
  title: ''
  type: FinOps
  url: finops/servicenow-flow-designer-finops.yml
- group: auth
  href: https://artifacts.apis.io/servicenow-flow-designer/security/servicenow-flow-designer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/servicenow-flow-designer-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ServiceNow
- group: company
  title: ''
  type: Website
  url: https://www.servicenow.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.servicenow.com/bundle/flow-designer
created: 2026-03-27
description: ServiceNow Flow Designer is an enterprise workflow automation tool for building automated processes within the ServiceNow platform.
finops:
- has_sources: false
  method: generated
  name: ServiceNow Flow Designer Finops
  primary_unit: request
  service_category: API
  slug: servicenow-flow-designer-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/servicenow-flow-designer.png
layout: provider
modified: '2026-03-27'
name: ServiceNow Flow Designer
nav: Providers
network: true
overview: 'ServiceNow Flow Designer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Enterprise and Workflow Automation.


  ServiceNow Flow Designer''s developer surface includes documentation and 6 more developer resources.'
plans:
- name: ServiceNow Flow Designer Plans Pricing
  plan_count: 3
  slug: servicenow-flow-designer-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 5
  name: ServiceNow Flow Designer Rate Limits
  slug: servicenow-flow-designer-rate-limits
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 6.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.15
  coverage:
    artifact_dirs: 6
    catalog_earned: 28.0
    catalog_earned_first_party: 0.0
    catalog_gap: 87.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 11.9
  previous_composite: 5.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/servicenow-flow-designer/servicenow-flow-designer-2026-06-20T193733.png
security:
- kind: domain-security
  name: ServiceNow Flow Designer Domain Security
  slug: servicenow-flow-designer-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: servicenow-flow-designer
tags:
- Enterprise
- Workflow Automation
website: https://www.servicenow.com
---
