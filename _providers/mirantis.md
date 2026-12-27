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
    agent_skills: verified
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
  score: 3.8
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: Mirantis enterprise Kubernetes and container platform overview, indexing product, documentation, and developer resources.
  name: Mirantis
  slug: mirantis
- description: Mirantis Kubernetes Engine (MKE) is an enterprise container orchestration platform that delivers production-ready Kubernetes for hybrid and multi-cloud environments.
  name: Mirantis Kubernetes Engine
  slug: mke
- description: k0rdent is a composable Kubernetes management platform for centrally provisioning, observing, and securing fleets of clusters across clouds and edge.
  name: Mirantis K0rdent API
  slug: k0rdent
- description: k0s is a single-binary, lightweight, certified Kubernetes distribution that runs on any infrastructure from cloud to edge.
  name: k0s
  slug: k0s
- description: MOSK delivers OpenStack on top of Kubernetes for cloud and telco workloads.
  name: Mirantis OpenStack for Kubernetes
  slug: mosk
- description: Lens is a Kubernetes IDE for managing, observing, and troubleshooting clusters.
  name: Lens Desktop
  slug: lens
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/mirantis/plans/mirantis-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mirantis-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mirantis/rate-limits/mirantis-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mirantis-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mirantis/finops/mirantis-finops.yml
  title: ''
  type: FinOps
  url: finops/mirantis-finops.yml
- group: auth
  href: https://artifacts.apis.io/mirantis/security/mirantis-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mirantis-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mirantis/security/mirantis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mirantis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mirantis.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mirantis.com/
- group: company
  title: ''
  type: Blog
  url: https://www.mirantis.com/blog/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Mirantis
- group: operate
  title: ''
  type: Support
  url: https://www.mirantis.com/support/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mirantis.com/contact/
- group: company
  title: ''
  type: Careers
  url: https://www.mirantis.com/company/careers/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/MirantisIT
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mirantis
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/mirantisinc
- group: build
  title: ''
  type: Integrations
  url: https://www.mirantis.com/partners/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mirantis/prism
created: '2026-03-26'
description: Mirantis provides enterprise Kubernetes and container platform solutions for multi-cloud, hybrid-cloud, and edge deployments. Its product line includes Mirantis Kubernetes Engine (MKE), k0rdent Enterprise, Mirantis OpenStack for Kubernetes (MOSK), Mirantis Container Runtime, Mirantis Secure Registry, Lens Desktop, and the open source k0s Kubernetes distribution and k0smotron orchestrator.
finops:
- has_sources: false
  method: generated
  name: Mirantis Finops
  primary_unit: request
  service_category: API
  slug: mirantis-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mirantis.png
layout: provider
modified: '2026-04-28'
name: Mirantis
nav: Providers
network: true
overview: 'Mirantis is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Kubernetes, Containers, Cloud, DevOps, and OpenStack.


  Mirantis'' developer surface includes documentation, engineering blog, GitHub presence, support, pricing, YouTube channel, and 11 more developer resources.'
plans:
- name: Mirantis Plans Pricing
  plan_count: 3
  slug: mirantis-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 5
  name: Mirantis Rate Limits
  slug: mirantis-rate-limits
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 16.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.52
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 80.4
    operational_transparency: 21.4
  previous_composite: 16.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mirantis/mirantis-2026-06-20T185609.png
security:
- kind: domain-security
  name: Mirantis Domain Security
  slug: mirantis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mirantis Vulnerability Disclosure
  slug: mirantis-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mirantis
tags:
- Kubernetes
- Containers
- Cloud
- DevOps
- OpenStack
website: https://www.mirantis.com/
---
