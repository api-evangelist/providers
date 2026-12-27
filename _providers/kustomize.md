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
- description: Kustomize is a Kubernetes-native configuration management tool that lets you customize untemplated YAML files for multiple purposes, leaving the original YAML intact and usable as-is, using a template
  name: Kustomize
  slug: kustomize
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/kustomize/plans/kustomize-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kustomize-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kustomize/rate-limits/kustomize-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kustomize-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kustomize/finops/kustomize-finops.yml
  title: ''
  type: FinOps
  url: finops/kustomize-finops.yml
- group: auth
  href: https://artifacts.apis.io/kustomize/security/kustomize-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kustomize-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kustomize.io/
- group: docs
  title: ''
  type: Documentation
  url: https://kubectl.docs.kubernetes.io/references/kustomize/
- group: start
  title: ''
  type: GettingStarted
  url: https://kubectl.docs.kubernetes.io/installation/kustomize/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kubernetes-sigs/kustomize
created: '2026-03-26'
description: Kustomize is a Kubernetes-native configuration management tool that lets you customize untemplated YAML files for multiple purposes, leaving the original YAML intact and usable as-is, using a template-free approach to configuration customization.
finops:
- has_sources: false
  method: generated
  name: Kustomize Finops
  primary_unit: request
  service_category: API
  slug: kustomize-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kustomize.png
layout: provider
modified: '2026-04-28'
name: Kustomize
nav: Providers
network: true
overview: 'Kustomize is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Configuration Management, Containers, Infrastructure as Code, Kubernetes, and YAML.


  Kustomize''s developer surface includes documentation, getting-started guide, and 6 more developer resources.'
plans:
- name: Kustomize Plans Pricing
  plan_count: 3
  slug: kustomize-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 5
  name: Kustomize Rate Limits
  slug: kustomize-rate-limits
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 12.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.62
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 10.6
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
screenshot: https://apis.io/screenshots/kustomize/kustomize-2026-06-20T184222.png
security:
- kind: domain-security
  name: Kustomize Domain Security
  slug: kustomize-domain-security
  summary_line: TLSv1.3 · HSTS
slug: kustomize
tags:
- Configuration Management
- Containers
- Infrastructure as Code
- Kubernetes
- YAML
website: https://kustomize.io/
---
