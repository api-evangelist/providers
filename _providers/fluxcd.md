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
- description: Flux is a set of continuous and progressive delivery solutions for Kubernetes that are open and extensible, enabling GitOps-based automation for keeping Kubernetes clusters in sync with sources of con
  name: Flux CD
  slug: fluxcd
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/fluxcd/plans/fluxcd-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fluxcd-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fluxcd/rate-limits/fluxcd-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fluxcd-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fluxcd/finops/fluxcd-finops.yml
  title: ''
  type: FinOps
  url: finops/fluxcd-finops.yml
- group: auth
  href: https://artifacts.apis.io/fluxcd/security/fluxcd-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fluxcd-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fluxcd/security/fluxcd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fluxcd-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fluxcd.io/
- group: docs
  title: ''
  type: Documentation
  url: https://fluxcd.io/flux/
- group: start
  title: ''
  type: GettingStarted
  url: https://fluxcd.io/flux/get-started/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fluxcd
- group: company
  title: ''
  type: Blog
  url: https://fluxcd.io/blog/
- group: build
  title: ''
  type: Integrations
  url: https://fluxcd.io/ecosystem/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fluxcd/agent-skills
created: '2026-03-26'
description: Flux is a set of continuous and progressive delivery solutions for Kubernetes that are open and extensible, enabling GitOps-based automation for keeping Kubernetes clusters in sync with sources of configuration like Git repositories.
finops:
- has_sources: false
  method: generated
  name: Flux CD Finops
  primary_unit: request
  service_category: API
  slug: fluxcd-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fluxcd.png
layout: provider
modified: '2026-05-19'
name: Flux CD
nav: Providers
network: true
overview: 'Flux CD is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Containers, Continuous Delivery, Deployment, GitOps, and Kubernetes.


  Flux CD''s developer surface includes documentation, getting-started guide, engineering blog, and 9 more developer resources.'
plans:
- name: Flux CD Plans Pricing
  plan_count: 3
  slug: fluxcd-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 5
  name: Flux CD Rate Limits
  slug: fluxcd-rate-limits
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 15.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.24
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 29.5
    discoverability: 57.1
    operational_transparency: 21.4
  previous_composite: 15.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fluxcd/fluxcd-2026-06-20T181348.png
security:
- kind: domain-security
  name: Flux CD Domain Security
  slug: fluxcd-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Flux CD Vulnerability Disclosure
  slug: fluxcd-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 5
skills:
- name: commit-assisted-by
  slug: commit-assisted-by
- name: flux-controller-patch-releases
  slug: flux-controller-patch-releases
- name: gitops-cluster-debug
  slug: gitops-cluster-debug
- name: gitops-knowledge
  slug: gitops-knowledge
- name: gitops-repo-audit
  slug: gitops-repo-audit
slug: fluxcd
tags:
- Containers
- Continuous Delivery
- Deployment
- GitOps
- Kubernetes
- Cloud-Native
- CNCF
- Graduated
website: https://fluxcd.io/
---
