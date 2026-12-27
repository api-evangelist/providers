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
    agent_skills: partial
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
    openapi_examples: false
    operation_distinctiveness: mostly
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
  score: 18.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 1
  name: Broadcom Agentic Access
  operation_count: 51
  slug: broadcom-agentic-access
  summary_line: 51 operations · 22 acting · 1 human-in-the-loop
api_count: 3
apis:
- baseURL: https://{instance}.wavefront.com/api/v2
  baseurl_source: declared
  description: Alert management
  name: Broadcom Alerts API
  phrasing_intents:
  - id: listAlerts
    intent: List all alerts
    question: Which alerts are firing right now?
  - id: createAlert
    intent: Create an alert
    question: How do I create a new alert that fires when a metric crosses a threshold?
  - id: getAlert
    intent: Get an alert
    question: What condition and severity does a specific alert have?
  - id: updateAlert
    intent: Update an alert
    question: Can I change the condition of an existing alert?
  - id: deleteAlert
    intent: Delete an alert
    question: How do I delete an alert I no longer need?
  phrasing_ops: 5
  slug: broadcom-alerts-api
- baseURL: https://{instance}.wavefront.com/api/v2
  baseurl_source: declared
  description: API token management
  name: Broadcom API Tokens API
  phrasing_intents:
  - id: listApiTokens
    intent: List my API tokens
    question: Which API tokens have I created?
  - id: createApiToken
    intent: Create an API token
    question: How do I generate a new API token?
  phrasing_ops: 2
  slug: broadcom-api-tokens-api
- baseURL: https://{sddc-manager}/v1
  baseurl_source: declared
  description: Token-based authentication
  name: Broadcom Authentication API
  phrasing_intents:
  - id: getToken
    intent: Get an access token
    question: How do I get an access token to call the VMware Cloud Foundation API?
  phrasing_ops: 1
  slug: broadcom-authentication-api
- baseURL: https://{vcenter}/api
  baseurl_source: declared
  description: Content library management
  name: Broadcom Content Library API
  phrasing_intents:
  - id: listContentLibraries
    intent: List content libraries
    question: Which content libraries exist in my content library service?
  phrasing_ops: 1
  slug: broadcom-content-library-api
- baseURL: https://{instance}.wavefront.com/api/v2
  baseurl_source: declared
  description: Dashboard management
  name: Broadcom Dashboards API
  phrasing_intents:
  - id: listDashboards
    intent: List dashboards
    question: Which dashboards do I have access to?
  - id: createDashboard
    intent: Create a dashboard
    question: How do I create a new dashboard?
  - id: getDashboard
    intent: Get a dashboard
    question: What sections and tags does a particular dashboard have?
  - id: updateDashboard
    intent: Update a dashboard
    question: How do I rename an existing dashboard?
  - id: deleteDashboard
    intent: Delete a dashboard
    question: How do I delete a dashboard I no longer need?
  phrasing_ops: 5
  slug: broadcom-dashboards-api
- baseURL: https://{vcenter}/api
  baseurl_source: declared
  description: Operations for managing datastores
  name: Broadcom Datastores API
  phrasing_intents:
  - id: listDatastores
    intent: List datastores in vCenter
    question: Which datastores are available in my vCenter Server?
  phrasing_ops: 1
  slug: broadcom-datastores-api
- baseURL: https://{instance}.wavefront.com/api/v2
  baseurl_source: declared
  description: Event management
  name: Broadcom Events API
  phrasing_intents:
  - id: listEvents
    intent: List events
    question: What events have been recorded in my application?
  - id: createEvent
    intent: Create an event
    question: How do I record a custom event in my application?
  phrasing_ops: 2
  slug: broadcom-events-api
- baseURL: https://{sddc-manager}/v1
  baseurl_source: declared
  description: Network pool management
  name: Broadcom Network Pools API
  phrasing_intents:
  - id: listNetworkPools
    intent: List network pools
    question: Which network pools are configured in my SDDC?
  - id: createNetworkPool
    intent: Create a network pool
    question: How do I add a new IP address pool for my networks?
  phrasing_ops: 2
  slug: broadcom-network-pools-api
- baseURL: https://{vcenter}/api
  baseurl_source: declared
  description: Operations for managing networks
  name: Broadcom Networks API
  phrasing_intents:
  - id: listNetworks
    intent: List networks in vCenter
    question: Which networks exist in my vCenter Server?
  phrasing_ops: 1
  slug: broadcom-networks-api
- baseURL: https://{instance}.wavefront.com/api/v2
  baseurl_source: declared
  description: Proxy management
  name: Broadcom Proxies API
  phrasing_intents:
  - id: listProxies
    intent: List registered proxies
    question: Which proxies are registered with the service?
  - id: getProxy
    intent: Get a proxy's details
    question: What are the details of one proxy?
  - id: deleteProxy
    intent: Delete a proxy
    question: How do I remove a proxy?
  phrasing_ops: 3
  slug: broadcom-proxies-api
- baseURL: https://{instance}.wavefront.com/api/v2
  baseurl_source: declared
  description: Query metrics data
  name: Broadcom Query API
  phrasing_intents:
  - id: queryMetrics
    intent: Query metrics over a time range
    question: How do I get metric values for a time range?
  phrasing_ops: 1
  slug: broadcom-query-api
- baseURL: https://{vcenter}/api
  baseurl_source: declared
  description: Session management operations
  name: Broadcom Session API
  phrasing_intents:
  - id: createSession
    intent: Log in to vSphere Automation
    question: How do I authenticate with vSphere Automation?
  - id: deleteSession
    intent: Log out of vSphere Automation
    question: How do I end my vSphere Automation session?
  phrasing_ops: 2
  slug: broadcom-session-api
- baseURL: https://{instance}.wavefront.com/api/v2
  baseurl_source: declared
  description: Source management
  name: Broadcom Sources API
  phrasing_intents:
  - id: listSources
    intent: List sources
    question: Which sources are sending data into my account?
  - id: getSource
    intent: Get a source
    question: How do I look up one source by ID?
  phrasing_ops: 2
  slug: broadcom-sources-api
- baseURL: https://{vcenter}/api
  baseurl_source: declared
  description: Tag management and association operations
  name: Broadcom Tagging API
  phrasing_intents:
  - id: attachTag
    intent: Attach a tag to an object
    question: How do I tag a VM or folder so it shows up in reports?
  phrasing_ops: 1
  slug: broadcom-tagging-api
- baseURL: https://{sddc-manager}/v1
  baseurl_source: declared
  description: Asynchronous task monitoring
  name: Broadcom Tasks API
  phrasing_intents:
  - id: listTasks
    intent: List SDDC tasks
    question: Which SDDC tasks are still running?
  - id: getTask
    intent: Get an SDDC task
    question: What is the status of a specific SDDC task?
  phrasing_ops: 2
  slug: broadcom-tasks-api
- baseURL: https://{sddc-manager}/v1
  baseurl_source: declared
  description: System upgrade management
  name: Broadcom Upgrades API
  phrasing_intents:
  - id: listUpgrades
    intent: List available VCF system upgrades
    question: Which VMware Cloud Foundation upgrades are available for my system?
  phrasing_ops: 1
  slug: broadcom-upgrades-api
- baseURL: https://{vcenter}/api
  baseurl_source: declared
  description: Operations for managing virtual machines
  name: Broadcom Virtual Machines API
  phrasing_intents:
  - id: listVMs
    intent: List virtual machines
    question: Which VMs are running in my vCenter inventory?
  - id: createVM
    intent: Create a virtual machine
    question: How do I create a new VM with a specific guest OS and placement?
  - id: getVM
    intent: Get a virtual machine's details
    question: What are the configuration details of a specific VM?
  - id: deleteVM
    intent: Delete a virtual machine
    question: How do I delete a VM I no longer need?
  - id: getVMPowerState
    intent: Get a VM's power state
    question: Is a particular VM powered on or off?
  - id: powerOnVM
    intent: Power on a virtual machine
    question: How do I power on a VM that is currently off?
  - id: powerOffVM
    intent: Power off a virtual machine
    question: How do I shut down a VM that is running?
  phrasing_ops: 7
  slug: broadcom-virtual-machines-api
- baseURL: https://{sddc-manager}/v1
  baseurl_source: declared
  description: Workload domain lifecycle management
  name: Broadcom Workload Domains API
  phrasing_intents:
  - id: listDomains
    intent: List workload domains
    question: Which workload domains exist in my SDDC?
  - id: createDomain
    intent: Create a workload domain
    question: How do I create a new workload domain with vCenter and compute specs?
  - id: getDomain
    intent: Get a workload domain
    question: What are the details of one workload domain?
  - id: deleteDomain
    intent: Delete a workload domain
    question: How do I delete a workload domain?
  phrasing_ops: 4
  slug: broadcom-workload-domains-api
- baseURL: https://{instance}.wavefront.com/api/v2
  baseurl_source: declared
  description: Cluster management
  name: Broadcom Clusters API
  phrasing_intents:
  - id: listClusters
    intent: List all clusters
    question: Which clusters exist in my SDDC?
  - id: getCluster
    intent: Get a cluster's details
    question: What are the details of one cluster?
  - id: updateCluster
    intent: Expand or shrink a cluster
    question: How do I expand a cluster by adding hosts?
  - id: listClusters
    intent: List vCenter clusters
    question: Which clusters does my vCenter have?
  phrasing_ops: 4
  slug: broadcom-clusters-api
- baseURL: https://{instance}.wavefront.com/api/v2
  baseurl_source: declared
  description: ESXi host management
  name: Broadcom Hosts API
  phrasing_intents:
  - id: listHosts
    intent: List all commissioned hosts
    question: What hosts has SDDC Manager already commissioned for my environment?
  - id: commissionHosts
    intent: Commission hosts for VCF
    question: How do I commission new hosts into VMware Cloud Foundation?
  - id: getHost
    intent: Get a host's details
    question: What are the details of a specific host?
  - id: listHosts
    intent: List commissioned hosts
    question: Which hosts are commissioned in my SDDC?
  phrasing_ops: 4
  slug: broadcom-hosts-api
artifact_total: 64
collections:
- collection_type: open
  name: Broadcom Operations for Applications REST Alerts API
  slug: open-broadcom-alerts-api
- collection_type: open
  name: Broadcom Operations for Applications REST Alerts API Tokens API
  slug: open-broadcom-api-tokens-api
- collection_type: open
  name: Broadcom Operations for Applications REST Alerts Authentication API
  slug: open-broadcom-authentication-api
- collection_type: open
  name: Broadcom Operations for Applications REST Alerts Clusters API
  slug: open-broadcom-clusters-api
- collection_type: open
  name: Broadcom Operations for Applications REST Alerts Content Library API
  slug: open-broadcom-content-library-api
- collection_type: open
  name: Broadcom Operations for Applications REST Alerts Dashboards API
  slug: open-broadcom-dashboards-api
- collection_type: open
  name: Broadcom Operations for Applications REST Alerts Datastores API
  slug: open-broadcom-datastores-api
- collection_type: open
  name: Broadcom Operations for Applications REST Alerts Events API
  slug: open-broadcom-events-api
- collection_type: open
  name: Broadcom Operations for Applications REST Alerts Hosts API
  slug: open-broadcom-hosts-api
- collection_type: open
  name: Broadcom Operations for Applications REST Alerts Network Pools API
  slug: open-broadcom-network-pools-api
- collection_type: open
  name: Broadcom Operations for Applications REST Alerts Networks API
  slug: open-broadcom-networks-api
- collection_type: open
  name: Broadcom Operations for Applications REST API
  slug: open-broadcom-operations-for-applications
- collection_type: open
  name: Broadcom Operations for Applications REST Alerts Proxies API
  slug: open-broadcom-proxies-api
- collection_type: open
  name: Broadcom Operations for Applications REST Alerts Query API
  slug: open-broadcom-query-api
- collection_type: open
  name: Broadcom Operations for Applications REST Alerts Session API
  slug: open-broadcom-session-api
- collection_type: open
  name: Broadcom Operations for Applications REST Alerts Sources API
  slug: open-broadcom-sources-api
- collection_type: open
  name: Broadcom Operations for Applications REST Alerts Tagging API
  slug: open-broadcom-tagging-api
- collection_type: open
  name: Broadcom Operations for Applications REST Alerts Tasks API
  slug: open-broadcom-tasks-api
- collection_type: open
  name: Broadcom Operations for Applications REST Alerts Upgrades API
  slug: open-broadcom-upgrades-api
- collection_type: open
  name: Broadcom Operations for Applications REST Alerts Virtual Machines API
  slug: open-broadcom-virtual-machines-api
- collection_type: open
  name: Broadcom VMware Cloud Foundation API
  slug: open-broadcom-vmware-cloud-foundation
- collection_type: open
  name: Broadcom vSphere Automation API
  slug: open-broadcom-vsphere-automation
- collection_type: open
  name: Broadcom Operations for Applications REST Alerts Workload Domains API
  slug: open-broadcom-workload-domains-api
common:
- group: agent
  href: https://artifacts.apis.io/broadcom/llms/broadcom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/broadcom-llms.txt
- group: build
  href: https://artifacts.apis.io/broadcom/packages/broadcom-packages.yml
  title: ''
  type: SDKs
  url: packages/broadcom-packages.yml
- group: build
  href: https://artifacts.apis.io/broadcom/packages/broadcom-packages.yml
  title: ''
  type: Packages
  url: packages/broadcom-packages.yml
- group: build
  href: https://artifacts.apis.io/broadcom/integrations/broadcom-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/broadcom-integration-edges.yml
- group: auth
  title: ''
  type: Security
  url: https://www.broadcom.com/products/mainframe/security
- group: other
  title: ''
  type: Leadership
  url: https://www.broadcom.com/products/cybersecurity/endpoint/management/it-management-suite
- group: commercial
  href: https://artifacts.apis.io/broadcom/finops/broadcom-finops.yml
  title: ''
  type: FinOps
  url: finops/broadcom-finops.yml
- group: operate
  href: https://artifacts.apis.io/broadcom/rate-limits/broadcom-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/broadcom-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/broadcom/plans/broadcom-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/broadcom-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/broadcom/rules/broadcom-rules.yml
  title: ''
  type: Spectral
  url: rules/broadcom-rules.yml
- group: design
  href: https://artifacts.apis.io/broadcom/rules/broadcom-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/broadcom-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/broadcom/vocabulary/broadcom-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/broadcom-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/broadcom/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/broadcom/data-model/broadcom-data-model.yml
  title: ''
  type: DataModel
  url: data-model/broadcom-data-model.yml
- group: design
  href: https://artifacts.apis.io/broadcom/conventions/broadcom-conventions.yml
  title: ''
  type: Conventions
  url: conventions/broadcom-conventions.yml
- group: operate
  href: https://artifacts.apis.io/broadcom/lifecycle/broadcom-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/broadcom-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/broadcom/lifecycle/broadcom-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/broadcom-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/broadcom/errors/broadcom-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/broadcom-problem-types.yml
- group: design
  href: https://artifacts.apis.io/broadcom/conformance/broadcom-conformance.yml
  title: ''
  type: Conformance
  url: conformance/broadcom-conformance.yml
- group: agent
  href: https://artifacts.apis.io/broadcom/well-known/broadcom-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/broadcom-well-known.yml
- group: other
  href: https://artifacts.apis.io/broadcom/hosts/broadcom-hosts.yml
  title: ''
  type: Hosts
  url: hosts/broadcom-hosts.yml
- group: other
  href: https://artifacts.apis.io/broadcom/vendors/broadcom-vendors.yml
  title: ''
  type: Vendors
  url: vendors/broadcom-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.broadcom.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.broadcom.com/
- group: start
  title: ''
  type: SignUp
  url: https://community.broadcom.com/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.broadcom.com/company/legal/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.broadcom.com/xapis/vsphere-automation-api/latest/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.broadcom.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.broadcom.com/xapis
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.broadcom.com/company/legal/terms-of-use
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.broadcom.com/
- group: docs
  title: ''
  type: Documentation
  url: https://techdocs.broadcom.com/
- group: company
  title: ''
  type: Website
  url: https://broadcom.com
- group: other
  href: https://artifacts.apis.io/broadcom/capabilities/broadcom-capability-edges.yml
  title: Broadcom Business Capability Map
  type: CapabilityMap
  url: capabilities/broadcom-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/broadcom/agentic-access/broadcom-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/broadcom-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/broadcom/security/broadcom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/broadcom-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/broadcom/authentication/broadcom-authentication.yml
  title: ''
  type: Authentication
  url: authentication/broadcom-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Broadcom
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/broadcom
- group: other
  title: AppNeta
  type: Subsidiary
  url: https://apis.io/providers/appneta/
- group: other
  title: Brocade
  type: Subsidiary
  url: https://apis.io/providers/brocade/
- group: other
  title: CA Technologies (Broadcom)
  type: Subsidiary
  url: https://apis.io/providers/ca/
- group: other
  title: Newport Communications
  type: Subsidiary
  url: https://apis.io/providers/newport-communications/
- group: other
  title: Symantec
  type: Subsidiary
  url: https://apis.io/providers/symantec/
- group: other
  title: VMware
  type: Subsidiary
  url: https://apis.io/providers/vmware/
- group: commercial
  href: https://artifacts.apis.io/broadcom/terms/broadcom-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/broadcom-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/broadcom/privacy/broadcom-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/broadcom-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/broadcom/eligibility/broadcom-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/broadcom-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/broadcom/data-license/broadcom-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/broadcom-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/broadcom/acme-upgrade-skills
created: '2025-01-14'
description: Broadcom is a global technology company that specializes in the design and manufacturing of semiconductors and other hardware components for a wide range of industries. They provide a diverse portfolio of products for the enterprise, data center, networking, telecommunications, and consumer electronics markets. Broadcom's technology is used in a variety of devices such as smartphones, tablets, routers, and smart TVs.
finops:
- has_sources: true
  method: generated
  name: Broadcom Finops
  primary_unit: license-year
  service_category: Enterprise Software & Infrastructure
  slug: broadcom-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/broadcom.png
json_schemas:
- name: Broadcom Alert
  property_count: 14
  slug: broadcom-alert
- name: Broadcom Cluster
  property_count: 12
  slug: broadcom-cluster
- name: Broadcom Dashboard
  property_count: 11
  slug: broadcom-dashboard
- name: Broadcom Host
  property_count: 11
  slug: broadcom-host
- name: Broadcom Task
  property_count: 11
  slug: broadcom-task
- name: Broadcom Virtual Machine
  property_count: 11
  slug: broadcom-virtual-machine
- name: Broadcom Workload Domain
  property_count: 8
  slug: broadcom-workload-domain
jsonld:
- class_count: 3
  name: Broadcom Context
  property_count: 18
  slug: broadcom-context
layout: provider
modified: '2026-09-16'
name: Broadcom
nav: Providers
network: true
overview: 'Broadcom publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Alerts API, API Tokens API, Authentication API, and 17 more. Tagged areas include Cloud Infrastructure, Gateways, Management, Networks, and Observability.


  The Broadcom catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Broadcom''s developer surface includes support, signup flow, getting-started guide, documentation, API reference, authentication, and 44 more developer resources.'
plans:
- name: Broadcom Plans Pricing
  plan_count: 1
  slug: broadcom-plans-pricing
press:
- date: ''
  title: Experience AI
  url: https://broadcomfoundation.org/programs/experience-ai/
- date: ''
  title: OpenAI and Broadcom announce strategic collaboration to ...
  url: https://investors.broadcom.com/news-releases/news-release-details/openai-and-broadcom-announce-strategic-collaboration-deploy-10
- date: ''
  title: Broadcom (@Broadcom) / Posts / X
  url: https://x.com/Broadcom
- date: ''
  title: Broadcom agrees to support development of Meta's next- ...
  url: https://www.manufacturingdive.com/news/broadcom-support-meta-next-generation-ai-chips/818108/
- date: ''
  title: News Releases - Broadcom News and Stories
  url: https://news.broadcom.com/releases
random_paper: 39
rate_limits:
- limit_count: 3
  name: Broadcom Rate Limits
  slug: broadcom-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Broadcom — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: broadcom-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Broadcom API Rules
  rule_count: 65
  severity_counts:
    error: 56
    hint: 0
    info: 3
    warn: 6
  slug: broadcom-rules
score:
  band: strong
  composite: 57.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.6
  coverage:
    artifact_dirs: 44
    catalog_earned: 70.8
    catalog_earned_first_party: 0.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 70.7
    developer_ergonomics: 62.2
    discoverability: 80.4
    operational_transparency: 42.9
  previous_composite: 57.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/broadcom/broadcom-2026-06-20T173721.png
security:
- kind: authentication
  name: Broadcom Authentication
  slug: broadcom-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Broadcom Domain Security
  slug: broadcom-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: broadcom-alerts-manage
  slug: broadcom-alerts-manage
  url: https://artifacts.apis.io/broadcom/skills/broadcom-alerts-manage.md
- name: broadcom-api-tokens-create-and-list
  slug: broadcom-api-tokens-create-and-list
  url: https://artifacts.apis.io/broadcom/skills/broadcom-api-tokens-create-and-list.md
- name: broadcom-events-list-and-create
  slug: broadcom-events-list-and-create
  url: https://artifacts.apis.io/broadcom/skills/broadcom-events-list-and-create.md
- name: broadcom-network-pools-create
  slug: broadcom-network-pools-create
  url: https://artifacts.apis.io/broadcom/skills/broadcom-network-pools-create.md
- name: broadcom-session-create-and-delete
  slug: broadcom-session-create-and-delete
  url: https://artifacts.apis.io/broadcom/skills/broadcom-session-create-and-delete.md
slug: broadcom
tags:
- Cloud Infrastructure
- Gateways
- Management
- Networks
- Observability
- Virtualization
- Fortune 500
- Broadcom
website: https://broadcom.com
---
