---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    agent_skills: verified
    agentic_access: derived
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 27.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Volcano Agentic Access
  operation_count: 20
  slug: volcano-agentic-access
  summary_line: 20 operations · 12 acting
api_count: 3
apis:
- baseURL_template: https://{kubernetes-api-server}
  baseurl_source: spec_template
  description: Operations for managing Volcano Job (vcjob) custom resources. A Volcano Job defines a batch workload with one or more task groups, lifecycle policies, and scheduling requirements.
  name: Volcano Jobs API
  slug: volcano-jobs-api
- baseURL_template: https://{kubernetes-api-server}
  baseurl_source: spec_template
  description: Operations for managing Volcano PodGroup custom resources. PodGroups define gang scheduling units with minimum availability requirements and queue assignment.
  name: Volcano PodGroups API
  slug: volcano-podgroups-api
- baseURL_template: https://{kubernetes-api-server}
  baseurl_source: spec_template
  description: Operations for managing Volcano Queue cluster-scoped custom resources. Queues define scheduling namespaces with weight-based fair sharing, resource capacity, and state management for batch workloads.
  name: Volcano Queues API
  slug: volcano-queues-api
artifact_total: 22
collections:
- collection_type: open
  name: Volcano Job API
  slug: open-volcano-job
- collection_type: open
  name: Volcano Job Jobs API
  slug: open-volcano-jobs-api
- collection_type: open
  name: Volcano PodGroup API
  slug: open-volcano-podgroup
- collection_type: open
  name: Volcano Job Jobs PodGroups API
  slug: open-volcano-podgroups-api
- collection_type: open
  name: Volcano Queue API
  slug: open-volcano-queue
- collection_type: open
  name: Volcano Job Jobs Queues API
  slug: open-volcano-queues-api
common:
- group: commercial
  href: https://artifacts.apis.io/volcano/plans/volcano-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/volcano-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/volcano/rate-limits/volcano-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/volcano-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/volcano/finops/volcano-finops.yml
  title: ''
  type: FinOps
  url: finops/volcano-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/volcano-sh/volcano/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/volcano-sh/volcano/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/volcano-sh/volcano/blob/master/SECURITY-INSIGHTS.yml
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/volcano-sh/volcano/blob/master/code_of_conduct.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/volcano-sh/volcano/blob/master/contributing.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/volcano-sh/volcano/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/volcano/agentic-access/volcano-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/volcano-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/volcano/security/volcano-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/volcano-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/philips-volcano
- group: company
  title: ''
  type: Website
  url: https://volcano.sh/en/
- group: design
  href: https://artifacts.apis.io/volcano/json-ld/volcano-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/volcano-context.jsonld
- group: docs
  href: https://artifacts.apis.io/volcano/json-schema/volcano-job-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/volcano-job-schema.json
- group: design
  href: https://artifacts.apis.io/volcano/json-structure/volcano-job-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/volcano-job-structure.json
- group: design
  href: https://artifacts.apis.io/volcano/vocabulary/volcano-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/volcano-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/volcano/rules/volcano-rules.yml
  title: ''
  type: SpectralRules
  url: rules/volcano-rules.yml
- group: docs
  title: ''
  type: Documentation
  url: https://volcano.sh/en/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://volcano.sh/en/docs/installation/
- group: company
  title: ''
  type: Blog
  url: https://volcano.sh/en/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/volcano-sh
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/volcano-sh/volcano
- group: operate
  title: ''
  type: Community
  url: https://github.com/volcano-sh/community
- group: commercial
  href: https://artifacts.apis.io/volcano/terms/volcano-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/volcano-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/volcano/data-license/volcano-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/volcano-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/volcano-sh/kthena
created: '2026-03-16'
description: 'Volcano is a CNCF incubating batch processing and high-performance computing (HPC) scheduler for Kubernetes. It provides advanced scheduling capabilities including gang scheduling, fair-share scheduling, queue management, and job lifecycle management for batch workloads such as machine learning training, big data processing, and scientific computing. Volcano extends Kubernetes with three CRDs: Job (vcjob), Queue, and PodGroup.'
examples:
- key_count: 2
  name: Volcano Createnamespacedjob Example
  slug: volcano-createNamespacedJob-example
- key_count: 2
  name: Volcano Createnamespacedpodgroup Example
  slug: volcano-createNamespacedPodGroup-example
- key_count: 2
  name: Volcano Listqueues Example
  slug: volcano-listQueues-example
finops:
- has_sources: true
  method: generated
  name: Volcano Finops
  primary_unit: ''
  service_category: Open Source / Kubernetes Scheduler
  slug: volcano-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/volcano.png
json_schemas:
- name: Volcano Job
  property_count: 5
  slug: volcano-job
json_structures:
- name: Volcano Job Structure
  property_count: 0
  slug: volcano-job-structure
jsonld:
- class_count: 0
  name: Volcano Context
  property_count: 7
  slug: volcano-context
layout: provider
modified: '2026-05-19'
name: Volcano
nav: Providers
network: true
overview: 'Volcano publishes 3 API contracts indexed on the [APIs.io](https://apis.io/) network: Jobs API, PodGroups API, and Queues API. Tagged areas include Batch Processing, Cloud-Native, HPC, Incubating, and Kubernetes.


  The Volcano catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Volcano''s developer surface includes documentation, getting-started guide, engineering blog, and 24 more developer resources.'
plans:
- name: Volcano Plans Pricing
  plan_count: 1
  slug: volcano-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 2
  name: Volcano Rate Limits
  slug: volcano-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Volcano — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: volcano-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Volcano API Rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 2
    warn: 4
  slug: volcano-rules
score:
  band: developing
  composite: 45.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    - against: base
      contribution: 5.96
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.17
  coverage:
    artifact_dirs: 24
    catalog_earned: 58.4
    catalog_earned_first_party: 0.0
    catalog_gap: 56.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 27.3
    contract_quality: 64.9
    developer_ergonomics: 41.2
    discoverability: 62.5
    operational_transparency: 33.3
  open_source:
    applies: true
    score: 100.0
  previous_composite: 45.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/volcano/volcano-2026-06-20T201130.png
security:
- kind: domain-security
  name: Volcano Domain Security
  slug: volcano-domain-security
  summary_line: TLSv1.3 · HSTS
slug: volcano
tags:
- Batch Processing
- Cloud-Native
- HPC
- Incubating
- Kubernetes
- Scheduling
- Machine Learning
website: https://volcano.sh/en/
---
