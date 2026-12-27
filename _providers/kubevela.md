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
api_count: 1
apis:
- description: KubeVela uses Kubernetes CRDs to define applications using the Open Application Model. The Application resource combines components (workload definitions), traits (operational capabilities like scalin
  name: KubeVela Application API
  slug: kubevela-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/kubevela/plans/kubevela-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kubevela-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kubevela/rate-limits/kubevela-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kubevela-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kubevela/finops/kubevela-finops.yml
  title: ''
  type: FinOps
  url: finops/kubevela-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.kubevela.io/
- group: auth
  href: https://artifacts.apis.io/kubevela/security/kubevela-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kubevela-domain-security.yml
- group: docs
  title: KubeVela Documentation
  type: Documentation
  url: https://kubevela.io/docs/
- group: build
  title: KubeVela GitHub
  type: GitHubOrg
  url: https://github.com/kubevela/kubevela
- group: company
  title: ''
  type: Blog
  url: https://kubevela.io/blog/rss.xml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kubevela/skills
created: '2026-03-16'
description: KubeVela is a CNCF incubating application delivery and management platform that makes deploying and operating applications across hybrid and multi-cloud environments easier. Built on the Open Application Model (OAM), it provides a higher-level abstraction for defining applications with components, traits, and policies. KubeVela supports workflow-based delivery pipelines and multi-cluster deployment.
finops:
- has_sources: false
  method: generated
  name: KubeVela Finops
  primary_unit: request
  service_category: API
  slug: kubevela-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kubevela.png
layout: provider
modified: '2026-04-28'
name: KubeVela
nav: Providers
network: true
overview: 'KubeVela is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Application Delivery, Cloud-Native, Incubating, Kubernetes, and Multi-Cloud.


  KubeVela''s developer surface includes documentation, engineering blog, and 7 more developer resources.'
plans:
- name: KubeVela Plans Pricing
  plan_count: 3
  slug: kubevela-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: KubeVela Rate Limits
  slug: kubevela-rate-limits
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 12.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.57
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
    developer_ergonomics: 17.9
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 10.6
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
screenshot: https://apis.io/screenshots/kubevela/kubevela-2026-06-20T184209.png
security:
- kind: domain-security
  name: KubeVela Domain Security
  slug: kubevela-domain-security
  summary_line: TLSv1.3
slug: kubevela
tags:
- Application Delivery
- Cloud-Native
- Incubating
- Kubernetes
- Multi-Cloud
- OAM
website: https://www.kubevela.io/
---
