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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Red Hat Satellite Agentic Access
  operation_count: 22
  slug: red-hat-satellite-agentic-access
  summary_line: 22 operations · 13 acting
api_count: 1
apis:
- description: Command-line interface tool for Red Hat Satellite that provides scriptable access to Satellite functions including host management, content views, and provisioning.
  name: Red Hat Satellite Hammer CLI
  slug: red-hat-satellite-hammer-cli
- description: Core Foreman API integrated into Red Hat Satellite for host lifecycle management, provisioning, and configuration management. This is the upstream project API that powers Satellite's core functionalit
  name: Red Hat Satellite Foreman API
  slug: red-hat-satellite-foreman-api
- description: Content management API for Red Hat Satellite handling repositories, content views, lifecycle environments, subscriptions, and errata. Katello is the upstream plugin that provides Satellite's content a
  name: Red Hat Satellite Katello API
  slug: red-hat-satellite-katello-api
- description: The redhat.satellite Ansible collection provides modules, roles, and plugins for automating Red Hat Satellite configuration and management through the Satellite API. Based on the theforeman.foreman co
  name: Red Hat Satellite Ansible Collection
  slug: red-hat-satellite-ansible-collection
- baseURL: https://satellite.example.com/api/v2
  baseurl_source: declared
  description: Manage content views which define curated sets of repositories and packages available to hosts.
  name: Red Hat Satellite Content Views API
  phrasing_intents:
  - id: listContentViews
    intent: List content views
    question: Which content views exist in my Satellite organization?
  - id: createContentView
    intent: Create a content view
    question: How do I create a new content view to group repositories?
  - id: showContentView
    intent: Show a content view
    question: What repositories and settings does a content view have?
  - id: updateContentView
    intent: Update a content view
    question: Can I change the repositories in an existing content view?
  - id: deleteContentView
    intent: Delete a content view
    question: How do I remove a content view I no longer use?
  - id: publishContentView
    intent: Publish a new version of a content view
    question: How do I publish a new version of a content view?
  - id: promoteContentViewVersion
    intent: Promote a content view version to environments
    question: How do I promote a published content view version to a lifecycle environment?
  phrasing_ops: 7
  slug: red-hat-satellite-content-views-api
- baseURL: https://satellite.example.com/api/v2
  baseurl_source: declared
  description: Manage hosts registered with Red Hat Satellite including physical, virtual, and cloud instances.
  name: Red Hat Satellite Hosts API
  phrasing_intents:
  - id: listHosts
    intent: List hosts registered with Satellite
    question: Which hosts are registered with my Satellite server?
  - id: createHost
    intent: Register a new host with Satellite
    question: How do I register a new host with Satellite?
  - id: showHost
    intent: Show a host's details
    question: What are the details of a specific host?
  - id: updateHost
    intent: Update an existing host
    question: How do I change an existing host's attributes?
  - id: deleteHost
    intent: Remove a host from Satellite
    question: How do I remove a host from Satellite?
  - id: hostPowerAction
    intent: Power a host on or off
    question: How do I power off a managed host?
  phrasing_ops: 6
  slug: red-hat-satellite-hosts-api
- baseURL: https://satellite.example.com/api/v2
  baseurl_source: declared
  description: Manage lifecycle environments that define promotion paths for content views from development through production.
  name: Red Hat Satellite Lifecycle Environments API
  phrasing_intents:
  - id: listLifecycleEnvironments
    intent: List lifecycle environments
    question: What lifecycle environments exist in my Satellite organization?
  - id: createLifecycleEnvironment
    intent: Create a lifecycle environment
    question: How do I add a new lifecycle environment to promote content through?
  - id: listLifecycleEnvironmentPaths
    intent: List lifecycle environment promotion paths
    question: What promotion paths connect my lifecycle environments?
  phrasing_ops: 3
  slug: red-hat-satellite-lifecycle-environments-api
- baseURL: https://satellite.example.com/api/v2
  baseurl_source: declared
  description: Manage organizations which provide multi-tenancy isolation for hosts, content, and subscriptions.
  name: Red Hat Satellite Organizations API
  phrasing_intents:
  - id: listOrganizations
    intent: List organizations
    question: Which organizations exist in Satellite?
  - id: showOrganization
    intent: Show an organization
    question: What are the details of one organization?
  phrasing_ops: 2
  slug: red-hat-satellite-organizations-api
- baseURL: https://satellite.example.com/api/v2
  baseurl_source: declared
  description: Manage Red Hat subscriptions and entitlements for organizations and hosts.
  name: Red Hat Satellite Subscriptions API
  phrasing_intents:
  - id: listSubscriptions
    intent: List subscriptions imported into an organization
    question: Which Red Hat subscriptions have been imported into my Satellite organization?
  - id: uploadSubscriptionManifest
    intent: Import subscriptions from a manifest file
    question: How do I import my Red Hat subscriptions into Satellite from a manifest file?
  - id: deleteSubscriptionManifest
    intent: Delete the subscription manifest from an organization
    question: How do I remove all imported subscriptions by deleting the manifest?
  - id: refreshSubscriptionManifest
    intent: Sync the subscription manifest from the Customer Portal
    question: How do I pull the latest subscription changes from the Red Hat Customer Portal?
  phrasing_ops: 4
  slug: red-hat-satellite-subscriptions-api
artifact_total: 122
collections:
- collection_type: postman
  name: Red Hat Satellite REST Content Views API
  slug: postman-red-hat-satellite-content-views-api
- collection_type: postman
  name: Red Hat Satellite REST Content Views Hosts API
  slug: postman-red-hat-satellite-hosts-api
- collection_type: postman
  name: Red Hat Satellite REST Content Views Lifecycle Environments API
  slug: postman-red-hat-satellite-lifecycle-environments-api
- collection_type: postman
  name: Red Hat Satellite REST Content Views Organizations API
  slug: postman-red-hat-satellite-organizations-api
- collection_type: postman
  name: Red Hat Satellite REST Content Views Subscriptions API
  slug: postman-red-hat-satellite-subscriptions-api
- collection_type: open
  name: Red Hat Satellite REST API
  slug: open-red-hat-satellite-api
- collection_type: open
  name: Red Hat Satellite REST Content Views API
  slug: open-red-hat-satellite-content-views-api
- collection_type: open
  name: Red Hat Satellite REST Content Views Hosts API
  slug: open-red-hat-satellite-hosts-api
- collection_type: open
  name: Red Hat Satellite REST Content Views Lifecycle Environments API
  slug: open-red-hat-satellite-lifecycle-environments-api
- collection_type: open
  name: Red Hat Satellite REST Content Views Organizations API
  slug: open-red-hat-satellite-organizations-api
- collection_type: open
  name: Red Hat Satellite REST Content Views Subscriptions API
  slug: open-red-hat-satellite-subscriptions-api
common:
- group: design
  href: https://artifacts.apis.io/red-hat-satellite/rules/red-hat-satellite-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/red-hat-satellite-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/red-hat-satellite/rules/red-hat-satellite-rules.yml
  title: ''
  type: Spectral
  url: rules/red-hat-satellite-rules.yml
- group: design
  href: https://artifacts.apis.io/red-hat-satellite/rules/red-hat-satellite-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/red-hat-satellite-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/red-hat-satellite/vocabulary/red-hat-satellite-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/red-hat-satellite-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/red-hat-satellite/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/red-hat-satellite/data-model/red-hat-satellite-data-model.yml
  title: ''
  type: DataModel
  url: data-model/red-hat-satellite-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://access.redhat.com/compliance
- group: design
  href: https://artifacts.apis.io/red-hat-satellite/errors/red-hat-satellite-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/red-hat-satellite-problem-types.yml
- group: design
  href: https://artifacts.apis.io/red-hat-satellite/conformance/red-hat-satellite-conformance.yml
  title: ''
  type: Conformance
  url: conformance/red-hat-satellite-conformance.yml
- group: other
  href: https://artifacts.apis.io/red-hat-satellite/overlays/red-hat-satellite-content-views-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/red-hat-satellite-content-views-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/red-hat-satellite/llms/red-hat-satellite-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/red-hat-satellite-llms.txt
- group: auth
  href: https://artifacts.apis.io/red-hat-satellite/well-known/red-hat-satellite-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/red-hat-satellite-security.txt
- group: agent
  href: https://artifacts.apis.io/red-hat-satellite/well-known/red-hat-satellite-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/red-hat-satellite-well-known.yml
- group: other
  href: https://artifacts.apis.io/red-hat-satellite/hosts/red-hat-satellite-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/red-hat-satellite-hosts.yml
- group: other
  href: https://artifacts.apis.io/red-hat-satellite/vendors/red-hat-satellite-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/red-hat-satellite-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.redhat.com/en/about/terms-use
- group: auth
  title: ''
  type: Security
  url: https://access.redhat.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.redhat.com/en/about/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.redhat.com/zh-cn/technologies/management/ansible/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.redhat.com/en/about/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://access.redhat.com/management
- group: start
  title: ''
  type: GettingStarted
  url: https://www.redhat.com/zh-cn/technologies/cloud-computing/openshift/get-started
- group: commercial
  href: https://artifacts.apis.io/red-hat-satellite/plans/red-hat-satellite-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/red-hat-satellite-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/red-hat-satellite/rate-limits/red-hat-satellite-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/red-hat-satellite-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/red-hat-satellite/finops/red-hat-satellite-finops.yml
  title: ''
  type: FinOps
  url: finops/red-hat-satellite-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.redhat.com/
- group: other
  href: https://artifacts.apis.io/red-hat-satellite/capabilities/red-hat-satellite-capability-edges.yml
  title: Red Hat Satellite Business Capability Map
  type: X-CapabilityMap
  url: capabilities/red-hat-satellite-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/theforeman/foreman/issues
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/theforeman/foreman/blob/develop/CONTRIBUTING.md
- group: commercial
  title: GPL-3.0
  type: License
  url: https://github.com/theforeman/foreman/blob/develop/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/red-hat-satellite/overview
- group: agent
  href: https://artifacts.apis.io/red-hat-satellite/agentic-access/red-hat-satellite-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/red-hat-satellite-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/red-hat-satellite/security/red-hat-satellite-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/red-hat-satellite-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/red-hat-satellite/security/red-hat-satellite-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/red-hat-satellite-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/red-hat-satellite/security/red-hat-satellite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/red-hat-satellite-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/red-hat-satellite/authentication/red-hat-satellite-authentication.yml
  title: ''
  type: Authentication
  url: authentication/red-hat-satellite-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://access.redhat.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.redhat.com/en/documentation/red_hat_satellite/6.16
- group: operate
  title: ''
  type: Support
  url: https://access.redhat.com/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.redhat.com/
- group: company
  title: ''
  type: Blog
  url: https://www.redhat.com/en/blog/channel/red-hat-satellite
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/theforeman
- group: operate
  title: Community
  type: Support
  url: https://access.redhat.com/community/
- group: operate
  title: Foreman Community
  type: Support
  url: https://community.theforeman.org/
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://docs.redhat.com/en/documentation/red_hat_satellite/6.18/html-single/release_notes/index
- group: docs
  title: Product Lifecycle
  type: Documentation
  url: https://access.redhat.com/support/policy/updates/satellite
- group: docs
  title: Release Dates
  type: Documentation
  url: https://access.redhat.com/articles/1365633
- group: docs
  title: Provisioning Guide
  type: Documentation
  url: https://docs.redhat.com/en/documentation/red_hat_satellite/6.16/html/provisioning_hosts/index
- group: docs
  title: Managing Hosts Guide
  type: Documentation
  url: https://docs.redhat.com/en/documentation/red_hat_satellite/6.16/html-single/managing_content/index
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.theforeman.org/
- group: build
  title: Hammer CLI
  type: CLI
  url: https://github.com/theforeman/hammer-cli-foreman
- group: build
  title: Ansible Modules
  type: GitHubRepository
  url: https://github.com/theforeman/foreman-ansible-modules
- group: design
  href: https://artifacts.apis.io/red-hat-satellite/rules/red-hat-satellite-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/red-hat-satellite-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/red-hat-satellite/vocabulary/red-hat-satellite-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/red-hat-satellite-vocabulary.yaml
- group: other
  href: https://artifacts.apis.io/red-hat-satellite/compliance/red-hat-satellite-compliance.yml
  title: ''
  type: Attestations
  url: compliance/red-hat-satellite-compliance.yml
created: '2024-01-01'
description: Red Hat provides open source enterprise technology solutions, including operating systems, cloud platforms, automation tools, and artificial intelligence products. It sells these solutions to organizations that need hybrid cloud infrastructure, application development, and IT automation. The company’s portfolio targets enterprise customers across industries such as automotive, financial services, healthcare, and the public sector.
examples:
- key_count: 12
  name: Red Hat Satellite Content View Create Example
  slug: red-hat-satellite-content-view-create-example
- key_count: 25
  name: Red Hat Satellite Content View Example
  slug: red-hat-satellite-content-view-example
- key_count: 7
  name: Red Hat Satellite Content View Update Example
  slug: red-hat-satellite-content-view-update-example
- key_count: 6
  name: Red Hat Satellite Createcontentview Example
  slug: red-hat-satellite-createcontentview-example
- key_count: 6
  name: Red Hat Satellite Createhost Example
  slug: red-hat-satellite-createhost-example
- key_count: 6
  name: Red Hat Satellite Createlifecycleenvironment Example
  slug: red-hat-satellite-createlifecycleenvironment-example
- key_count: 6
  name: Red Hat Satellite Deletesubscriptionmanifest Example
  slug: red-hat-satellite-deletesubscriptionmanifest-example
- key_count: 11
  name: Red Hat Satellite Foreman Task Example
  slug: red-hat-satellite-foreman-task-example
- key_count: 22
  name: Red Hat Satellite Host Create Example
  slug: red-hat-satellite-host-create-example
- key_count: 47
  name: Red Hat Satellite Host Example
  slug: red-hat-satellite-host-example
- key_count: 23
  name: Red Hat Satellite Host Interface Create Example
  slug: red-hat-satellite-host-interface-create-example
- key_count: 17
  name: Red Hat Satellite Host Interface Example
  slug: red-hat-satellite-host-interface-example
- key_count: 17
  name: Red Hat Satellite Host Update Example
  slug: red-hat-satellite-host-update-example
- key_count: 6
  name: Red Hat Satellite Hostpoweraction Example
  slug: red-hat-satellite-hostpoweraction-example
- key_count: 12
  name: Red Hat Satellite Lifecycle Environment Example
  slug: red-hat-satellite-lifecycle-environment-example
- key_count: 6
  name: Red Hat Satellite Listcontentviews Example
  slug: red-hat-satellite-listcontentviews-example
- key_count: 6
  name: Red Hat Satellite Listhosts Example
  slug: red-hat-satellite-listhosts-example
- key_count: 6
  name: Red Hat Satellite Listlifecycleenvironmentpaths Example
  slug: red-hat-satellite-listlifecycleenvironmentpaths-example
- key_count: 6
  name: Red Hat Satellite Listlifecycleenvironments Example
  slug: red-hat-satellite-listlifecycleenvironments-example
- key_count: 6
  name: Red Hat Satellite Listorganizations Example
  slug: red-hat-satellite-listorganizations-example
- key_count: 6
  name: Red Hat Satellite Listsubscriptions Example
  slug: red-hat-satellite-listsubscriptions-example
- key_count: 7
  name: Red Hat Satellite Organization Example
  slug: red-hat-satellite-organization-example
- key_count: 6
  name: Red Hat Satellite Promotecontentviewversion Example
  slug: red-hat-satellite-promotecontentviewversion-example
- key_count: 6
  name: Red Hat Satellite Publishcontentview Example
  slug: red-hat-satellite-publishcontentview-example
- key_count: 6
  name: Red Hat Satellite Refreshsubscriptionmanifest Example
  slug: red-hat-satellite-refreshsubscriptionmanifest-example
- key_count: 6
  name: Red Hat Satellite Showcontentview Example
  slug: red-hat-satellite-showcontentview-example
- key_count: 6
  name: Red Hat Satellite Showhost Example
  slug: red-hat-satellite-showhost-example
- key_count: 6
  name: Red Hat Satellite Showorganization Example
  slug: red-hat-satellite-showorganization-example
- key_count: 25
  name: Red Hat Satellite Subscription Example
  slug: red-hat-satellite-subscription-example
- key_count: 6
  name: Red Hat Satellite Updatecontentview Example
  slug: red-hat-satellite-updatecontentview-example
- key_count: 6
  name: Red Hat Satellite Updatehost Example
  slug: red-hat-satellite-updatehost-example
- key_count: 6
  name: Red Hat Satellite Uploadsubscriptionmanifest Example
  slug: red-hat-satellite-uploadsubscriptionmanifest-example
features:
- description: Manage physical, virtual, and cloud hosts across the entire lifecycle from provisioning to decommissioning.
  name: Host Management
- description: Curate and distribute RPM packages, errata, and container images through content views and lifecycle environments.
  name: Content Management
- description: Apply security patches and errata across managed systems with controlled rollouts through lifecycle stages.
  name: Patch Management
- description: Track and manage Red Hat subscriptions and entitlements across organizations and hosts.
  name: Subscription Management
- description: Automate bare-metal and virtual machine provisioning with kickstart templates, PXE boot, and compute resources.
  name: Provisioning
- description: Enforce desired-state configuration using Puppet classes and Ansible roles across managed hosts.
  name: Configuration Management
- description: Organize hosts, content, and subscriptions into isolated organizations and locations.
  name: Multi-Tenancy
finops:
- has_sources: true
  method: generated
  name: Red Hat Satellite Finops
  primary_unit: ''
  service_category: System Management
  slug: red-hat-satellite-finops
  template: false
image: https://www.redhat.com/profiles/rh/themes/redhatdotcom/img/logo.png
integrations:
- description: Automate Satellite operations and host configuration using the redhat.satellite Ansible collection.
  name: Ansible
- description: Proactive risk analysis and remediation recommendations for managed hosts.
  name: Red Hat Insights
- description: Apply and enforce configuration management policies using Puppet modules and classes.
  name: Puppet
- description: Security compliance scanning and reporting using SCAP content and policies.
  name: OpenSCAP
- description: Provision and manage virtual machines on VMware infrastructure as compute resources.
  name: VMware vSphere
- description: Provision and manage instances on OpenStack as compute resources.
  name: Red Hat OpenStack
- description: Provision and manage cloud instances on AWS as compute resources.
  name: Amazon EC2
- description: Provision and manage cloud instances on Google Cloud as compute resources.
  name: Google GCE
json_schemas:
- name: ContentViewCreate
  property_count: 12
  slug: red-hat-satellite-content-view-create
- name: ContentView
  property_count: 25
  slug: red-hat-satellite-content-view
- name: ContentViewUpdate
  property_count: 7
  slug: red-hat-satellite-content-view-update
- name: ContentView
  property_count: 25
  slug: red-hat-satellite-contentview
- name: ContentViewCreate
  property_count: 12
  slug: red-hat-satellite-contentviewcreate
- name: ContentViewUpdate
  property_count: 7
  slug: red-hat-satellite-contentviewupdate
- name: ForemanTask
  property_count: 11
  slug: red-hat-satellite-foreman-task
- name: ForemanTask
  property_count: 11
  slug: red-hat-satellite-foremantask
- name: HostCreate
  property_count: 22
  slug: red-hat-satellite-host-create
- name: HostInterfaceCreate
  property_count: 23
  slug: red-hat-satellite-host-interface-create
- name: HostInterface
  property_count: 17
  slug: red-hat-satellite-host-interface
- name: Host
  property_count: 47
  slug: red-hat-satellite-host
- name: HostUpdate
  property_count: 17
  slug: red-hat-satellite-host-update
- name: HostCreate
  property_count: 22
  slug: red-hat-satellite-hostcreate
- name: HostInterface
  property_count: 17
  slug: red-hat-satellite-hostinterface
- name: HostInterfaceCreate
  property_count: 23
  slug: red-hat-satellite-hostinterfacecreate
- name: HostUpdate
  property_count: 17
  slug: red-hat-satellite-hostupdate
- name: LifecycleEnvironment
  property_count: 12
  slug: red-hat-satellite-lifecycle-environment
- name: LifecycleEnvironment
  property_count: 12
  slug: red-hat-satellite-lifecycleenvironment
- name: Organization
  property_count: 7
  slug: red-hat-satellite-organization
- name: Subscription
  property_count: 25
  slug: red-hat-satellite-subscription
json_structures:
- name: Red Hat Satellite Content View Create Structure
  property_count: 12
  slug: red-hat-satellite-content-view-create-structure
- name: Red Hat Satellite Content View Structure
  property_count: 25
  slug: red-hat-satellite-content-view-structure
- name: Red Hat Satellite Content View Update Structure
  property_count: 7
  slug: red-hat-satellite-content-view-update-structure
- name: Red Hat Satellite Foreman Task Structure
  property_count: 11
  slug: red-hat-satellite-foreman-task-structure
- name: Red Hat Satellite Host Create Structure
  property_count: 22
  slug: red-hat-satellite-host-create-structure
- name: Red Hat Satellite Host Interface Create Structure
  property_count: 23
  slug: red-hat-satellite-host-interface-create-structure
- name: Red Hat Satellite Host Interface Structure
  property_count: 17
  slug: red-hat-satellite-host-interface-structure
- name: Red Hat Satellite Host Structure
  property_count: 47
  slug: red-hat-satellite-host-structure
- name: Red Hat Satellite Host Update Structure
  property_count: 17
  slug: red-hat-satellite-host-update-structure
- name: Red Hat Satellite Lifecycle Environment Structure
  property_count: 12
  slug: red-hat-satellite-lifecycle-environment-structure
- name: Red Hat Satellite Organization Structure
  property_count: 7
  slug: red-hat-satellite-organization-structure
- name: Red Hat Satellite Structure
  property_count: 0
  slug: red-hat-satellite-structure
- name: Red Hat Satellite Subscription Structure
  property_count: 25
  slug: red-hat-satellite-subscription-structure
jsonld:
- class_count: 0
  name: Red Hat Satellite Context
  property_count: 0
  slug: red-hat-satellite-context
layout: provider
modified: '2026-05-19'
name: Red Hat Satellite
nav: Providers
network: true
overview: 'Red Hat Satellite publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Content Views API, Hosts API, Lifecycle Environments API, and 6 more. Tagged areas include Configuration Management, Lifecycle Management, Patch Management, Subscription Management, and Systems Management.


  The Red Hat Satellite catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Red Hat Satellite''s developer surface includes pricing, getting-started guide, authentication, developer portal, documentation, support, engineering blog, and 48 more developer resources.'
plans:
- name: Red Hat Satellite Plans Pricing
  plan_count: 1
  slug: red-hat-satellite-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 1
  name: Red Hat Satellite Rate Limits
  slug: red-hat-satellite-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Red Hat Satellite — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: red-hat-satellite-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 118
  extends:
  - spectral:oas
  name: Red Hat Satellite API Rules
  rule_count: 77
  severity_counts:
    error: 70
    hint: 0
    info: 3
    warn: 4
  slug: red-hat-satellite-rules
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Red Hat Satellite API Rules
  rule_count: 16
  severity_counts:
    error: 8
    hint: 0
    info: 0
    warn: 8
  slug: red-hat-satellite-spectral-rules
scopes:
- name: Red Hat Satellite Scopes
  scope_count: 0
  slug: red-hat-satellite-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 58.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: base
      contribution: -3.32
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.77
  coverage:
    artifact_dirs: 40
    catalog_earned: 59.0
    catalog_earned_first_party: 0.0
    catalog_gap: 56.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 9.8
  facets:
    access_clarity: 46.8
    contract_governance: 31.8
    contract_quality: 69.4
    developer_ergonomics: 68.0
    discoverability: 78.6
    operational_transparency: 47.6
  open_source:
    applies: true
    score: 25.0
  previous_composite: 49.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/red-hat-satellite/red-hat-satellite-2026-06-20T192721.png
security:
- kind: authentication
  name: Red Hat Satellite Authentication
  slug: red-hat-satellite-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Red Hat Satellite Domain Security
  slug: red-hat-satellite-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Red Hat Satellite Vulnerability Disclosure
  slug: red-hat-satellite-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Red Hat Satellite Trust Center
  slug: red-hat-satellite-trust-center
  summary_line: ISO 27001, ISO 27018, HIPAA
skill_count: 3
skills:
- name: red-hat-satellite-host-create-and-list
  slug: red-hat-satellite-host-create-and-list
  url: https://artifacts.apis.io/red-hat-satellite/skills/red-hat-satellite-host-create-and-list.md
- name: red-hat-satellite-lifecycle-environments-setup
  slug: red-hat-satellite-lifecycle-environments-setup
  url: https://artifacts.apis.io/red-hat-satellite/skills/red-hat-satellite-lifecycle-environments-setup.md
- name: red-hat-satellite-manage-subscription-manifest
  slug: red-hat-satellite-manage-subscription-manifest
  url: https://artifacts.apis.io/red-hat-satellite/skills/red-hat-satellite-manage-subscription-manifest.md
slug: red-hat-satellite
tags:
- Configuration Management
- Lifecycle Management
- Patch Management
- Subscription Management
- Systems Management
use_cases:
- description: Provision new servers automatically using compute resources, host groups, and kickstart templates.
  name: Automated Server Provisioning
- description: Identify, test, and deploy security errata across thousands of hosts using content views and promotion workflows.
  name: Security Patching at Scale
- description: Manage hosts across on-premises data centers and cloud providers from a single console.
  name: Hybrid Cloud Management
- description: Generate compliance reports using OpenSCAP integration to verify hosts meet security baselines.
  name: Compliance Reporting
- description: Manage systems in disconnected environments using content synchronization and inter-satellite sync.
  name: Air-Gapped Environment Management
website: https://www.redhat.com/
---
