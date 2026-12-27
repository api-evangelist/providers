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
  - '{''url'': ''https://www.stormforge.io/'', ''status'': 301, ''note'': ''declared website redirects to https://www.cloudbolt.io/stormforge-by-cloudbolt/ — a different registrable domain (stormforge.io -> cloudbolt.io), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- description: 'StormForge Optimize Live is a Kubernetes resource rightsizing product that uses machine learning to automatically generate CPU and memory recommendations for container workloads. An agent deployed to '
  name: StormForge Optimize Live
  slug: optimize-live
- description: Command-line interface for interacting with the StormForge platform to manage clusters, workloads, and optimization recommendations. Supports authentication, resource inspection, recommendation genera
  name: StormForge CLI
  slug: stormforge-cli
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/stormforge/plans/stormforge-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stormforge-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/stormforge/rate-limits/stormforge-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stormforge-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/stormforge/security/stormforge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stormforge-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stormforge
- group: company
  title: ''
  type: Website
  url: https://www.stormforge.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.stormforge.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.stormforge.io/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.stormforge.io/blog/
- group: company
  title: ''
  type: About
  url: https://www.stormforge.io/about/
- group: operate
  title: ''
  type: Contact
  url: https://www.stormforge.io/contact/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.stormforge.io/docs/get-started/
- group: start
  title: ''
  type: Signup
  url: https://app.stormforge.io/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/thestormforge
- group: start
  title: ''
  type: Sandbox
  url: https://docs.stormforge.io/docs/sandbox/
- group: commercial
  title: ''
  type: FinOps
  url: https://www.finops.org/members/stormforge/
- group: build
  title: ''
  type: Integrations
  url: https://stormforge.io/company/partners/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.stormforge.io/llms.txt
created: '2026-03-27'
description: StormForge provides machine learning-based Kubernetes resource optimization (rightsizing) for reducing cloud infrastructure costs while maintaining application performance. The Optimize Live product deploys an agent to Kubernetes clusters that collects workload metrics, applies ML algorithms, and generates CPU and memory recommendations for containers. Recommendations can be applied automatically, on-demand, or exported as Kubernetes patches for GitOps workflows. StormForge supports Deployments, StatefulSets, DaemonSets, ReplicaSets, and custom workload types, and integrates with Karpenter, HPA, VPA, Argo CD, and APM tools.
finops:
- has_sources: false
  method: generated
  name: StormForge Finops
  primary_unit: request
  service_category: API
  slug: stormforge-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stormforge.png
json_schemas:
- name: StormForge Recommendation
  property_count: 11
  slug: stormforge-recommendation
json_structures:
- name: StormForge Recommendation Structure
  property_count: 0
  slug: stormforge-recommendation-structure
jsonld:
- class_count: 0
  name: Stormforge Context
  property_count: 19
  slug: stormforge-context
layout: provider
modified: '2026-05-02'
name: StormForge
nav: Providers
network: true
overview: 'StormForge is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud Cost Optimization, DevOps, FinOps, Kubernetes, and Machine Learning.


  The StormForge catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  StormForge''s developer surface includes documentation, pricing, engineering blog, getting-started guide, signup flow, sandbox, and 11 more developer resources.'
plans:
- name: StormForge Plans Pricing
  plan_count: 3
  slug: stormforge-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 5
  name: StormForge Rate Limits
  slug: stormforge-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: StormForge — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: stormforge-jsonschema-spectral-rules
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 15.1
      score: 6.4
      weight: 0.15
    base: 21.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.0
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.3
    catalog_earned_first_party: 0.0
    catalog_gap: 65.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 9.8
    contract_quality: 12.7
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 20.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stormforge/stormforge-2026-06-20T194605.png
security:
- kind: domain-security
  name: StormForge Domain Security
  slug: stormforge-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stormforge
tags:
- Cloud Cost Optimization
- DevOps
- FinOps
- Kubernetes
- Machine Learning
- Resource Management
- Rightsizing
website: https://www.stormforge.io/
---
