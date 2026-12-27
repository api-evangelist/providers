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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 24.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Rook Agentic Access
  operation_count: 11
  slug: rook-agentic-access
  summary_line: 11 operations · 5 acting
api_count: 1
apis:
- description: Rook extends Kubernetes through Custom Resource Definitions (CRDs) to declaratively manage Ceph storage clusters. The CRD API includes resources for CephCluster, CephBlockPool, CephFilesystem, CephObj
  name: Rook Ceph Custom Resource API
  slug: rook-ceph-crd-api
- description: Rook provides Ceph block storage (RBD) through Kubernetes StorageClasses and PersistentVolumeClaims. The CephBlockPool CRD and associated StorageClass allow applications to dynamically provision block
  name: Rook Ceph Block Storage API
  slug: rook-ceph-block-storage-api
- description: Rook manages CephFilesystem resources to provision shared POSIX-compliant file storage backed by CephFS. Multiple pods can simultaneously read and write to shared filesystem volumes, making it suitabl
  name: Rook Ceph Shared Filesystem API
  slug: rook-ceph-filesystem-api
- baseURL_template: http://{rgw-host}:{port}
  baseurl_source: spec_template
  description: S3-compatible bucket creation, listing, deletion, and configuration operations on Ceph Object Storage provisioned by Rook
  name: Rook Buckets API
  slug: rook-buckets-api
- baseURL_template: http://{rgw-host}:{port}
  baseurl_source: spec_template
  description: S3-compatible multipart upload operations for large objects, including initiation, part upload, completion, and abort
  name: Rook Multipart Uploads API
  slug: rook-multipart-uploads-api
- baseURL_template: http://{rgw-host}:{port}
  baseurl_source: spec_template
  description: S3-compatible object upload, download, listing, deletion, and metadata operations within Ceph Object Storage buckets
  name: Rook Objects API
  slug: rook-objects-api
artifact_total: 30
collections:
- collection_type: open
  name: Rook Ceph Object Storage Buckets API
  slug: open-rook-buckets-api
- collection_type: open
  name: Rook Ceph Object Storage API
  slug: open-rook-ceph-object-storage
- collection_type: open
  name: Rook Ceph Object Storage Buckets Multipart Uploads API
  slug: open-rook-multipart-uploads-api
- collection_type: open
  name: Rook Ceph Object Storage Buckets Objects API
  slug: open-rook-objects-api
common:
- group: commercial
  href: https://artifacts.apis.io/rook/plans/rook-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rook-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rook/rate-limits/rook-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rook-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rook/finops/rook-finops.yml
  title: ''
  type: FinOps
  url: finops/rook-finops.yml
- group: other
  href: https://artifacts.apis.io/rook/capabilities/rook-capability-edges.yml
  title: Rook Business Capability Map
  type: CapabilityMap
  url: capabilities/rook-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/rook/rook/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/rook/rook/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/rook/rook/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/rook/rook/blob/master/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/rook/rook/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/rook/agentic-access/rook-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rook-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rook/security/rook-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rook-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rook/authentication/rook-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rook-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rook-security
- group: docs
  href: https://artifacts.apis.io/rook/json-schema/rook-ceph-cluster-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/rook-ceph-cluster-schema.json
- group: docs
  href: https://artifacts.apis.io/rook/json-schema/rook-ceph-block-pool-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/rook-ceph-block-pool-schema.json
- group: docs
  href: https://artifacts.apis.io/rook/json-schema/rook-ceph-filesystem-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/rook-ceph-filesystem-schema.json
- group: docs
  href: https://artifacts.apis.io/rook/json-schema/rook-ceph-object-store-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/rook-ceph-object-store-schema.json
- group: design
  href: https://artifacts.apis.io/rook/json-structure/rook-ceph-cluster-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/rook-ceph-cluster-structure.json
- group: design
  href: https://artifacts.apis.io/rook/json-ld/rook-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rook-context.jsonld
- group: design
  href: https://artifacts.apis.io/rook/vocabulary/rook-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rook-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rook/rules/rook-spectral-rules.yml
  title: ''
  type: Rules
  url: rules/rook-spectral-rules.yml
- group: company
  title: ''
  type: Website
  url: https://rook.io
- group: docs
  title: ''
  type: Documentation
  url: https://rook.io/docs/rook/latest/
- group: start
  title: ''
  type: GettingStarted
  url: https://rook.io/docs/rook/latest/Getting-Started/quickstart/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rook
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/rook/rook
- group: company
  title: ''
  type: Blog
  url: https://blog.rook.io/
- group: operate
  title: ''
  type: Community
  url: https://rook.io/community/
- group: operate
  title: ''
  type: Slack
  url: https://slack.rook.io
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/rook/rook/blob/master/CHANGELOG.md
- group: auth
  title: ''
  type: Security
  url: https://github.com/rook/rook/blob/master/SECURITY.md
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/rook
- group: other
  title: ''
  type: X
  url: https://twitter.com/rook_io
- group: commercial
  href: https://artifacts.apis.io/rook/data-license/rook-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rook-data-license.yml
created: '2025-01-01'
description: Rook is a CNCF graduated cloud-native storage orchestrator for Kubernetes, providing the platform, framework, and support for Ceph distributed storage systems to natively integrate with cloud-native environments. It automates the deployment, configuration, provisioning, scaling, upgrading, and monitoring of storage systems through Kubernetes operators and Custom Resource Definitions (CRDs), with primary support for Ceph block storage, shared filesystems, and S3-compatible object storage.
examples:
- key_count: 2
  name: Rook List Buckets Example
  slug: rook-list-buckets-example
- key_count: 2
  name: Rook List Objects Example
  slug: rook-list-objects-example
- key_count: 2
  name: Rook Put Object Example
  slug: rook-put-object-example
finops:
- has_sources: true
  method: generated
  name: Rook Finops
  primary_unit: ''
  service_category: Cloud Native Storage Orchestration
  slug: rook-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rook.png
json_schemas:
- name: Rook CephBlockPool
  property_count: 5
  slug: rook-ceph-block-pool
- name: Rook Ceph CRD Resources
  property_count: 0
  slug: rook-ceph-cluster
- name: Rook CephFilesystem
  property_count: 5
  slug: rook-ceph-filesystem
- name: Rook CephObjectStore
  property_count: 5
  slug: rook-ceph-object-store
json_structures:
- name: Rook Ceph Block Pool Structure
  property_count: 0
  slug: rook-ceph-block-pool-structure
- name: Rook Ceph Cluster Structure
  property_count: 0
  slug: rook-ceph-cluster-structure
- name: Rook Ceph Filesystem Structure
  property_count: 0
  slug: rook-ceph-filesystem-structure
- name: Rook Ceph Object Store Structure
  property_count: 0
  slug: rook-ceph-object-store-structure
jsonld:
- class_count: 0
  name: Rook Context
  property_count: 6
  slug: rook-context
layout: provider
modified: '2026-05-19'
name: Rook
nav: Providers
network: true
overview: 'Rook publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Buckets API, Multipart Uploads API, Objects API, and 3 more. Tagged areas include Block Storage, CNCF, Ceph, Cloud-Native, and File Storage.


  The Rook catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Rook''s developer surface includes authentication, documentation, getting-started guide, engineering blog, changelog, Stack Overflow tag, and 28 more developer resources.'
plans:
- name: Rook Plans Pricing
  plan_count: 2
  slug: rook-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 2
  name: Rook Rate Limits
  slug: rook-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Rook — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: rook-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Rook API Rules
  rule_count: 17
  severity_counts:
    error: 2
    hint: 0
    info: 2
    warn: 13
  slug: rook-spectral-rules
score:
  band: developing
  composite: 43.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.44
      facet: regulatory
      mean: 15.1
      score: 18.0
      weight: 0.15
    - against: base
      contribution: 6.24
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.6
  coverage:
    artifact_dirs: 25
    catalog_earned: 55.4
    catalog_earned_first_party: 0.0
    catalog_gap: 59.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 62.4
    developer_ergonomics: 46.5
    discoverability: 57.1
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 100.0
  previous_composite: 43.6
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
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rook/rook-2026-06-20T193212.png
security:
- kind: authentication
  name: Rook Authentication
  slug: rook-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Rook Domain Security
  slug: rook-domain-security
  summary_line: TLSv1.3 · HSTS
slug: rook
tags:
- Block Storage
- CNCF
- Ceph
- Cloud-Native
- File Storage
- Graduated
- Kubernetes
- Object Storage
- Orchestration
- Storage
website: https://rook.io
---
