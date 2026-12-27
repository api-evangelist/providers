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
  try_now: false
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Apache CloudStack Agentic Access
  operation_count: 8
  slug: apache-cloudstack-agentic-access
  summary_line: 8 operations
api_count: 4
apis:
- baseURL: http://localhost:8080/client/api
  baseurl_source: declared
  description: Network and IP address management operations.
  name: Apache CloudStack Networks API
  slug: apache-cloudstack-networks-api
- baseURL: http://localhost:8080/client/api
  baseurl_source: declared
  description: Virtual machine lifecycle management operations.
  name: Apache CloudStack Virtual Machines API
  slug: apache-cloudstack-virtual-machines-api
- baseURL: http://localhost:8080/client/api
  baseurl_source: declared
  description: Volume and snapshot storage management operations.
  name: Apache CloudStack Volumes API
  slug: apache-cloudstack-volumes-api
- baseURL: http://localhost:8080/client/api
  baseurl_source: declared
  description: Zone and availability zone management operations.
  name: Apache CloudStack Zones API
  slug: apache-cloudstack-zones-api
artifact_total: 57
collections:
- collection_type: postman
  name: Apache CloudStack Networks API
  slug: postman-apache-cloudstack-networks-api
- collection_type: postman
  name: Apache CloudStack Networks Virtual Machines API
  slug: postman-apache-cloudstack-virtual-machines-api
- collection_type: postman
  name: Apache CloudStack Networks Volumes API
  slug: postman-apache-cloudstack-volumes-api
- collection_type: postman
  name: Apache CloudStack Networks Zones API
  slug: postman-apache-cloudstack-zones-api
- collection_type: open
  name: Apache CloudStack Networks API
  slug: open-apache-cloudstack-networks-api
- collection_type: open
  name: Apache CloudStack Networks Virtual Machines API
  slug: open-apache-cloudstack-virtual-machines-api
- collection_type: open
  name: Apache CloudStack Networks Volumes API
  slug: open-apache-cloudstack-volumes-api
- collection_type: open
  name: Apache CloudStack Networks Zones API
  slug: open-apache-cloudstack-zones-api
common:
- group: commercial
  href: https://artifacts.apis.io/apache-cloudstack/plans/apache-cloudstack-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-cloudstack-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-cloudstack/rate-limits/apache-cloudstack-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-cloudstack-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-cloudstack/finops/apache-cloudstack-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-cloudstack-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/apache/cloudstack/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/apache/cloudstack/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/.github/blob/main/.github/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/apache/cloudstack/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apache/cloudstack/blob/main/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/apache-cloudstack/overview
- group: agent
  href: https://artifacts.apis.io/apache-cloudstack/agentic-access/apache-cloudstack-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apache-cloudstack-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apache-cloudstack/security/apache-cloudstack-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-cloudstack-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-cloudstack/security/apache-cloudstack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-cloudstack-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/apache-cloudstack/authentication/apache-cloudstack-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apache-cloudstack-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/apachecloudstack
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/cloudstack
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cloudstack.apache.org/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cloudstack.apache.org/en/latest/installguide/
- group: operate
  title: ''
  type: Support
  url: https://cloudstack.apache.org/community/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apache.org/licenses/
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/apache/cloudstack/releases
- group: design
  href: https://artifacts.apis.io/apache-cloudstack/rules/apache-cloudstack-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/apache-cloudstack-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/apache-cloudstack/vocabulary/apache-cloudstack-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/apache-cloudstack-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/apache-cloudstack/terms/apache-cloudstack-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apache-cloudstack-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/apache-cloudstack/data-license/apache-cloudstack-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apache-cloudstack-data-license.yml
created: '2026-03-16'
description: Apache CloudStack is an open-source cloud computing platform developed by the Apache Software Foundation for creating, managing, and deploying infrastructure cloud services. It provides a comprehensive IaaS platform supporting multiple hypervisors (KVM, VMware vSphere, XenServer) and a rich API for programmatic cloud resource management. CloudStack is used by service providers and enterprises to build public, private, and hybrid cloud environments with virtual machine management, networking, storage, and multi-tenancy features.
examples:
- key_count: 6
  name: Cloudstack Api Network Example
  slug: cloudstack-api-network-example
- key_count: 10
  name: Cloudstack Api Virtual Machine Example
  slug: cloudstack-api-virtual-machine-example
- key_count: 5
  name: Cloudstack Api Zone Example
  slug: cloudstack-api-zone-example
features:
- description: Full VM lifecycle management including deploy, start, stop, reboot, migrate, and destroy across multiple hypervisors.
  name: Virtual Machine Management
- description: Support for KVM, VMware vSphere, XenServer, and Hyper-V hypervisors within a single CloudStack deployment.
  name: Multi-Hypervisor Support
- description: Advanced networking with isolated networks, shared networks, VLANs, VPNs, and software-defined networking.
  name: Network Management
- description: Primary and secondary storage management with volume snapshots, templates, and ISOs.
  name: Storage Management
- description: Account and domain hierarchy for isolating resources between tenants, departments, and organizations.
  name: Multi-Tenancy
- description: Long-running operations return async job IDs that can be polled for completion status.
  name: Asynchronous API
- description: Stateful firewall rules for controlling inbound and outbound traffic to virtual machines.
  name: Security Groups
- description: Automatic scaling of VM instances in response to load conditions using configurable policies.
  name: Auto Scaling
- description: Comprehensive query-parameter-based REST API with HMAC-SHA1 authentication for programmatic cloud management.
  name: REST API
- description: Web-based management console for administrators and users to manage cloud resources visually.
  name: CloudStack UI
finops:
- has_sources: false
  method: generated
  name: Apache CloudStack Finops
  primary_unit: request
  service_category: API
  slug: apache-cloudstack-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-cloudstack.png
integrations:
- description: KVM hypervisor support for Linux-based compute clusters in CloudStack zones.
  name: KVM
- description: VMware vSphere integration for managing ESXi hosts and vCenter clusters via CloudStack.
  name: VMware vSphere
- description: Integration with Apache Cloudbridge for hybrid cloud connectivity between CloudStack and AWS.
  name: Apache Cloudbridge
- description: Ceph distributed storage integration for primary storage in CloudStack deployments.
  name: Ceph
- description: OpenDaylight SDN controller integration for software-defined networking in CloudStack.
  name: OpenDaylight
- description: HashiCorp Terraform CloudStack provider for infrastructure-as-code provisioning.
  name: Terraform
- description: Ansible CloudStack modules for automating VM provisioning and cloud management tasks.
  name: Ansible
json_schemas:
- name: AsyncJobResponse
  property_count: 2
  slug: cloudstack-api-async-job-response
- name: Network
  property_count: 6
  slug: cloudstack-api-network
- name: VirtualMachine
  property_count: 10
  slug: cloudstack-api-virtual-machine
- name: Volume
  property_count: 6
  slug: cloudstack-api-volume
- name: Zone
  property_count: 5
  slug: cloudstack-api-zone
json_structures:
- name: Cloudstack Api Async Job Response Structure
  property_count: 0
  slug: cloudstack-api-async-job-response-structure
- name: Cloudstack Api Network Structure
  property_count: 0
  slug: cloudstack-api-network-structure
- name: Cloudstack Api Virtual Machine Structure
  property_count: 0
  slug: cloudstack-api-virtual-machine-structure
- name: Cloudstack Api Volume Structure
  property_count: 0
  slug: cloudstack-api-volume-structure
- name: Cloudstack Api Zone Structure
  property_count: 0
  slug: cloudstack-api-zone-structure
jsonld:
- class_count: 6
  name: Apache Cloudstack Context
  property_count: 21
  slug: apache-cloudstack-context
layout: provider
modified: '2026-05-19'
name: Apache CloudStack
nav: Providers
network: true
overview: 'Apache CloudStack is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Networks API, Virtual Machines API, Volumes API, and 1 more. Tagged areas include Apache, Cloud, Infrastructure-as-a-Service, Infrastructure, and Open Source.


  The Apache CloudStack catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Apache CloudStack''s developer surface includes authentication, documentation, getting-started guide, support, changelog, and 21 more developer resources.'
plans:
- name: Apache CloudStack Plans Pricing
  plan_count: 3
  slug: apache-cloudstack-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 5
  name: Apache CloudStack Rate Limits
  slug: apache-cloudstack-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Apache CloudStack — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: apache-cloudstack-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 60
  extends:
  - spectral:oas
  name: Apache CloudStack API Rules
  rule_count: 19
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 15
  slug: apache-cloudstack-spectral-rules
score:
  band: developing
  composite: 40.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.14
      facet: regulatory
      mean: 15.1
      score: 29.4
      weight: 0.15
    - against: base
      contribution: 6.89
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 31.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.17
  coverage:
    artifact_dirs: 21
    catalog_earned: 61.0
    catalog_earned_first_party: 0.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 27.3
    contract_quality: 23.9
    developer_ergonomics: 33.7
    discoverability: 62.5
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 40.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 5
      marker_coverage: 100.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/apache-cloudstack/apache-cloudstack-2026-06-20T172047.png
security:
- kind: authentication
  name: Apache CloudStack Authentication
  slug: apache-cloudstack-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Apache CloudStack Domain Security
  slug: apache-cloudstack-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache CloudStack Vulnerability Disclosure
  slug: apache-cloudstack-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-cloudstack
tags:
- Apache
- Cloud
- Infrastructure-as-a-Service
- Infrastructure
- Open Source
- Virtualization
use_cases:
- description: Build and operate public IaaS clouds for service providers offering compute, storage, and networking.
  name: Public Cloud Infrastructure
- description: Deploy private clouds for enterprise organizations needing isolated, on-premises infrastructure.
  name: Private Enterprise Cloud
- description: Extend on-premises CloudStack clouds to public cloud providers for burst capacity and disaster recovery.
  name: Hybrid Cloud Orchestration
- description: Host multi-tenant virtual server environments for managed service providers and resellers.
  name: Managed Service Provider Hosting
- description: Provision self-service development and testing environments on demand for engineering teams.
  name: Development and Test Environments
website: https://www.apache.org/
---
