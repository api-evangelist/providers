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
  band: agent-ready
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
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
  score: 28.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Ansible Agentic Access
  operation_count: 33
  slug: ansible-agentic-access
  summary_line: 33 operations · 15 acting
api_count: 1
apis:
- description: RESTful API for Ansible Automation Platform (formerly Ansible Tower) that provides programmatic access to job templates, inventories, credentials, workflow templates, schedules, notifications, and job
  name: Ansible Automation Platform API
  slug: ansible-automation-platform-api
- description: AWX is the open-source upstream project for Ansible Automation Platform, providing a web-based UI, REST API, and task engine for Ansible under the Apache 2.0 license. The AWX API mirrors the AAP API s
  name: AWX API
  slug: awx-api
- description: REST API for Ansible Galaxy — the community hub for sharing and downloading Ansible roles and collections. The v1 API covers roles and the v3 API covers collections with namespace management, versioni
  name: Ansible Galaxy API
  slug: ansible-galaxy-api
- description: The Red Hat Ansible Automation Hub API provides access to certified Ansible collections and roles curated by Red Hat and partners. Available through console.redhat.com, it serves certified content for
  name: Ansible Automation Hub API
  slug: ansible-automation-hub-api
- baseURL: https://your-controller-host/api/v2/
  baseurl_source: declared
  description: OAuth2 token management.
  name: Ansible Auth API
  phrasing_intents:
  - id: listTokens
    intent: List my personal access tokens
    question: Which personal access tokens have I created?
  - id: createToken
    intent: Create a personal access token
    question: How do I generate a personal access token for the API?
  phrasing_ops: 2
  slug: ansible-auth-api
- baseURL: https://your-controller-host/api/v2/
  baseurl_source: declared
  description: The Credentials API from Ansible — 1 operation(s) for credentials.
  name: Ansible Credentials API
  phrasing_intents:
  - id: listCredentials
    intent: List credentials
    question: Which credentials are stored in Automation Controller?
  - id: createCredential
    intent: Create a credential
    question: How do I add a new credential for an inventory?
  phrasing_ops: 2
  slug: ansible-credentials-api
- baseURL: https://your-controller-host/api/v2/
  baseurl_source: declared
  description: The Hosts API from Ansible — 1 operation(s) for hosts.
  name: Ansible Hosts API
  phrasing_intents:
  - id: listHosts
    intent: List hosts in an inventory
    question: Which hosts are in my inventory?
  - id: createHost
    intent: Add a host to an inventory
    question: How do I add a new host to an inventory?
  phrasing_ops: 2
  slug: ansible-hosts-api
- baseURL: https://your-controller-host/api/v2/
  baseurl_source: declared
  description: The Inventories API from Ansible — 2 operation(s) for inventories.
  name: Ansible Inventories API
  phrasing_intents:
  - id: listInventories
    intent: List inventories
    question: Which inventories exist in my Automation Controller?
  - id: createInventory
    intent: Create an inventory
    question: How do I create a new inventory for my hosts?
  - id: getInventory
    intent: Retrieve an inventory
    question: What variables and groups are in one inventory?
  - id: deleteInventory
    intent: Delete an inventory
    question: How do I delete an inventory I no longer use?
  phrasing_ops: 4
  slug: ansible-inventories-api
- baseURL: https://your-controller-host/api/v2/
  baseurl_source: declared
  description: The Job Templates API from Ansible — 3 operation(s) for job templates.
  name: Ansible Job Templates API
  phrasing_intents:
  - id: listJobTemplates
    intent: List job templates
    question: Which job templates are available in Automation Controller?
  - id: createJobTemplate
    intent: Create a job template
    question: How do I create a job template that runs a playbook on an inventory?
  - id: getJobTemplate
    intent: Get a job template
    question: What playbook and inventory does a given job template use?
  - id: launchJobTemplate
    intent: Launch a job template
    question: How do I run a job template against a specific inventory?
  phrasing_ops: 4
  slug: ansible-job-templates-api
- baseURL: https://your-controller-host/api/v2/
  baseurl_source: declared
  description: The Jobs API from Ansible — 4 operation(s) for jobs.
  name: Ansible Jobs API
  phrasing_intents:
  - id: listJobs
    intent: List jobs
    question: Which jobs have run on my Automation Controller instance?
  - id: getJob
    intent: Get a job
    question: What is the status of a specific job?
  - id: cancelJob
    intent: Cancel a job
    question: How do I stop a job that is still running?
  - id: getJobStdout
    intent: Get a job's output
    question: Where do I read the output of a job?
  phrasing_ops: 4
  slug: ansible-jobs-api
- baseURL: https://your-controller-host/api/v2/
  baseurl_source: declared
  description: The Organizations API from Ansible — 2 operation(s) for organizations.
  name: Ansible Organizations API
  phrasing_intents:
  - id: listOrganizations
    intent: List organizations
    question: Which organizations exist in my Automation Controller?
  - id: createOrganization
    intent: Create an organization
    question: How do I create a new organization for teams to work in?
  - id: getOrganization
    intent: Get an organization
    question: What are the details of one organization?
  - id: patchOrganization
    intent: Rename or resize an organization
    question: How do I rename an organization?
  - id: deleteOrganization
    intent: Delete an organization
    question: How do I delete an organization?
  phrasing_ops: 5
  slug: ansible-organizations-api
- baseURL: https://your-controller-host/api/v2/
  baseurl_source: declared
  description: The Projects API from Ansible — 3 operation(s) for projects.
  name: Ansible Projects API
  phrasing_intents:
  - id: listProjects
    intent: List SCM projects
    question: Which SCM projects are configured in Automation Controller?
  - id: createProject
    intent: Create an SCM project
    question: How do I add a new source control project?
  - id: getProject
    intent: Get an SCM project
    question: What branch and SCM type does a project use?
  - id: updateProject
    intent: Update an SCM project
    question: How do I refresh a project's SCM content?
  phrasing_ops: 4
  slug: ansible-projects-api
- baseURL: https://your-controller-host/api/v2/
  baseurl_source: declared
  description: The Schedules API from Ansible — 1 operation(s) for schedules.
  name: Ansible Schedules API
  phrasing_intents:
  - id: listSchedules
    intent: List schedules
    question: Which schedules are configured in Automation Controller?
  phrasing_ops: 1
  slug: ansible-schedules-api
- baseURL: https://your-controller-host/api/v2/
  baseurl_source: declared
  description: The Users API from Ansible — 1 operation(s) for users.
  name: Ansible Users API
  phrasing_intents:
  - id: listUsers
    intent: List users
    question: Who are the users in my Automation Controller instance?
  - id: createUser
    intent: Create a user
    question: How do I add a new user to Automation Controller?
  phrasing_ops: 2
  slug: ansible-users-api
- baseURL: https://your-controller-host/api/v2/
  baseurl_source: declared
  description: The Workflow Job Templates API from Ansible — 2 operation(s) for workflow job templates.
  name: Ansible Workflow Job Templates API
  phrasing_intents:
  - id: listWorkflowJobTemplates
    intent: List workflow job templates
    question: Which workflow job templates are available in my Automation Controller?
  - id: launchWorkflowJobTemplate
    intent: Launch a workflow job template
    question: How do I run a workflow job template?
  phrasing_ops: 2
  slug: ansible-workflow-job-templates-api
- baseURL: https://your-controller-host/api/v2/
  baseurl_source: declared
  description: The Workflow Jobs API from Ansible — 1 operation(s) for workflow jobs.
  name: Ansible Workflow Jobs API
  phrasing_intents:
  - id: listWorkflowJobs
    intent: List workflow jobs
    question: Which workflow jobs have run on my automation controller?
  phrasing_ops: 1
  slug: ansible-workflow-jobs-api
artifact_total: 71
collections:
- collection_type: postman
  name: Ansible Automation Controller Auth API
  slug: postman-ansible-auth-api
- collection_type: postman
  name: Ansible Automation Controller Auth Credentials API
  slug: postman-ansible-credentials-api
- collection_type: postman
  name: Ansible Automation Controller Auth Hosts API
  slug: postman-ansible-hosts-api
- collection_type: postman
  name: Ansible Automation Controller Auth Inventories API
  slug: postman-ansible-inventories-api
- collection_type: postman
  name: Ansible Automation Controller Auth Job Templates API
  slug: postman-ansible-job-templates-api
- collection_type: postman
  name: Ansible Automation Controller Auth Jobs API
  slug: postman-ansible-jobs-api
- collection_type: postman
  name: Ansible Automation Controller Auth Organizations API
  slug: postman-ansible-organizations-api
- collection_type: postman
  name: Ansible Automation Controller Auth Projects API
  slug: postman-ansible-projects-api
- collection_type: postman
  name: Ansible Automation Controller Auth Schedules API
  slug: postman-ansible-schedules-api
- collection_type: postman
  name: Ansible Automation Controller Auth Users API
  slug: postman-ansible-users-api
- collection_type: postman
  name: Ansible Automation Controller Auth Workflow Job Templates API
  slug: postman-ansible-workflow-job-templates-api
- collection_type: postman
  name: Ansible Automation Controller Auth Workflow Jobs API
  slug: postman-ansible-workflow-jobs-api
- collection_type: open
  name: Ansible Automation Controller Auth API
  slug: open-ansible-auth-api
- collection_type: open
  name: Ansible Automation Controller Auth Credentials API
  slug: open-ansible-credentials-api
- collection_type: open
  name: Ansible Automation Controller Auth Hosts API
  slug: open-ansible-hosts-api
- collection_type: open
  name: Ansible Automation Controller Auth Inventories API
  slug: open-ansible-inventories-api
- collection_type: open
  name: Ansible Automation Controller Auth Job Templates API
  slug: open-ansible-job-templates-api
- collection_type: open
  name: Ansible Automation Controller Auth Jobs API
  slug: open-ansible-jobs-api
- collection_type: open
  name: Ansible Automation Controller Auth Organizations API
  slug: open-ansible-organizations-api
- collection_type: open
  name: Ansible Automation Controller Auth Projects API
  slug: open-ansible-projects-api
- collection_type: open
  name: Ansible Automation Controller Auth Schedules API
  slug: open-ansible-schedules-api
- collection_type: open
  name: Ansible Automation Controller Auth Users API
  slug: open-ansible-users-api
- collection_type: open
  name: Ansible Automation Controller Auth Workflow Job Templates API
  slug: open-ansible-workflow-job-templates-api
- collection_type: open
  name: Ansible Automation Controller Auth Workflow Jobs API
  slug: open-ansible-workflow-jobs-api
- collection_type: open
  name: Ansible Automation Controller API
  slug: open-ansible
common:
- group: commercial
  href: https://artifacts.apis.io/ansible/plans/ansible-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ansible-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ansible/rate-limits/ansible-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ansible-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ansible/finops/ansible-finops.yml
  title: ''
  type: FinOps
  url: finops/ansible-finops.yml
- group: other
  href: https://artifacts.apis.io/ansible/capabilities/ansible-capability-edges.yml
  title: Ansible Business Capability Map
  type: CapabilityMap
  url: capabilities/ansible-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://ansible.com
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/ansible/awx/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/ansible/awx/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/ansible/awx/blob/devel/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/ansible/awx/blob/devel/.github/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/ansible/awx/blob/devel/CONTRIBUTING.md
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/ansible/overview
- group: agent
  href: https://artifacts.apis.io/ansible/agentic-access/ansible-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ansible-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ansible/security/ansible-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ansible-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ansible/security/ansible-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ansible-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ansible/authentication/ansible-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ansible-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ansible
- group: start
  title: ''
  type: Portal
  url: https://www.ansible.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ansible.com/ansible/latest/getting_started/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ansible.com/
- group: company
  title: ''
  type: Blog
  url: https://www.ansible.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ansible
- group: operate
  title: ''
  type: Forums
  url: https://forum.ansible.com/
- group: operate
  title: ''
  type: Support
  url: https://access.redhat.com/products/red-hat-ansible-automation-platform/
- group: learn
  title: ''
  type: Training
  url: https://www.ansible.com/products/training-certification
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.redhat.com/en/about/terms-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.redhat.com/en/about/privacy-policy
- group: build
  title: Ansible Python Package
  type: SDKs
  url: https://pypi.org/project/ansible/
- group: build
  title: Ansible Runner Python Package
  type: SDKs
  url: https://pypi.org/project/ansible-runner/
- group: docs
  title: Playbook Schema
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/ansible/refs/heads/main/json-schema/ansible-playbook-schema.json
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/ansible/refs/heads/main/vocabulary/ansible-vocabulary.yaml
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/ansible/aap-mcp-server
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/ansible/ansible-backstage-plugins/blob/ac1d3fc3500137b6a88fcd43eaa53c6b1363407d/api/.spectral.yaml
- group: commercial
  href: https://artifacts.apis.io/ansible/terms/ansible-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ansible-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ansible/eligibility/ansible-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ansible-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ansible/ai-preferences/ansible-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ansible-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ansible/data-license/ansible-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ansible-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ansible/aap-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ansible/tox-ansible
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ansible/apme
created: '2024-01-01'
description: Ansible is an open-source IT automation platform developed by Red Hat that provides agentless configuration management, application deployment, cloud provisioning, and orchestration. Using YAML-based playbooks and an SSH-native architecture, Ansible automates infrastructure at scale without requiring agents or custom security infrastructure on managed nodes.
examples:
- key_count: 10
  name: Ansible Playbook Example
  slug: ansible-playbook-example
features:
- description: Ansible connects to managed nodes via SSH or WinRM without requiring any agent software, simplifying deployment and reducing attack surface.
  name: Agentless Architecture
- description: Automation is defined in human-readable YAML playbooks that describe the desired state of managed systems without complex programming.
  name: YAML Playbooks
- description: Ansible tasks are idempotent — running the same playbook multiple times produces the same result, making deployments safe to rerun.
  name: Idempotent Execution
- description: Over 3,000 built-in modules covering cloud providers, network devices, databases, containers, storage, and operating system tasks.
  name: Module Ecosystem
- description: The Ansible Collections packaging format bundles related modules, roles, plugins, and documentation for modular content distribution.
  name: Collection System
- description: Query cloud providers, CMDBs, and external systems dynamically to build host inventories at execution time rather than static files.
  name: Dynamic Inventory
finops:
- has_sources: false
  method: generated
  name: Ansible Finops
  primary_unit: request
  service_category: API
  slug: ansible-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ansible.png
integrations:
- description: Ansible is the primary configuration management tool for Red Hat Enterprise Linux systems with deep integration into the RHEL platform.
  name: Red Hat Enterprise Linux
- description: Manage Kubernetes clusters, namespaces, deployments, and OpenShift workloads using the kubernetes.core collection.
  name: Kubernetes / OpenShift
- description: Combine Terraform for cloud resource provisioning with Ansible for post-provisioning OS and application configuration.
  name: Terraform
- description: Integrate Ansible playbook execution into CI/CD pipelines using the AAP Action for GitHub or Ansible Tower Plugin for Jenkins.
  name: Jenkins / GitHub Actions
- description: Trigger Ansible automation from ServiceNow ITSM workflows using the ServiceNow ITX collection for change management automation.
  name: ServiceNow
json_schemas:
- name: Playbook
  property_count: 10
  slug: ansible-playbook
json_structures:
- name: Ansible Playbook Structure
  property_count: 10
  slug: ansible-playbook-structure
jsonld:
- class_count: 4
  name: Ansible Context
  property_count: 10
  slug: ansible-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-09-16'
name: Ansible
nav: Providers
network: true
overview: 'Ansible publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Auth API, Credentials API, Hosts API, and 13 more. Tagged areas include Ansible, Automation, Configuration Management, DevOps, and Infrastructure as Code.


  The Ansible catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Ansible''s developer surface includes authentication, developer portal, getting-started guide, documentation, engineering blog, support, training material, and 32 more developer resources.'
plans:
- name: Ansible Plans Pricing
  plan_count: 3
  slug: ansible-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 5
  name: Ansible Rate Limits
  slug: ansible-rate-limits
rules:
- authorship: provider
  effective_rule_count: 41
  extends:
  - spectral:oas
  name: Ansible — ansible backstage plugins rules
  rule_count: 0
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 1
  slug: ansible-ansible-backstage-plugins-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Ansible — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: ansible-jsonschema-spectral-rules
score:
  band: developing
  composite: 49.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.75
  coverage:
    artifact_dirs: 30
    catalog_earned: 59.0
    catalog_earned_first_party: 8.0
    catalog_gap: 56.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 24.2
    contract_quality: 55.3
    developer_ergonomics: 67.9
    discoverability: 65.0
    operational_transparency: 35.7
  previous_composite: 49.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 12
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ansible/ansible-2026-06-20T172015.png
security:
- kind: authentication
  name: Ansible Authentication
  slug: ansible-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Ansible Domain Security
  slug: ansible-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Ansible Vulnerability Disclosure
  slug: ansible-vulnerability-disclosure
  summary_line: no policy recorded
slug: ansible
tags:
- Ansible
- Automation
- Configuration Management
- DevOps
- Infrastructure as Code
- Open Source
- Orchestration
- Red Hat
use_cases:
- description: Ensure servers and services remain in a consistent desired state by applying configuration playbooks across fleets of hosts.
  name: Configuration Management
- description: Deploy and update applications across development, staging, and production environments with zero-downtime rolling strategies.
  name: Application Deployment
- description: Provision cloud resources on AWS, Azure, GCP, and other providers using cloud-specific Ansible modules and dynamic inventory.
  name: Cloud Provisioning
- description: Configure routers, switches, and firewalls from Cisco, Juniper, Arista, and Palo Alto using vendor-specific Ansible collections.
  name: Network Automation
- description: Enforce security baselines, CIS benchmarks, and STIG compliance across infrastructure using Ansible hardening playbooks.
  name: Security and Compliance
website: https://ansible.com
---
