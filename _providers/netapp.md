---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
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
    mcp_registry_listing: listed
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
  score: 24.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: NetApp Agentic Access
  operation_count: 23
  slug: netapp-agentic-access
  summary_line: 23 operations · 11 acting
api_count: 1
apis:
- description: API for managing NetApp Cloud Volumes Service in major cloud providers.
  name: NetApp Cloud Volumes Service API
  slug: netapp-cloud-volumes-service-api
- description: API for Kubernetes-native application data management.
  name: NetApp Astra Control API
  slug: netapp-astra-control-api
- description: API for object storage management with StorageGRID.
  name: NetApp StorageGRID API
  slug: netapp-storagegrid-api
- description: API for NetApp Element software and NetApp HCI storage management.
  name: NetApp Element API
  slug: netapp-element-api
- description: API for infrastructure monitoring and analytics.
  name: NetApp Cloud Insights API
  slug: netapp-cloud-insights-api
- description: REST API for automating the administration of cloud-based and on-premises storage resources managed by NetApp BlueXP, including Cloud Volumes ONTAP, on-premises ONTAP, and other BlueXP services.
  name: NetApp BlueXP Automation API
  slug: netapp-bluexp-automation-api
- description: REST API for managing and monitoring storage resources on supported NetApp storage systems, including health, performance, capacity, and event management.
  name: NetApp Active IQ Unified Manager API
  slug: netapp-active-iq-unified-manager-api
- description: API services for NetApp Active IQ Digital Advisor providing system information, storage efficiency, performance, health, and upgrade insights across your NetApp installed base.
  name: NetApp Active IQ Digital Advisor API
  slug: netapp-active-iq-digital-advisor-api
- description: REST API for automating SnapCenter data protection operations including backup, restore, and clone management for applications and databases.
  name: NetApp SnapCenter API
  slug: netapp-snapcenter-api
- description: RESTful API for managing and monitoring NetApp E-Series and EF-Series storage systems through the SANtricity Web Services Proxy.
  name: NetApp E-Series SANtricity Web Services API
  slug: netapp-e-series-santricity-web-services-api
- description: REST API for managing Azure NetApp Files resources including NetApp accounts, capacity pools, volumes, and snapshots in Microsoft Azure.
  name: Azure NetApp Files REST API
  slug: azure-netapp-files-rest-api
- description: REST API for managing ONTAP tools for VMware vSphere, enabling storage provisioning, virtual machine lifecycle management, and vSphere integration.
  name: NetApp ONTAP Tools for VMware vSphere API
  slug: netapp-ontap-tools-for-vmware-vsphere-api
- baseURL: https://cloudmanager.cloud.netapp.com
  baseurl_source: declared
  description: Operations for managing storage aggregates (local tiers)
  name: NetApp Aggregates API
  slug: netapp-aggregates-api
- baseURL: https://cloudmanager.cloud.netapp.com
  baseurl_source: declared
  description: Operations for managing ONTAP cluster configuration, nodes, licensing, and health
  name: NetApp Cluster API
  slug: netapp-cluster-api
- baseURL: https://cloudmanager.cloud.netapp.com
  baseurl_source: declared
  description: Operations for managing network interfaces, ports, and IP configuration
  name: NetApp Network API
  slug: netapp-network-api
- baseURL: https://cloudmanager.cloud.netapp.com
  baseurl_source: declared
  description: Operations for managing volume snapshots
  name: NetApp Snapshots API
  slug: netapp-snapshots-api
- baseURL: https://cloudmanager.cloud.netapp.com
  baseurl_source: declared
  description: Operations for managing storage virtual machines (SVMs / vservers)
  name: NetApp SVMs API
  slug: netapp-svms-api
- baseURL: https://cloudmanager.cloud.netapp.com
  baseurl_source: declared
  description: Operations for creating, modifying, and managing storage volumes
  name: NetApp Volumes API
  slug: netapp-volumes-api
artifact_total: 105
collections:
- collection_type: open
  name: NetApp ONTAP REST Aggregates API
  slug: open-netapp-aggregates-api
- collection_type: open
  name: NetApp ONTAP REST Aggregates Cluster API
  slug: open-netapp-cluster-api
- collection_type: open
  name: NetApp ONTAP REST Aggregates Network API
  slug: open-netapp-network-api
- collection_type: open
  name: NetApp ONTAP REST API
  slug: open-netapp-ontap
- collection_type: open
  name: NetApp ONTAP REST Aggregates Snapshots API
  slug: open-netapp-snapshots-api
- collection_type: open
  name: NetApp ONTAP REST Aggregates SVMs API
  slug: open-netapp-svms-api
- collection_type: open
  name: NetApp ONTAP REST Aggregates Volumes API
  slug: open-netapp-volumes-api
common:
- group: agent
  href: https://artifacts.apis.io/netapp/well-known/netapp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/netapp-well-known.yml
- group: design
  href: https://artifacts.apis.io/netapp/rules/netapp-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/netapp-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/netapp/rules/netapp-rules.yml
  title: ''
  type: Spectral
  url: rules/netapp-rules.yml
- group: design
  href: https://artifacts.apis.io/netapp/rules/netapp-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/netapp-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/netapp/json-ld/netapp-ontap-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/netapp-ontap-context.jsonld
- group: design
  href: https://artifacts.apis.io/netapp/vocabulary/netapp-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/netapp-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/netapp/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/netapp/data-model/netapp-data-model.yml
  title: ''
  type: DataModel
  url: data-model/netapp-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.netapp.com/
- group: design
  href: https://artifacts.apis.io/netapp/errors/netapp-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/netapp-problem-types.yml
- group: design
  href: https://artifacts.apis.io/netapp/conformance/netapp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/netapp-conformance.yml
- group: other
  href: https://artifacts.apis.io/netapp/hosts/netapp-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/netapp-hosts.yml
- group: build
  href: https://artifacts.apis.io/netapp/integrations/netapp-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/netapp-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/netapp/vendors/netapp-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/netapp-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/netapp/plans/netapp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/netapp-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/netapp/rate-limits/netapp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/netapp-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/netapp/finops/netapp-finops.yml
  title: ''
  type: FinOps
  url: finops/netapp-finops.yml
- group: company
  title: ''
  type: Website
  url: https://netapp.com
- group: other
  href: https://artifacts.apis.io/netapp/capabilities/netapp-capability-edges.yml
  title: NetApp Business Capability Map
  type: X-CapabilityMap
  url: capabilities/netapp-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/NetApp/ontap-rest-python/issues
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/NetApp/ontap-rest-python/blob/master/CONTRIBUTING.md
- group: commercial
  title: BSD-3-Clause
  type: License
  url: https://github.com/NetApp/ontap-rest-python/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/netapp/agentic-access/netapp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/netapp-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/netapp/security/netapp-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/netapp-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/netapp/security/netapp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/netapp-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/netapp/authentication/netapp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/netapp-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/netapp
- group: start
  title: ''
  type: DeveloperPortal
  url: https://devnet.netapp.com/
- group: operate
  title: ''
  type: Support
  url: https://www.netapp.com/support-and-training/
- group: company
  title: ''
  type: Blog
  url: https://netapp.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NetApp
- group: company
  title: ''
  type: Blog
  url: https://blog.netapp.com/
- group: other
  title: ''
  type: Features
  url: https://www.netapp.com/data-management/
- group: other
  title: ''
  type: UseCases
  url: https://www.netapp.com/solutions/
- group: build
  title: ''
  type: Integrations
  url: https://bluexp.netapp.com/
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/NetApp/mcp
- group: commercial
  href: https://artifacts.apis.io/netapp/terms/netapp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/netapp-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/netapp/data-license/netapp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/netapp-data-license.yml
coverage:
  detail: Documentation pages return 403, indicating authentication is required to access API references.
  evidence:
  - status: 403
    url: https://docs.netapp.com/us-en/active-iq-unified-manager/api-automation/concept_rest_api_access_and_authentication_in_um_apis.html
  reason: auth-required
  state: gated
created: '2024'
description: NetApp provides a comprehensive suite of data services and storage management solutions, enabling enterprises to manage cloud volumes, Kubernetes-native data protection, object storage, and on‑premises infrastructure through a range of REST and JSON‑RPC APIs. Their platform spans Cloud Volumes Service, Astra Control, StorageGRID, BlueXP Automation, Active IQ, SnapCenter and more, offering automation, monitoring, and analytics across hybrid‑cloud environments.
examples:
- key_count: 8
  name: NetApp Ontap Aggregate Example
  slug: netapp-ontap-aggregate-example
- key_count: 2
  name: NetApp Ontap Aggregate Reference Example
  slug: netapp-ontap-aggregate-reference-example
- key_count: 10
  name: NetApp Ontap Cluster Example
  slug: netapp-ontap-cluster-example
- key_count: 8
  name: NetApp Ontap Cluster Node Example
  slug: netapp-ontap-cluster-node-example
- key_count: 2
  name: NetApp Ontap Cluster Node Reference Example
  slug: netapp-ontap-cluster-node-reference-example
- key_count: 2
  name: NetApp Ontap Collection Links Example
  slug: netapp-ontap-collection-links-example
- key_count: 1
  name: NetApp Ontap Error Response Example
  slug: netapp-ontap-error-response-example
- key_count: 2
  name: NetApp Ontap Job Link Example
  slug: netapp-ontap-job-link-example
- key_count: 4
  name: NetApp Ontap License Example
  slug: netapp-ontap-license-example
- key_count: 8
  name: NetApp Ontap Network Interface Example
  slug: netapp-ontap-network-interface-example
- key_count: 1
  name: NetApp Ontap Self Link Example
  slug: netapp-ontap-self-link-example
- key_count: 8
  name: NetApp Ontap Snapshot Example
  slug: netapp-ontap-snapshot-example
- key_count: 18
  name: NetApp Ontap Svm Example
  slug: netapp-ontap-svm-example
- key_count: 2
  name: NetApp Ontap Svm Reference Example
  slug: netapp-ontap-svm-reference-example
- key_count: 19
  name: NetApp Ontap Volume Example
  slug: netapp-ontap-volume-example
- key_count: 2
  name: NetApp Ontap Volume Reference Example
  slug: netapp-ontap-volume-reference-example
finops:
- has_sources: true
  method: generated
  name: NetApp Finops
  primary_unit: ''
  service_category: Storage + Data Management
  slug: netapp-finops
  template: false
image: https://www.netapp.com/media/na_logo_black_rgb_reg-mark_tcm19-21014.jpg
json_schemas:
- name: Aggregate
  property_count: 10
  slug: netapp-aggregate
- name: AggregateReference
  property_count: 3
  slug: netapp-aggregatereference
- name: Cluster
  property_count: 11
  slug: netapp-cluster
- name: ClusterNode
  property_count: 9
  slug: netapp-clusternode
- name: ClusterNodeReference
  property_count: 3
  slug: netapp-clusternodereference
- name: CollectionLinks
  property_count: 2
  slug: netapp-collectionlinks
- name: ErrorResponse
  property_count: 1
  slug: netapp-errorresponse
- name: JobLink
  property_count: 2
  slug: netapp-joblink
- name: License
  property_count: 5
  slug: netapp-license
- name: NetworkInterface
  property_count: 10
  slug: netapp-networkinterface
- name: AggregateReference
  property_count: 2
  slug: netapp-ontap-aggregate-reference
- name: Aggregate
  property_count: 8
  slug: netapp-ontap-aggregate
- name: ClusterNodeReference
  property_count: 2
  slug: netapp-ontap-cluster-node-reference
- name: ClusterNode
  property_count: 8
  slug: netapp-ontap-cluster-node
- name: Cluster
  property_count: 10
  slug: netapp-ontap-cluster
- name: CollectionLinks
  property_count: 2
  slug: netapp-ontap-collection-links
- name: ErrorResponse
  property_count: 1
  slug: netapp-ontap-error-response
- name: JobLink
  property_count: 2
  slug: netapp-ontap-job-link
- name: License
  property_count: 4
  slug: netapp-ontap-license
- name: NetworkInterface
  property_count: 8
  slug: netapp-ontap-network-interface
- name: SelfLink
  property_count: 1
  slug: netapp-ontap-self-link
- name: Snapshot
  property_count: 8
  slug: netapp-ontap-snapshot
- name: SvmReference
  property_count: 2
  slug: netapp-ontap-svm-reference
- name: Svm
  property_count: 18
  slug: netapp-ontap-svm
- name: VolumeReference
  property_count: 2
  slug: netapp-ontap-volume-reference
- name: Volume
  property_count: 19
  slug: netapp-ontap-volume
- name: SelfLink
  property_count: 1
  slug: netapp-selflink
- name: Snapshot
  property_count: 10
  slug: netapp-snapshot
- name: Svm
  property_count: 19
  slug: netapp-svm
- name: SvmReference
  property_count: 3
  slug: netapp-svmreference
- name: NetApp ONTAP Volume
  property_count: 21
  slug: netapp-volume
- name: VolumeReference
  property_count: 3
  slug: netapp-volumereference
json_structures:
- name: NetApp Ontap Aggregate Reference Structure
  property_count: 2
  slug: netapp-ontap-aggregate-reference-structure
- name: NetApp Ontap Aggregate Structure
  property_count: 8
  slug: netapp-ontap-aggregate-structure
- name: NetApp Ontap Cluster Node Reference Structure
  property_count: 2
  slug: netapp-ontap-cluster-node-reference-structure
- name: NetApp Ontap Cluster Node Structure
  property_count: 8
  slug: netapp-ontap-cluster-node-structure
- name: NetApp Ontap Cluster Structure
  property_count: 10
  slug: netapp-ontap-cluster-structure
- name: NetApp Ontap Collection Links Structure
  property_count: 2
  slug: netapp-ontap-collection-links-structure
- name: NetApp Ontap Error Response Structure
  property_count: 1
  slug: netapp-ontap-error-response-structure
- name: NetApp Ontap Job Link Structure
  property_count: 2
  slug: netapp-ontap-job-link-structure
- name: NetApp Ontap License Structure
  property_count: 4
  slug: netapp-ontap-license-structure
- name: NetApp Ontap Network Interface Structure
  property_count: 8
  slug: netapp-ontap-network-interface-structure
- name: NetApp Ontap Self Link Structure
  property_count: 1
  slug: netapp-ontap-self-link-structure
- name: NetApp Ontap Snapshot Structure
  property_count: 8
  slug: netapp-ontap-snapshot-structure
- name: NetApp Ontap Svm Reference Structure
  property_count: 2
  slug: netapp-ontap-svm-reference-structure
- name: NetApp Ontap Svm Structure
  property_count: 18
  slug: netapp-ontap-svm-structure
- name: NetApp Ontap Volume Reference Structure
  property_count: 2
  slug: netapp-ontap-volume-reference-structure
- name: NetApp Ontap Volume Structure
  property_count: 19
  slug: netapp-ontap-volume-structure
- name: NetApp Structure
  property_count: 0
  slug: netapp-structure
jsonld:
- class_count: 0
  name: Netapp Context
  property_count: 8
  slug: netapp-context
- class_count: 0
  name: Netapp Ontap Context
  property_count: 0
  slug: netapp-ontap-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-09-16'
name: NetApp
nav: Providers
network: true
overview: 'NetApp publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Aggregates API, Cluster API, Network API, and 15 more. Tagged areas include Cloud, Data Management, Hybrid Cloud, Infrastructure, and Storage.


  The NetApp catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  NetApp''s developer surface includes authentication, support, engineering blog, and 35 more developer resources.'
plans:
- name: NetApp Plans Pricing
  plan_count: 7
  slug: netapp-plans-pricing
press:
- date: ''
  title: AI infrastructure and data management
  url: https://www.netapp.com/artificial-intelligence/
- date: ''
  title: Press Releases - News and Information
  url: https://www.netapp.com/newsroom/press-releases/
- date: ''
  title: Unleash AI innovation with your data with the ...
  url: https://www.netapp.com/video/ofx1pmmqag8/unleash-ai-innovation-with-your-data-with-the-netapp-platform/
- date: ''
  title: Data Storage and Cloud Storage Newsroom
  url: https://www.netapp.com/newsroom/
- date: ''
  title: AI in the wild | Watts the Future
  url: https://www.netapp.com/video/tM47Foy3L_U/ai-in-the-wild-watts-the-future/
random_paper: 8
rate_limits:
- limit_count: 4
  name: NetApp Rate Limits
  slug: netapp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: NetApp — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: netapp-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 116
  extends:
  - spectral:oas
  name: NetApp API Rules
  rule_count: 75
  severity_counts:
    error: 72
    hint: 0
    info: 2
    warn: 1
  slug: netapp-rules
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: NetApp API Rules
  rule_count: 15
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 6
  slug: netapp-spectral-rules
score:
  band: developing
  composite: 44.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    - against: base
      contribution: -2.15
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.96
  coverage:
    artifact_dirs: 35
    catalog_earned: 62.4
    catalog_earned_first_party: 0.0
    catalog_gap: 52.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 31.8
    contract_quality: 68.1
    developer_ergonomics: 52.9
    discoverability: 66.1
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 25.0
  previous_composite: 44.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/netapp/netapp-2026-06-20T190143.png
security:
- kind: authentication
  name: NetApp Authentication
  slug: netapp-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: NetApp Domain Security
  slug: netapp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: NetApp Trust Center
  slug: netapp-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR, FIPS 140
skill_count: 2
skills:
- name: netapp-create-and-retrieve-aggregate
  slug: netapp-create-and-retrieve-aggregate
  url: https://artifacts.apis.io/netapp/skills/netapp-create-and-retrieve-aggregate.md
- name: netapp-snapshots-create-and-list
  slug: netapp-snapshots-create-and-list
  url: https://artifacts.apis.io/netapp/skills/netapp-snapshots-create-and-list.md
slug: netapp
tags:
- Cloud
- Data Management
- Hybrid Cloud
- Infrastructure
- Storage
- Fortune 500
website: https://netapp.com
---
