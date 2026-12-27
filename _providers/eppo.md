---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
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
- acting_count: 7
  human_in_the_loop: 0
  name: Eppo Agentic Access
  operation_count: 13
  slug: eppo-agentic-access
  summary_line: 13 operations · 7 acting
api_count: 1
apis:
- description: Eppo Cloud REST API provides programmatic access to feature flags, experiments, allocations, metrics, and assignments configuration.
  name: Eppo Cloud REST API
  slug: eppo-cloud-api
- baseURL: https://eppo.cloud/api
  baseurl_source: declared
  description: The Allocations API from Eppo — 1 operation(s) for allocations.
  name: Eppo Allocations API
  slug: eppo-allocations-api
- baseURL: https://eppo.cloud/api
  baseurl_source: declared
  description: The Assignments API from Eppo — 1 operation(s) for assignments.
  name: Eppo Assignments API
  slug: eppo-assignments-api
- baseURL: https://eppo.cloud/api
  baseurl_source: declared
  description: The Experiments API from Eppo — 2 operation(s) for experiments.
  name: Eppo Experiments API
  slug: eppo-experiments-api
- baseURL: https://eppo.cloud/api
  baseurl_source: declared
  description: The Flags API from Eppo — 2 operation(s) for flags.
  name: Eppo Flags API
  slug: eppo-flags-api
- baseURL: https://eppo.cloud/api
  baseurl_source: declared
  description: The Metrics API from Eppo — 1 operation(s) for metrics.
  name: Eppo Metrics API
  slug: eppo-metrics-api
artifact_total: 20
collections:
- collection_type: open
  name: Eppo Cloud REST Allocations API
  slug: open-eppo-allocations-api
- collection_type: open
  name: Eppo Cloud REST Allocations Assignments API
  slug: open-eppo-assignments-api
- collection_type: open
  name: Eppo Cloud REST Allocations Experiments API
  slug: open-eppo-experiments-api
- collection_type: open
  name: Eppo Cloud REST Allocations Flags API
  slug: open-eppo-flags-api
- collection_type: open
  name: Eppo Cloud REST Allocations Metrics API
  slug: open-eppo-metrics-api
- collection_type: open
  name: Eppo Cloud REST API
  slug: open-eppo
common:
- group: other
  href: https://artifacts.apis.io/eppo/capabilities/eppo-capability-edges.yml
  title: Eppo Business Capability Map
  type: CapabilityMap
  url: capabilities/eppo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/eppo/agentic-access/eppo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eppo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/eppo/security/eppo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/eppo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/eppo/security/eppo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eppo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/eppo/authentication/eppo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eppo-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/eppo-exp
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/geteppo
- group: company
  title: ''
  type: Website
  url: https://www.geteppo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://eppo.cloud/api/docs
- group: commercial
  href: https://artifacts.apis.io/eppo/plans/eppo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eppo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/eppo/rate-limits/eppo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/eppo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/eppo/finops/eppo-finops.yml
  title: ''
  type: FinOps
  url: finops/eppo-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.geteppo.com/blog
created: '2026-05-08'
description: Eppo is a next-generation feature flagging and experimentation platform built for warehouse-native analytics and rigorous experimentation.
finops:
- has_sources: true
  method: generated
  name: Eppo Finops
  primary_unit: ''
  service_category: A/B Testing
  slug: eppo-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/eppo.png
layout: provider
modified: '2026-05-08'
name: Eppo
nav: Providers
network: true
overview: 'Eppo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Allocations API, Assignments API, Experiments API, and 3 more. Tagged areas include Experimentation, Feature Flags, A/B Testing, Analytics, and Statistics.


  The Eppo catalog on APIs.io includes 1 Spectral governance ruleset.


  Eppo''s developer surface includes authentication, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Eppo Plans Pricing
  plan_count: 1
  slug: eppo-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 1
  name: Eppo Rate Limits
  slug: eppo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Eppo API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: eppo-rules
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.89
  coverage:
    artifact_dirs: 17
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 54.1
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 19.0
  previous_composite: 28.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/eppo/eppo-2026-06-20T180759.png
security:
- kind: authentication
  name: Eppo Authentication
  slug: eppo-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Eppo Domain Security
  slug: eppo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Eppo Vulnerability Disclosure
  slug: eppo-vulnerability-disclosure
  summary_line: no policy recorded
slug: eppo
tags:
- Experimentation
- Feature Flags
- A/B Testing
- Analytics
- Statistics
website: https://www.geteppo.com/
---
