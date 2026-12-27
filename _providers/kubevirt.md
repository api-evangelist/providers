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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: derived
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
    oss_license_coverage: most
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 1
  name: KubeVirt Agentic Access
  operation_count: 32
  slug: kubevirt-agentic-access
  summary_line: 32 operations · 18 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL_template: https://{kubernetes-api-server}
  baseurl_source: spec_template
  description: Operations for managing StorageProfile resources. StorageProfiles describe the capabilities of a StorageClass and provide default clone and access mode strategies.
  name: KubeVirt StorageProfiles API
  slug: kubevirt-storageprofiles-api
- baseURL_template: https://{kubernetes-api-server}
  baseurl_source: spec_template
  description: Operations for managing live migration of VirtualMachineInstances from one node to another without downtime.
  name: KubeVirt VirtualMachineInstanceMigrations API
  slug: kubevirt-virtualmachineinstancemigrations-api
- baseURL_template: https://{kubernetes-api-server}
  baseurl_source: spec_template
  description: Operations for managing VirtualMachineInstance (VMI) resources. A VirtualMachineInstance represents a running virtual machine and tracks its actual state.
  name: KubeVirt VirtualMachineInstances API
  slug: kubevirt-virtualmachineinstances-api
- baseURL_template: https://{kubernetes-api-server}
  baseurl_source: spec_template
  description: Subresource endpoints for accessing VM consoles via VNC, serial console, and USB redirection.
  name: KubeVirt VMConsole API
  slug: kubevirt-vmconsole-api
- baseURL_template: https://{kubernetes-api-server}
  baseurl_source: spec_template
  description: Subresource operations for VM lifecycle management including start, stop, pause, unpause, restart, migrate, and adding/removing volumes.
  name: KubeVirt VMLifecycle API
  slug: kubevirt-vmlifecycle-api
- baseURL_template: https://{kubernetes-api-server}
  baseurl_source: spec_template
  description: Operations for managing DataSource resources. A DataSource references an existing DataVolume or VolumeSnapshot as a source for cloning into new DataVolumes.
  name: KubeVirt Data Sources API
  slug: kubevirt-data-sources-api
- baseURL_template: https://{kubernetes-api-server}
  baseurl_source: spec_template
  description: Operations for managing DataVolume resources. A DataVolume is a managed PersistentVolumeClaim with an integrated import/clone pipeline that automatically populates the volume from a specified source.
  name: KubeVirt Data Volumes API
  slug: kubevirt-data-volumes-api
- baseURL_template: https://{kubernetes-api-server}
  baseurl_source: spec_template
  description: Operations for managing VirtualMachine (VM) resources. A VirtualMachine defines the desired state and configuration of a virtual machine, providing lifecycle management and persistence across restarts
  name: KubeVirt Virtual Machines API
  slug: kubevirt-virtual-machines-api
artifact_total: 29
collections:
- collection_type: open
  name: KubeVirt Containerized Data Importer API
  slug: open-kubevirt-cdi
- collection_type: open
  name: KubeVirt Containerized Data Importer DataSources API
  slug: open-kubevirt-datasources-api
- collection_type: open
  name: KubeVirt Containerized Data Importer DataSources DataVolumes API
  slug: open-kubevirt-datavolumes-api
- collection_type: open
  name: KubeVirt Containerized Data Importer DataSources StorageProfiles API
  slug: open-kubevirt-storageprofiles-api
- collection_type: open
  name: KubeVirt Containerized Data Importer DataSources VirtualMachineInstanceMigrations API
  slug: open-kubevirt-virtualmachineinstancemigrations-api
- collection_type: open
  name: KubeVirt Containerized Data Importer DataSources VirtualMachineInstances API
  slug: open-kubevirt-virtualmachineinstances-api
- collection_type: open
  name: KubeVirt Containerized Data Importer DataSources VirtualMachines API
  slug: open-kubevirt-virtualmachines-api
- collection_type: open
  name: KubeVirt VM Management API
  slug: open-kubevirt-vm
- collection_type: open
  name: KubeVirt Containerized Data Importer DataSources VMConsole API
  slug: open-kubevirt-vmconsole-api
- collection_type: open
  name: KubeVirt Containerized Data Importer DataSources VMLifecycle API
  slug: open-kubevirt-vmlifecycle-api
common:
- group: design
  href: https://artifacts.apis.io/kubevirt/rules/kubevirt-rules.yml
  title: ''
  type: Spectral
  url: rules/kubevirt-rules.yml
- group: design
  href: https://artifacts.apis.io/kubevirt/rules/kubevirt-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/kubevirt-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/kubevirt/vocabulary/kubevirt-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kubevirt-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kubevirt/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kubevirt/data-model/kubevirt-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kubevirt-data-model.yml
- group: design
  href: https://artifacts.apis.io/kubevirt/errors/kubevirt-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kubevirt-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kubevirt/conformance/kubevirt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kubevirt-conformance.yml
- group: other
  href: https://artifacts.apis.io/kubevirt/hosts/kubevirt-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kubevirt-hosts.yml
- group: build
  href: https://artifacts.apis.io/kubevirt/integrations/kubevirt-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/kubevirt-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/kubevirt/vendors/kubevirt-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/kubevirt-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kubevirt.io/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://kubevirt.io//blogs/news
- group: start
  title: ''
  type: GettingStarted
  url: https://kubevirt.io/quickstart_minikube
- group: commercial
  href: https://artifacts.apis.io/kubevirt/plans/kubevirt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kubevirt-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kubevirt/rate-limits/kubevirt-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kubevirt-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kubevirt/finops/kubevirt-finops.yml
  title: ''
  type: FinOps
  url: finops/kubevirt-finops.yml
- group: other
  href: https://artifacts.apis.io/kubevirt/capabilities/kubevirt-capability-edges.yml
  title: KubeVirt Business Capability Map
  type: X-CapabilityMap
  url: capabilities/kubevirt-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/kubevirt/containerized-data-importer/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/kubevirt/containerized-data-importer/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/kubevirt/containerized-data-importer/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/kubevirt/.github/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/kubevirt/containerized-data-importer/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/kubevirt/containerized-data-importer/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/kubevirt/agentic-access/kubevirt-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kubevirt-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kubevirt/security/kubevirt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kubevirt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kubevirt.io/
- group: design
  href: https://artifacts.apis.io/kubevirt/json-ld/kubevirt-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kubevirt-context.jsonld
- group: docs
  href: https://artifacts.apis.io/kubevirt/json-schema/kubevirt-vm-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/kubevirt-vm-schema.json
- group: docs
  title: ''
  type: Documentation
  url: https://kubevirt.io/user-guide/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kubevirt
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/kubevirt/kubevirt
- group: company
  title: ''
  type: Blog
  url: https://kubevirt.io/blogs/
- group: operate
  title: ''
  type: Community
  url: https://github.com/kubevirt/community
created: '2026-03-16'
description: KubeVirt is a CNCF incubating project that extends Kubernetes to run traditional virtual machines alongside containers. It allows users to create, manage, and run VMs using the same Kubernetes APIs and tools used for containers. KubeVirt is ideal for migrating legacy workloads to Kubernetes without requiring application rewriting.
finops:
- has_sources: false
  method: generated
  name: KubeVirt Finops
  primary_unit: request
  service_category: API
  slug: kubevirt-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kubevirt.png
json_schemas:
- name: KubeVirt VirtualMachine
  property_count: 5
  slug: kubevirt-vm
jsonld:
- class_count: 0
  name: Kubevirt Context
  property_count: 10
  slug: kubevirt-context
layout: provider
modified: '2026-05-19'
name: KubeVirt
nav: Providers
network: true
overview: 'KubeVirt publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including StorageProfiles API, VirtualMachineInstanceMigrations API, VirtualMachineInstances API, and 5 more. Tagged areas include Cloud-Native, Incubating, Kubernetes, Migration, and Virtual Machines.


  The KubeVirt catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  KubeVirt''s developer surface includes getting-started guide, documentation, engineering blog, and 30 more developer resources.'
plans:
- name: KubeVirt Plans Pricing
  plan_count: 3
  slug: kubevirt-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 5
  name: KubeVirt Rate Limits
  slug: kubevirt-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: KubeVirt — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: kubevirt-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: KubeVirt API Rules
  rule_count: 57
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 2
  slug: kubevirt-rules
score:
  band: developing
  composite: 47.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 15.1
      score: 13.9
      weight: 0.15
    - against: base
      contribution: 5.97
      facet: open_source
      score: 98.2
      weight: 0.1
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 38.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.52
  coverage:
    artifact_dirs: 33
    catalog_earned: 57.2
    catalog_earned_first_party: 0.0
    catalog_gap: 57.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 36.6
    discoverability: 58.9
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 98.2
  previous_composite: 47.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/kubevirt/kubevirt-2026-06-20T184209.png
security:
- kind: domain-security
  name: KubeVirt Domain Security
  slug: kubevirt-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: kubevirt-create-data-source
  slug: kubevirt-create-data-source
  url: https://artifacts.apis.io/kubevirt/skills/kubevirt-create-data-source.md
- name: kubevirt-migrate-virtualmachineinstance
  slug: kubevirt-migrate-virtualmachineinstance
  url: https://artifacts.apis.io/kubevirt/skills/kubevirt-migrate-virtualmachineinstance.md
slug: kubevirt
tags:
- Cloud-Native
- Incubating
- Kubernetes
- Migration
- Virtual Machines
- Virtualization
website: https://kubevirt.io/
---
