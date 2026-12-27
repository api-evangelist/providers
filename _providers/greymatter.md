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
api_count: 3
apis:
- description: The Greymatter Platform API provides programmatic access to configure and manage the Greymatter zero trust networking platform. It enables automation of service mesh deployment, zero trust policy enfo
  name: Greymatter Platform API
  slug: greymatter-platform-api
- description: The Greymatter Service Connectivity layer provides APIs for connecting services across all environments including on-premises, multi-cloud, and edge deployments. It delivers real-time traffic control,
  name: Greymatter Service Connectivity API
  slug: greymatter-service-connectivity-api
- description: The Greymatter Analytics layer provides observability APIs that unify telemetry, audit trails, and zero trust visibility across all meshes and environments. It integrates with SIEMs and APMs, supports
  name: Greymatter Analytics API
  slug: greymatter-analytics-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/greymatter/plans/greymatter-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/greymatter-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/greymatter/rate-limits/greymatter-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/greymatter-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/greymatter/finops/greymatter-finops.yml
  title: ''
  type: FinOps
  url: finops/greymatter-finops.yml
- group: auth
  href: https://artifacts.apis.io/greymatter/security/greymatter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/greymatter-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/greymatterio
- group: company
  title: ''
  type: Website
  url: https://greymatter.io/
- group: docs
  title: ''
  type: Documentation
  url: https://greymatter.io/documentation/
- group: operate
  title: ''
  type: Support
  url: https://greymatter.io/contact-support/
- group: company
  title: ''
  type: Blog
  url: https://greymatter.io/filtered/?_resource_type=blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://greymatter.io/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://greymatter.io/terms-of-use/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/greymatter-io
- group: other
  href: https://artifacts.apis.io/greymatter/privacy/greymatter-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/greymatter-privacy-policy.yml
created: '2026-03-16'
description: Greymatter is a Kubernetes-native, zero trust networking platform that delivers secure, agentic, and scalable service connectivity across multi-cloud, hybrid, and edge environments. It provides a unified platform with five integrated layers covering service connectivity, zero trust security, orchestration, observability analytics, and enterprise integration for distributed microservices architectures.
finops:
- has_sources: false
  method: generated
  name: Greymatter Finops
  primary_unit: request
  service_category: API
  slug: greymatter-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/greymatter.png
layout: provider
modified: '2026-04-28'
name: Greymatter
nav: Providers
network: true
overview: 'Greymatter is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Enterprise, Kubernetes, Networking, Service Mesh, and Zero Trust.


  Greymatter''s developer surface includes documentation, support, engineering blog, and 10 more developer resources.'
plans:
- name: Greymatter Plans Pricing
  plan_count: 3
  slug: greymatter-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 5
  name: Greymatter Rate Limits
  slug: greymatter-rate-limits
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 17.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.65
  coverage:
    artifact_dirs: 10
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 69.6
    operational_transparency: 11.9
  previous_composite: 16.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/greymatter/greymatter-2026-06-20T182404.png
security:
- kind: domain-security
  name: Greymatter Domain Security
  slug: greymatter-domain-security
  summary_line: TLSv1.3 · DMARC
slug: greymatter
tags:
- Enterprise
- Kubernetes
- Networking
- Service Mesh
- Zero Trust
website: https://greymatter.io/
---
