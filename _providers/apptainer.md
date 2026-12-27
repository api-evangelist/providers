---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    openapi_examples: verified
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
  score: 23.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Apptainer Agentic Access
  operation_count: 5
  slug: apptainer-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.apptainer.org/v1
  baseurl_source: spec
  description: Container image management
  name: Apptainer Images API
  slug: apptainer-images-api
- baseURL: https://api.apptainer.org/v1
  baseurl_source: spec
  description: Running container instance management
  name: Apptainer Instances API
  slug: apptainer-instances-api
artifact_total: 17
collections:
- collection_type: open
  name: Apptainer Container Runtime Images API
  slug: open-apptainer-images-api
- collection_type: open
  name: Apptainer Container Runtime Images Instances API
  slug: open-apptainer-instances-api
common:
- group: commercial
  href: https://artifacts.apis.io/apptainer/plans/apptainer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apptainer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apptainer/rate-limits/apptainer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apptainer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apptainer/finops/apptainer-finops.yml
  title: ''
  type: FinOps
  url: finops/apptainer-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://apptainer.org/news/
- group: company
  title: ''
  type: Website
  url: https://apptainer.org
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/apptainer/apptainer/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/apptainer/apptainer/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/apptainer/apptainer/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apptainer/apptainer/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/apptainer/apptainer/blob/main/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/apptainer/agentic-access/apptainer-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apptainer-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apptainer/security/apptainer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apptainer-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/apptainer/authentication/apptainer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apptainer-authentication.yml
- group: docs
  title: Apptainer Documentation
  type: Documentation
  url: https://apptainer.org/docs/
- group: build
  title: Apptainer GitHub
  type: GitHubOrg
  url: https://github.com/apptainer
created: '2026-03-16'
description: Apptainer, formerly Singularity, is a Linux Foundation project providing a high-performance container runtime optimized for high-performance computing and scientific workloads. It enables reproducible, portable scientific computing with support for existing Docker/OCI containers and integration with HPC schedulers.
examples:
- key_count: 8
  name: Container Image Example
  slug: container-image-example
finops:
- has_sources: false
  method: generated
  name: Apptainer Finops
  primary_unit: request
  service_category: API
  slug: apptainer-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apptainer.png
json_schemas:
- name: ContainerInstance
  property_count: 6
  slug: apptainer-container-instance
- name: ContainerImage
  property_count: 8
  slug: container-image
json_structures:
- name: Container Image Structure
  property_count: 0
  slug: container-image-structure
jsonld:
- class_count: 12
  name: Apptainer Context
  property_count: 0
  slug: apptainer-context
layout: provider
modified: '2026-10-06'
name: Apptainer
nav: Providers
network: true
overview: 'Apptainer publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Images API and Instances API. Tagged areas include Containers, HPC, Scientific Computing, Open Source, and Linux Foundation.


  The Apptainer catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Apptainer''s developer surface includes engineering blog, authentication, documentation, and 12 more developer resources.'
plans:
- name: Apptainer Plans Pricing
  plan_count: 3
  slug: apptainer-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 5
  name: Apptainer Rate Limits
  slug: apptainer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Apptainer — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: apptainer-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: Apptainer API Rules
  rule_count: 22
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 13
  slug: apptainer-spectral-rules
score:
  band: thin
  composite: 35.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 15.1
      score: 19.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.25
  coverage:
    artifact_dirs: 20
    catalog_earned: 60.4
    catalog_earned_first_party: 0.0
    catalog_gap: 54.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 66.9
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 35.7
  previous_composite: 35.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apptainer/apptainer-2026-06-20T172331.png
security:
- kind: authentication
  name: Apptainer Authentication
  slug: apptainer-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Apptainer Domain Security
  slug: apptainer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: apptainer
tags:
- Containers
- HPC
- Scientific Computing
- Open Source
- Linux Foundation
website: https://apptainer.org
---
