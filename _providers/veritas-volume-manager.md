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
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.8
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: RESTful API for managing storage volumes, disk groups, and storage operations.
  name: Veritas Volume Manager REST API
  slug: veritas-volume-manager-rest-api
- description: Command-line interface and scripting API for Veritas Volume Manager operations.
  name: VxVM Command Line API
  slug: vxvm-command-line-api
- description: Comprehensive API for Veritas Storage Foundation including volume management.
  name: Storage Foundation API
  slug: storage-foundation-api
- description: 'REST API for InfoScale storage configuration and management operations including volume, disk group, and cluster management. The REST server is configured on cluster nodes and supports operations for '
  name: Veritas InfoScale REST API
  slug: veritas-infoscale-rest-api
- description: REST API support for InfoScale 9.0 providing storage configuration and management operations, including HA configuration for the REST server and expanded supported operations for enterprise storage ma
  name: Veritas InfoScale 9.0 REST API
  slug: veritas-infoscale-90-rest-api
- description: HTTPS-based Web Services API for Veritas InfoScale Operations Manager (VIOM) providing the ability to query discovered data, manage user-defined attributes, and perform operations on InfoScale objects
  name: InfoScale Operations Manager Web Services API
  slug: infoscale-operations-manager-web-services-api
- description: API for administering and monitoring InfoScale in Kubernetes and OpenShift container environments. Provides CSI driver integration for persistent storage, volume snapshots, and storage class managemen
  name: InfoScale for Kubernetes API
  slug: infoscale-for-kubernetes-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/veritas-volume-manager/plans/veritas-volume-manager-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/veritas-volume-manager-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/veritas-volume-manager/rate-limits/veritas-volume-manager-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/veritas-volume-manager-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/veritas-volume-manager/finops/veritas-volume-manager-finops.yml
  title: ''
  type: FinOps
  url: finops/veritas-volume-manager-finops.yml
- group: company
  title: ''
  type: Website
  url: https://veritas.com
- group: auth
  href: https://artifacts.apis.io/veritas-volume-manager/security/veritas-volume-manager-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/veritas-volume-manager-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/veritas-volume-manager/security/veritas-volume-manager-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/veritas-volume-manager-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://my.veritas.com
- group: start
  title: ''
  type: GettingStarted
  url: https://www.veritas.com/support/en_US/article.GETSTART100
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.veritas.com/about/legal/license-agreements
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.veritas.com/about/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.veritas.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.veritas.com/support/en_US/article.CHANGELOG
- group: company
  title: ''
  type: Blog
  url: https://www.veritas.com/blogs
- group: operate
  title: ''
  type: Support
  url: https://www.veritas.com/support/en_US/dpp.InfoScaleStorageFoundation
- group: other
  title: ''
  type: Features
  url: https://www.veritas.com/availability/infoscale
- group: other
  title: ''
  type: UseCases
  url: https://www.veritas.com/availability/infoscale
- group: build
  title: ''
  type: Integrations
  url: https://www.veritas.com/availability/infoscale
created: '2024-01-01'
description: APIs for managing storage volumes, disk groups, and file systems using Veritas Volume Manager (VVM).
finops:
- has_sources: false
  method: generated
  name: Veritas Volume Manager Finops
  primary_unit: request
  service_category: API
  slug: veritas-volume-manager-finops
  template: true
layout: provider
modified: '2026-09-16'
name: Veritas Volume Manager
nav: Providers
network: true
overview: 'Veritas Volume Manager is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including REST API, and 6 more. Tagged areas include Disaster Recovery, Enterprise Storage, Filesystem, Storage, and Volume Management.


  Veritas Volume Manager''s developer surface includes developer portal, getting-started guide, changelog, engineering blog, support, and 12 more developer resources.'
plans:
- name: Veritas Volume Manager Plans Pricing
  plan_count: 3
  slug: veritas-volume-manager-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 5
  name: Veritas Volume Manager Rate Limits
  slug: veritas-volume-manager-rate-limits
score:
  band: thin
  composite: 37.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    base: 36.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.95
  coverage:
    artifact_dirs: 7
    catalog_earned: 34.0
    catalog_earned_first_party: 0.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 36.3
    developer_ergonomics: 62.8
    discoverability: 50.0
    operational_transparency: 38.1
  previous_composite: 37.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/veritas-volume-manager/veritas-volume-manager-2026-06-20T200935.png
security:
- kind: domain-security
  name: Veritas Volume Manager Domain Security
  slug: veritas-volume-manager-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Veritas Volume Manager Vulnerability Disclosure
  slug: veritas-volume-manager-vulnerability-disclosure
  summary_line: no policy recorded
slug: veritas-volume-manager
tags:
- Disaster Recovery
- Enterprise Storage
- Filesystem
- Storage
- Volume Management
website: https://veritas.com
---
