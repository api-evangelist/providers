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
- description: Metal3 extends Kubernetes with the BareMetalHost custom resource for managing physical servers. The API supports hardware inventory discovery, firmware configuration, BIOS settings, RAID configuration
  name: Metal3 BareMetalHost API
  slug: metal3-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/metal3-io/plans/metal3-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/metal3-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/metal3-io/rate-limits/metal3-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/metal3-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/metal3-io/finops/metal3-io-finops.yml
  title: ''
  type: FinOps
  url: finops/metal3-io-finops.yml
- group: company
  title: ''
  type: Website
  url: https://metal3.io/
- group: auth
  href: https://artifacts.apis.io/metal3-io/security/metal3-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metal3-io-domain-security.yml
- group: docs
  title: Metal3 Documentation
  type: Documentation
  url: https://metal3.io/documentation.html
- group: build
  title: Metal3 GitHub
  type: GitHubOrg
  url: https://github.com/metal3-io
- group: company
  title: ''
  type: Blog
  url: https://metal3.io/feed.xml
created: '2026-03-16'
description: Metal3 (Metal Kubed) is a CNCF incubating project that provides bare metal host provisioning for Kubernetes. It leverages Ironic for hardware management and integrates with the Cluster API to enable Kubernetes-native lifecycle management of bare metal infrastructure. Metal3 automates server discovery, inspection, provisioning, and deprovisioning using Kubernetes custom resources.
finops:
- has_sources: false
  method: generated
  name: Metal3 Finops
  primary_unit: request
  service_category: API
  slug: metal3-io-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/metal3-io.png
layout: provider
modified: '2026-04-28'
name: Metal3
nav: Providers
network: true
overview: 'Metal3 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Bare Metal, Cloud-Native, Incubating, Infrastructure, and Kubernetes.


  Metal3''s developer surface includes documentation, engineering blog, and 6 more developer resources.'
plans:
- name: Metal3 Plans Pricing
  plan_count: 3
  slug: metal3-io-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 5
  name: Metal3 Rate Limits
  slug: metal3-io-rate-limits
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 10.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.59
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
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 8.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/metal3-io/metal3-io-2026-06-20T185242.png
security:
- kind: domain-security
  name: Metal3 Domain Security
  slug: metal3-io-domain-security
  summary_line: TLSv1.3
slug: metal3-io
tags:
- Bare Metal
- Cloud-Native
- Incubating
- Infrastructure
- Kubernetes
- Provisioning
website: https://metal3.io/
---
