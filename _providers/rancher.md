---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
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
  score: 22.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Rancher Agentic Access
  operation_count: 13
  slug: rancher-agentic-access
  summary_line: 13 operations · 4 acting
api_count: 1
apis:
- baseURL: https://{rancher_host}/v3
  baseurl_source: declared
  description: Helm-based applications deployed through Rancher.
  name: Rancher Apps API
  slug: rancher-apps-api
- baseURL: https://{rancher_host}/v3
  baseurl_source: declared
  description: Helm chart catalogs registered with Rancher.
  name: Rancher Catalogs API
  slug: rancher-catalogs-api
- baseURL: https://{rancher_host}/v3
  baseurl_source: declared
  description: Downstream Kubernetes clusters managed by Rancher.
  name: Rancher Clusters API
  slug: rancher-clusters-api
- baseURL: https://{rancher_host}/v3
  baseurl_source: declared
  description: Cluster nodes registered with Rancher.
  name: Rancher Nodes API
  slug: rancher-nodes-api
- baseURL: https://{rancher_host}/v3
  baseurl_source: declared
  description: Rancher projects, which group namespaces within a cluster for tenancy and policy.
  name: Rancher Projects API
  slug: rancher-projects-api
- baseURL: https://{rancher_host}/v3
  baseurl_source: declared
  description: Role templates and role bindings defining access policies.
  name: Rancher Roles API
  slug: rancher-roles-api
- baseURL: https://{rancher_host}/v3
  baseurl_source: declared
  description: API tokens used to authenticate against the Rancher API.
  name: Rancher Tokens API
  slug: rancher-tokens-api
- baseURL: https://{rancher_host}/v3
  baseurl_source: declared
  description: Rancher users.
  name: Rancher Users API
  slug: rancher-users-api
artifact_total: 35
collections:
- collection_type: open
  name: Rancher Management Apps API
  slug: open-rancher-apps-api
- collection_type: open
  name: Rancher Management Apps Catalogs API
  slug: open-rancher-catalogs-api
- collection_type: open
  name: Rancher Management Apps Clusters API
  slug: open-rancher-clusters-api
- collection_type: open
  name: Rancher Management API
  slug: open-rancher-management-api
- collection_type: open
  name: Rancher Management Apps Nodes API
  slug: open-rancher-nodes-api
- collection_type: open
  name: Rancher Management Apps Projects API
  slug: open-rancher-projects-api
- collection_type: open
  name: Rancher Management Apps Roles API
  slug: open-rancher-roles-api
- collection_type: open
  name: Rancher Management Apps Tokens API
  slug: open-rancher-tokens-api
- collection_type: open
  name: Rancher Management Apps Users API
  slug: open-rancher-users-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/rancher/overview
- group: commercial
  href: https://artifacts.apis.io/rancher/plans/rancher-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rancher-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rancher/rate-limits/rancher-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rancher-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rancher/finops/rancher-finops.yml
  title: ''
  type: FinOps
  url: finops/rancher-finops.yml
- group: other
  href: https://artifacts.apis.io/rancher/capabilities/rancher-capability-edges.yml
  title: Rancher Business Capability Map
  type: CapabilityMap
  url: capabilities/rancher-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/rancher/rancher/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/rancher/rancher/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/rancher/rancher/blob/main/code-of-conduct.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/rancher/rancher/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/rancher/rancher/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/rancher/agentic-access/rancher-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rancher-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rancher/security/rancher-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rancher-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rancher/authentication/rancher-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rancher-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rancher
- group: company
  title: ''
  type: Website
  url: https://www.rancher.com/
- group: docs
  title: ''
  type: Documentation
  url: https://ranchermanager.docs.rancher.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rancher
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/rancher/rancher
- group: company
  title: ''
  type: Blog
  url: https://www.suse.com/c/rancher/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rancher.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://www.rancher.com/quick-start
- group: operate
  title: ''
  type: Support
  url: https://www.rancher.com/support-maintenance-terms
- group: design
  href: https://artifacts.apis.io/rancher/vocabulary/rancher-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rancher-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/rancher/terms/rancher-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rancher-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/rancher/data-license/rancher-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rancher-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/rancher/rancher-cli
created: '2026-03-26'
description: Rancher is an open source container management platform built by SUSE that provides a complete software stack for teams adopting containers. It simplifies Kubernetes cluster deployment and management across any infrastructure, providing unified security, policy, and user management across all clusters. The Rancher Management API exposes these capabilities as Kubernetes-style REST resources for automation and platform engineering.
examples:
- key_count: 2
  name: Rancher Create Cluster Example
  slug: rancher-create-cluster-example
- key_count: 2
  name: Rancher List Clusters Example
  slug: rancher-list-clusters-example
- key_count: 2
  name: Rancher List Projects Example
  slug: rancher-list-projects-example
finops:
- has_sources: true
  method: derived
  name: Rancher Finops
  primary_unit: ''
  service_category: ''
  slug: rancher-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rancher.png
json_schemas:
- name: Rancher Cluster
  property_count: 8
  slug: rancher-cluster
- name: Rancher Node
  property_count: 7
  slug: rancher-node
- name: Rancher Project
  property_count: 6
  slug: rancher-project
json_structures:
- name: Rancher Cluster Structure
  property_count: 0
  slug: rancher-cluster-structure
- name: Rancher Node Structure
  property_count: 0
  slug: rancher-node-structure
- name: Rancher Project Structure
  property_count: 0
  slug: rancher-project-structure
jsonld:
- class_count: 17
  name: Rancher Context
  property_count: 1
  slug: rancher-context
layout: provider
modified: '2026-05-19'
name: Rancher
nav: Providers
network: true
overview: 'Rancher publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Apps API, Catalogs API, Clusters API, and 5 more. Tagged areas include Cluster Management, Containers, Kubernetes, Multi-Cluster, and Open Source.


  The Rancher catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Rancher''s developer surface includes authentication, documentation, engineering blog, pricing, signup flow, support, and 20 more developer resources.'
plans:
- name: Rancher Plans Pricing
  plan_count: 0
  slug: rancher-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 5
  name: Rancher Rate Limits
  slug: rancher-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Rancher — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: rancher-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Rancher API Rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 2
    info: 0
    warn: 4
  slug: rancher-rules
score:
  band: developing
  composite: 44.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: base
      contribution: 2.16
      facet: open_source
      score: 65.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.6
  coverage:
    artifact_dirs: 27
    catalog_earned: 66.0
    catalog_earned_first_party: 0.0
    catalog_gap: 49.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 27.3
    contract_quality: 64.2
    developer_ergonomics: 44.7
    discoverability: 66.1
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 65.0
  previous_composite: 44.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rancher/rancher-2026-06-20T192552.png
security:
- kind: authentication
  name: Rancher Authentication
  slug: rancher-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Rancher Domain Security
  slug: rancher-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rancher
tags:
- Cluster Management
- Containers
- Kubernetes
- Multi-Cluster
- Open Source
- SUSE
- Platform Engineering
website: https://www.rancher.com/
---
