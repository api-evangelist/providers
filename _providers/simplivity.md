---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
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
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 49
  human_in_the_loop: 3
  name: SimpliVity Agentic Access
  operation_count: 87
  slug: simplivity-agentic-access
  summary_line: 87 operations · 49 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://management-virtual-appliance/api
  baseurl_source: declared
  description: A backup is a complete, standalone image of a specific virtual machine, taken at a specific point in time.
  name: SimpliVity Backups API
  slug: simplivity-backups-api
- baseURL: https://management-virtual-appliance/api
  baseurl_source: declared
  description: A set of omnistack_clusters that are able to perform backup and restore operations between each other
  name: SimpliVity Cluster Groups API
  slug: simplivity-cluster-groups-api
- baseURL: https://management-virtual-appliance/api
  baseurl_source: declared
  description: A datastore is a data repository of files that constitute virtual machines.
  name: SimpliVity Datastores API
  slug: simplivity-datastores-api
- baseURL: https://management-virtual-appliance/api
  baseurl_source: declared
  description: An external (non HPE SimpliVity) destination for storing backups, such as an HPE StoreOnce Catalyst store
  name: SimpliVity External Stores API
  slug: simplivity-external-stores-api
- baseURL: https://management-virtual-appliance/api
  baseurl_source: declared
  description: A host is a virtual object that uses HPE OmniStack software in a federation.
  name: SimpliVity Hosts API
  slug: simplivity-hosts-api
- baseURL: https://management-virtual-appliance/api
  baseurl_source: declared
  description: An omnistack_cluster is a logical grouping of systems that run the HPE OmniStack software. The user defines an omnistack_cluster to efficiently share resources across the systems.
  name: SimpliVity Omnistack Clusters API
  slug: simplivity-omnistack-clusters-api
- baseURL: https://management-virtual-appliance/api
  baseurl_source: declared
  description: A policy contains backup rules that can be applied to an individual datastore or virtual_machine.
  name: SimpliVity Policies API
  slug: simplivity-policies-api
- baseURL: https://management-virtual-appliance/api
  baseurl_source: declared
  description: Includes the REST APIs that support security operations for HPE SimpliVity objects
  name: SimpliVity Security API
  slug: simplivity-security-api
- baseURL: https://management-virtual-appliance/api
  baseurl_source: declared
  description: A task is created by the system to enable a client to track state changes where a managed object moves when it is created or modified.
  name: SimpliVity Tasks API
  slug: simplivity-tasks-api
- baseURL: https://management-virtual-appliance/api
  baseurl_source: declared
  description: A virtual_machine represents a single virtual machine created within an HPE SimpliVity datastore.
  name: SimpliVity Virtual Machines API
  slug: simplivity-virtual-machines-api
artifact_total: 28
collections:
- collection_type: open
  name: HPE OmniStack REST backups API
  slug: open-simplivity-backups-api
- collection_type: open
  name: HPE OmniStack REST backups cluster_groups API
  slug: open-simplivity-cluster-groups-api
- collection_type: open
  name: HPE OmniStack REST backups datastores API
  slug: open-simplivity-datastores-api
- collection_type: open
  name: HPE OmniStack REST backups external_stores API
  slug: open-simplivity-external-stores-api
- collection_type: open
  name: HPE OmniStack REST backups hosts API
  slug: open-simplivity-hosts-api
- collection_type: open
  name: HPE OmniStack REST backups omnistack_clusters API
  slug: open-simplivity-omnistack-clusters-api
- collection_type: open
  name: HPE OmniStack REST backups policies API
  slug: open-simplivity-policies-api
- collection_type: open
  name: HPE OmniStack REST backups security API
  slug: open-simplivity-security-api
- collection_type: open
  name: HPE OmniStack REST backups tasks API
  slug: open-simplivity-tasks-api
- collection_type: open
  name: HPE OmniStack REST backups virtual_machines API
  slug: open-simplivity-virtual-machines-api
common:
- group: other
  href: https://artifacts.apis.io/simplivity/capabilities/simplivity-capability-edges.yml
  title: SimpliVity Business Capability Map
  type: CapabilityMap
  url: capabilities/simplivity-capability-edges.yml
- group: other
  title: Hewlett Packard Enterprise
  type: ParentCompany
  url: https://apis.io/providers/hewlett-packard-enterprise/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/HewlettPackard/simplivity-python/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/HewlettPackard/simplivity-python/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/HewlettPackard/simplivity-python/blob/master/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/HewlettPackard/simplivity-python/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/simplivity/security/simplivity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simplivity-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/simplivity/agentic-access/simplivity-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/simplivity-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://www.hpe.com/us/en/hpe-simplivity.html
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/HewlettPackard/simplivity-python/blob/master/README.md
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/HewlettPackard/hpe-simplivity-swagger
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HewlettPackard
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/HewlettPackard/simplivity-python
- group: build
  href: https://artifacts.apis.io/simplivity/packages/simplivity-packages.yml
  title: ''
  type: Packages
  url: packages/simplivity-packages.yml
- group: build
  href: https://artifacts.apis.io/simplivity/packages/simplivity-packages.yml
  title: ''
  type: SDKs
  url: packages/simplivity-packages.yml
- group: agent
  href: https://artifacts.apis.io/simplivity/mcp/simplivity-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/simplivity-mcp.yml
- group: agent
  href: https://artifacts.apis.io/simplivity/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/simplivity/llms/simplivity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simplivity-llms.txt
- group: other
  href: https://artifacts.apis.io/simplivity/overlays/simplivity-omnistack-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/simplivity-omnistack-overlay.yaml
- group: design
  href: https://artifacts.apis.io/simplivity/conventions/simplivity-conventions.yml
  title: ''
  type: Conventions
  url: conventions/simplivity-conventions.yml
- group: design
  href: https://artifacts.apis.io/simplivity/conformance/simplivity-conformance.yml
  title: ''
  type: Conformance
  url: conformance/simplivity-conformance.yml
- group: design
  href: https://artifacts.apis.io/simplivity/errors/simplivity-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/simplivity-problem-types.yml
- group: design
  href: https://artifacts.apis.io/simplivity/data-model/simplivity-data-model.yml
  title: ''
  type: DataModel
  url: data-model/simplivity-data-model.yml
- group: design
  href: https://artifacts.apis.io/simplivity/lifecycle/simplivity-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/simplivity-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/simplivity/lifecycle/simplivity-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/simplivity-lifecycle.yml
created: '2026-07-17'
description: SimpliVity is the hyperconverged infrastructure (HCI) pioneer acquired by Hewlett Packard Enterprise in 2017 and now shipped as HPE SimpliVity. Its data virtualization platform runs on the OmniStack software stack, delivering built-in deduplication, compression, backup, replication, and disaster recovery across VMware and Hyper-V clusters. The programmatic surface is the HPE OmniStack REST API (v1.25), which manages the key components of a SimpliVity configuration — virtual machines, backups, backup policies, datastores, hosts, clusters/omnistack_clusters, cluster groups, external stores, certificates, and long-running tasks. The API is served on-appliance by the Management Virtual Appliance (MVA) and authenticated with an OAuth2 password grant that issues read/write bearer tokens. HPE publishes first-party SDKs for Python, Go, and PowerShell plus Ansible modules on the HewlettPackard GitHub org.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/simplivity.png
layout: provider
modified: '2026-07-21'
name: SimpliVity
nav: Providers
network: true
overview: 'SimpliVity publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Backups API, Cluster Groups API, Datastores API, and 7 more. Tagged areas include Company, Big Data, Hyperconverged Infrastructure, Virtualization, and Backup.


  The SimpliVity catalog on APIs.io includes 1 Spectral governance ruleset.


  SimpliVity''s developer surface includes documentation, API reference, and 23 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: SimpliVity API Rules
  rule_count: 62
  severity_counts:
    error: 53
    hint: 0
    info: 3
    warn: 6
  slug: simplivity-rules
scopes:
- name: SimpliVity Scopes
  scope_count: 2
  slug: simplivity-scopes
  summary_line: 2 scopes · password
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: base
      contribution: 1.96
      facet: open_source
      score: 50.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.67
  coverage:
    artifact_dirs: 23
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 40.8
    developer_ergonomics: 36.6
    discoverability: 73.2
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 50.0
  previous_composite: 32.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/simplivity/simplivity-2026-09-02T155554.png
security:
- kind: authentication
  name: SimpliVity Authentication
  slug: simplivity-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: SimpliVity Domain Security
  slug: simplivity-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: Back up and restore a SimpliVity virtual machine
  slug: simplivity-backup-and-restore-vm
  url: https://artifacts.apis.io/simplivity/skills/simplivity-backup-and-restore-vm.md
- name: Create a backup policy and apply it to a VM
  slug: simplivity-manage-backup-policy
  url: https://artifacts.apis.io/simplivity/skills/simplivity-manage-backup-policy.md
- name: Provision and manage a SimpliVity datastore
  slug: simplivity-provision-datastore
  url: https://artifacts.apis.io/simplivity/skills/simplivity-provision-datastore.md
slug: simplivity
tags:
- Company
- Big Data
- Hyperconverged Infrastructure
- Virtualization
- Backup
- Disaster Recovery
- Data Center
- Storage
- Cloud Infrastructure
- HPE
website: https://www.hpe.com/us/en/hpe-simplivity.html
---
