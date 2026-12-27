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
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Longhorn Agentic Access
  operation_count: 34
  slug: longhorn-agentic-access
  summary_line: 34 operations · 18 acting
api_count: 1
apis:
- baseURL_template: http://{longhornManagerHost}:{longhornManagerPort}
  baseurl_source: spec_template
  description: Backing image management for volumes that use pre-populated disk images as their base data. Backing images are immutable and can be shared across multiple volumes in the same namespace.
  name: Longhorn BackingImages API
  slug: longhorn-backingimages-api
- baseURL_template: http://{longhornManagerHost}:{longhornManagerPort}
  baseurl_source: spec_template
  description: Backup operations for storing volume snapshots to external storage targets such as S3-compatible storage or NFS. Backups can be restored to new volumes for disaster recovery.
  name: Longhorn Backups API
  slug: longhorn-backups-api
- baseURL_template: http://{longhornManagerHost}:{longhornManagerPort}
  baseurl_source: spec_template
  description: Engine image management for the Longhorn storage engine. Engine images are OCI images containing the Longhorn engine binary and are used to upgrade or manage storage engine versions.
  name: Longhorn EngineImages API
  slug: longhorn-engineimages-api
- baseURL_template: http://{longhornManagerHost}:{longhornManagerPort}
  baseurl_source: spec_template
  description: Node management for the Longhorn storage cluster including listing nodes, updating disk configurations, enabling or disabling scheduling, and managing node tags for workload placement.
  name: Longhorn Nodes API
  slug: longhorn-nodes-api
- baseURL_template: http://{longhornManagerHost}:{longhornManagerPort}
  baseurl_source: spec_template
  description: Recurring job management for scheduling automated snapshot and backup operations on a cron-based schedule. Recurring jobs can be applied to individual volumes or all volumes via groups.
  name: Longhorn RecurringJobs API
  slug: longhorn-recurringjobs-api
- baseURL_template: http://{longhornManagerHost}:{longhornManagerPort}
  baseurl_source: spec_template
  description: System-wide Longhorn settings management including backup targets, replica counts, node scheduling policies, data locality settings, and storage over-provisioning configuration.
  name: Longhorn Settings API
  slug: longhorn-settings-api
- baseURL_template: http://{longhornManagerHost}:{longhornManagerPort}
  baseurl_source: spec_template
  description: 'Snapshot operations for volumes including creating, listing, deleting, reverting to, and purging snapshots. Snapshots capture the state of a volume at a point in time and can be used as the basis for '
  name: Longhorn Snapshots API
  slug: longhorn-snapshots-api
- baseURL_template: http://{longhornManagerHost}:{longhornManagerPort}
  baseurl_source: spec_template
  description: System-level backup and restore operations for the entire Longhorn configuration including all volumes, settings, and resource definitions.
  name: Longhorn SystemBackups API
  slug: longhorn-systembackups-api
- baseURL_template: http://{longhornManagerHost}:{longhornManagerPort}
  baseurl_source: spec_template
  description: Volume lifecycle management including creating, attaching, detaching, expanding, and deleting volumes. Also includes volume actions such as activating, canceling expansion, and managing replicas.
  name: Longhorn Volumes API
  slug: longhorn-volumes-api
artifact_total: 28
collections:
- collection_type: open
  name: Longhorn Manager BackingImages API
  slug: open-longhorn-backingimages-api
- collection_type: open
  name: Longhorn Manager BackingImages Backups API
  slug: open-longhorn-backups-api
- collection_type: open
  name: Longhorn Manager BackingImages EngineImages API
  slug: open-longhorn-engineimages-api
- collection_type: open
  name: Longhorn Manager API
  slug: open-longhorn-manager-api
- collection_type: open
  name: Longhorn Manager BackingImages Nodes API
  slug: open-longhorn-nodes-api
- collection_type: open
  name: Longhorn Manager BackingImages RecurringJobs API
  slug: open-longhorn-recurringjobs-api
- collection_type: open
  name: Longhorn Manager BackingImages Settings API
  slug: open-longhorn-settings-api
- collection_type: open
  name: Longhorn Manager BackingImages Snapshots API
  slug: open-longhorn-snapshots-api
- collection_type: open
  name: Longhorn Manager BackingImages SystemBackups API
  slug: open-longhorn-systembackups-api
- collection_type: open
  name: Longhorn Manager BackingImages Volumes API
  slug: open-longhorn-volumes-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/longhorn/overview
- group: commercial
  href: https://artifacts.apis.io/longhorn/plans/longhorn-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/longhorn-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/longhorn/rate-limits/longhorn-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/longhorn-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/longhorn/finops/longhorn-finops.yml
  title: ''
  type: FinOps
  url: finops/longhorn-finops.yml
- group: other
  href: https://artifacts.apis.io/longhorn/capabilities/longhorn-capability-edges.yml
  title: Longhorn Business Capability Map
  type: CapabilityMap
  url: capabilities/longhorn-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/longhorn/longhorn/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/longhorn/longhorn/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/longhorn/longhorn/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/longhorn/longhorn/blob/master/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/longhorn/longhorn/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/longhorn/agentic-access/longhorn-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/longhorn-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/longhorn/security/longhorn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/longhorn-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/longhorn/authentication/longhorn-authentication.yml
  title: ''
  type: Authentication
  url: authentication/longhorn-authentication.yml
- group: design
  href: https://artifacts.apis.io/longhorn/json-ld/longhorn-context.jsonld
  title: Longhorn JSON-LD Context
  type: JSONLD
  url: json-ld/longhorn-context.jsonld
- group: docs
  href: https://artifacts.apis.io/longhorn/json-schema/longhorn-volume-schema.json
  title: Longhorn Volume JSON Schema
  type: JSONSchema
  url: json-schema/longhorn-volume-schema.json
- group: company
  title: Longhorn Website
  type: Website
  url: https://longhorn.io/
- group: docs
  title: Longhorn Documentation
  type: Documentation
  url: https://longhorn.io/docs/
- group: start
  title: Longhorn Quick Installation
  type: GettingStarted
  url: https://longhorn.io/docs/1.11.1/deploy/install/
- group: company
  title: Longhorn Blog
  type: Blog
  url: https://longhorn.io/blog/
- group: operate
  title: Longhorn Releases
  type: ChangeLog
  url: https://github.com/longhorn/longhorn/releases
- group: build
  title: Longhorn GitHub Organization
  type: GitHubOrganization
  url: https://github.com/longhorn
- group: build
  title: Longhorn GitHub Repository
  type: GitHubRepository
  url: https://github.com/longhorn/longhorn
- group: operate
  title: Longhorn Community
  type: Community
  url: https://longhorn.io/community/
- group: commercial
  href: https://artifacts.apis.io/longhorn/terms/longhorn-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/longhorn-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/longhorn/data-license/longhorn-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/longhorn-data-license.yml
created: '2026-03-16'
description: Longhorn is a CNCF incubating lightweight, reliable, and easy-to-use distributed block storage system for Kubernetes. It creates a dedicated storage controller for each volume and replicates data across multiple nodes for high availability. Longhorn supports snapshots, backups to S3-compatible storage, disaster recovery, and recurring backup schedules.
finops:
- has_sources: false
  method: generated
  name: Longhorn Finops
  primary_unit: request
  service_category: API
  slug: longhorn-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/longhorn.png
json_schemas:
- name: Longhorn Volume
  property_count: 19
  slug: longhorn-volume
jsonld:
- class_count: 3
  name: Longhorn Context
  property_count: 12
  slug: longhorn-context
layout: provider
modified: '2026-05-19'
name: Longhorn
nav: Providers
network: true
overview: 'Longhorn publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including BackingImages API, Backups API, EngineImages API, and 6 more. Tagged areas include Backup, Block Storage, Cloud-Native, Incubating, and Kubernetes.


  The Longhorn catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Longhorn''s developer surface includes authentication, documentation, getting-started guide, engineering blog, changelog, and 20 more developer resources.'
plans:
- name: Longhorn Plans Pricing
  plan_count: 3
  slug: longhorn-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 5
  name: Longhorn Rate Limits
  slug: longhorn-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Longhorn — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: longhorn-jsonschema-spectral-rules
score:
  band: developing
  composite: 44.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.44
      facet: regulatory
      mean: 15.1
      score: 18.0
      weight: 0.15
    - against: base
      contribution: 6.09
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.92
  coverage:
    artifact_dirs: 23
    catalog_earned: 54.7
    catalog_earned_first_party: 0.0
    catalog_gap: 60.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 67.5
    developer_ergonomics: 40.7
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 44.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 9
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
screenshot: https://apis.io/screenshots/longhorn/longhorn-2026-06-20T184706.png
security:
- kind: authentication
  name: Longhorn Authentication
  slug: longhorn-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Longhorn Domain Security
  slug: longhorn-domain-security
  summary_line: TLSv1.3 · HSTS
slug: longhorn
tags:
- Backup
- Block Storage
- Cloud-Native
- Incubating
- Kubernetes
- Persistent Volumes
website: https://longhorn.io/
---
