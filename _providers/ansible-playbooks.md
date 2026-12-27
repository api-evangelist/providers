---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
  score: 24.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Ansible Playbooks Agentic Access
  operation_count: 33
  slug: ansible-playbooks-agentic-access
  summary_line: 33 operations · 15 acting
api_count: 1
apis:
- description: REST API for Ansible Automation Platform (formerly Ansible Tower/AWX) to manage playbooks, inventories, credentials, job templates, and job execution at enterprise scale. Supports RBAC, workflows, sch
  name: Ansible Automation Platform API
  slug: ansible-automation-platform-api
- description: AWX is the open-source upstream project for Ansible Automation Platform, providing a web-based UI, REST API, and task engine for Ansible. The AWX API offers programmatic access to job execution, inven
  name: AWX API
  slug: awx-api
- description: 'Ansible Runner is a Python library and CLI tool that provides a stable and consistent interface for executing Ansible playbooks programmatically from within other applications and tools. Used by AWX, '
  name: Ansible Runner API
  slug: ansible-runner-api
- description: 'Ansible Galaxy is the community hub for sharing Ansible roles and collections. The Galaxy REST API enables searching, downloading, and publishing Ansible content. Supports v1 (roles), v2 (mixed), and '
  name: Ansible Galaxy API
  slug: ansible-galaxy-api
- description: Red Hat Ansible Automation Hub is the enterprise content hub for certified Ansible collections, roles, and execution environments. The API provides access to Red Hat certified and partner-validated An
  name: Ansible Automation Hub API
  slug: ansible-automation-hub-api
- description: Ansible Semaphore is an open-source modern web UI and REST API for running Ansible playbooks. It provides project management, task scheduling, access control, and a clean interface for teams using Ans
  name: Ansible Semaphore API
  slug: ansible-semaphore-api
- baseURL: https://your-aap-instance/api/v2/
  baseurl_source: declared
  description: OAuth2 token management.
  name: Ansible Playbooks Auth API
  phrasing_intents:
  - id: listTokens
    intent: List my personal access tokens
    question: Which OAuth2 personal access tokens have I created?
  - id: createToken
    intent: Create a personal access token
    question: How do I generate a personal access token for the Automation Controller API?
  phrasing_ops: 2
  slug: ansible-playbooks-auth-api
- baseURL: https://your-aap-instance/api/v2/
  baseurl_source: declared
  description: The Credentials API from Ansible Playbooks — 1 operation(s) for credentials.
  name: Ansible Playbooks Credentials API
  phrasing_intents:
  - id: listCredentials
    intent: List credentials
    question: Which credentials are configured in Ansible Automation Controller?
  - id: createCredential
    intent: Create a credential
    question: How do I add a new credential type like AWS or GitHub?
  phrasing_ops: 2
  slug: ansible-playbooks-credentials-api
- baseURL: https://your-aap-instance/api/v2/
  baseurl_source: declared
  description: The Hosts API from Ansible Playbooks — 1 operation(s) for hosts.
  name: Ansible Playbooks Hosts API
  phrasing_intents:
  - id: listHosts
    intent: List hosts
    question: Which hosts are known to Ansible Tower?
  - id: createHost
    intent: Add a host to an inventory
    question: How do I add a new host to an inventory?
  phrasing_ops: 2
  slug: ansible-playbooks-hosts-api
- baseURL: https://your-aap-instance/api/v2/
  baseurl_source: declared
  description: The Inventories API from Ansible Playbooks — 2 operation(s) for inventories.
  name: Ansible Playbooks Inventories API
  phrasing_intents:
  - id: listInventories
    intent: List automation inventories
    question: What host inventories are available in Ansible Automation Controller?
  - id: createInventory
    intent: Create an inventory
    question: How do I create a new inventory for a group of hosts?
  - id: getInventory
    intent: Retrieve an inventory
    question: What variables and hosts does a specific inventory contain?
  - id: deleteInventory
    intent: Delete an inventory
    question: How do I remove an inventory source?
  phrasing_ops: 4
  slug: ansible-playbooks-inventories-api
- baseURL: https://your-aap-instance/api/v2/
  baseurl_source: declared
  description: The Job Templates API from Ansible Playbooks — 3 operation(s) for job templates.
  name: Ansible Playbooks Job Templates API
  phrasing_intents:
  - id: listJobTemplates
    intent: List job templates
    question: Which job templates are available to run in Automation Controller?
  - id: createJobTemplate
    intent: Create a playbook job template
    question: How do I create a job template that runs a playbook on a project?
  - id: getJobTemplate
    intent: Retrieve a job template
    question: What playbook and inventory does a given job template use?
  - id: launchJobTemplate
    intent: Launch a job template
    question: How do I run a playbook job template right now?
  phrasing_ops: 4
  slug: ansible-playbooks-job-templates-api
- baseURL: https://your-aap-instance/api/v2/
  baseurl_source: declared
  description: The Jobs API from Ansible Playbooks — 4 operation(s) for jobs.
  name: Ansible Playbooks Jobs API
  phrasing_intents:
  - id: listJobs
    intent: List playbook jobs
    question: Which playbook runs are currently running or have finished?
  - id: getJob
    intent: Get a playbook job
    question: What is the status and output of one playbook run?
  - id: cancelJob
    intent: Cancel a playbook job
    question: Can I stop a playbook run that is still in progress?
  - id: getJobStdout
    intent: Get a playbook job's output
    question: Where can I read the output of a playbook run?
  phrasing_ops: 4
  slug: ansible-playbooks-jobs-api
- baseURL: https://your-aap-instance/api/v2/
  baseurl_source: declared
  description: The Organizations API from Ansible Playbooks — 2 operation(s) for organizations.
  name: Ansible Playbooks Organizations API
  phrasing_intents:
  - id: listOrganizations
    intent: List organizations
    question: Which organizations exist in my Automation Controller?
  - id: createOrganization
    intent: Create an organization
    question: How do I create a new organization for my teams?
  - id: getOrganization
    intent: Get an organization
    question: What are the details of a specific organization?
  - id: patchOrganization
    intent: Rename or resize an organization
    question: Can I rename an existing organization?
  - id: deleteOrganization
    intent: Delete an organization
    question: How do I delete an organization I no longer need?
  phrasing_ops: 5
  slug: ansible-playbooks-organizations-api
- baseURL: https://your-aap-instance/api/v2/
  baseurl_source: declared
  description: The Projects API from Ansible Playbooks — 3 operation(s) for projects.
  name: Ansible Playbooks Projects API
  phrasing_intents:
  - id: listProjects
    intent: List SCM projects
    question: Which SCM projects are configured in Automation Controller?
  - id: createProject
    intent: Create an SCM project
    question: How do I add a new project that pulls playbooks from Git?
  - id: getProject
    intent: Retrieve an SCM project
    question: What SCM type and branch does a given project use?
  - id: updateProject
    intent: Update an SCM project
    question: How do I refresh a project's SCM content on demand?
  phrasing_ops: 4
  slug: ansible-playbooks-projects-api
- baseURL: https://your-aap-instance/api/v2/
  baseurl_source: declared
  description: The Schedules API from Ansible Playbooks — 1 operation(s) for schedules.
  name: Ansible Playbooks Schedules API
  phrasing_intents:
  - id: listSchedules
    intent: List playbook schedules
    question: Which scheduled runs exist for my playbooks?
  phrasing_ops: 1
  slug: ansible-playbooks-schedules-api
- baseURL: https://your-aap-instance/api/v2/
  baseurl_source: declared
  description: The Users API from Ansible Playbooks — 1 operation(s) for users.
  name: Ansible Playbooks Users API
  phrasing_intents:
  - id: listUsers
    intent: List users in Automation Controller
    question: Who are the users in my Automation Controller instance?
  - id: createUser
    intent: Create a user
    question: How do I add a new user to Automation Controller?
  phrasing_ops: 2
  slug: ansible-playbooks-users-api
- baseURL: https://your-aap-instance/api/v2/
  baseurl_source: declared
  description: The Workflow Job Templates API from Ansible Playbooks — 2 operation(s) for workflow job templates.
  name: Ansible Playbooks Workflow Job Templates API
  phrasing_intents:
  - id: listWorkflowJobTemplates
    intent: List workflow job templates
    question: Which workflow job templates are available to run?
  - id: launchWorkflowJobTemplate
    intent: Launch a workflow job template
    question: How do I run a workflow job template?
  phrasing_ops: 2
  slug: ansible-playbooks-workflow-job-templates-api
- baseURL: https://your-aap-instance/api/v2/
  baseurl_source: declared
  description: The Workflow Jobs API from Ansible Playbooks — 1 operation(s) for workflow jobs.
  name: Ansible Playbooks Workflow Jobs API
  phrasing_intents:
  - id: listWorkflowJobs
    intent: List workflow jobs
    question: Which workflow jobs have run in my automation controller?
  phrasing_ops: 1
  slug: ansible-playbooks-workflow-jobs-api
artifact_total: 61
collections:
- collection_type: open
  name: Ansible Automation Controller Playbooks Auth API
  slug: open-ansible-playbooks-auth-api
- collection_type: open
  name: Ansible Automation Controller Playbooks Auth Credentials API
  slug: open-ansible-playbooks-credentials-api
- collection_type: open
  name: Ansible Automation Controller Playbooks Auth Hosts API
  slug: open-ansible-playbooks-hosts-api
- collection_type: open
  name: Ansible Automation Controller Playbooks Auth Inventories API
  slug: open-ansible-playbooks-inventories-api
- collection_type: open
  name: Ansible Automation Controller Playbooks Auth Job Templates API
  slug: open-ansible-playbooks-job-templates-api
- collection_type: open
  name: Ansible Automation Controller Playbooks Auth Jobs API
  slug: open-ansible-playbooks-jobs-api
- collection_type: open
  name: Ansible Automation Controller Playbooks Auth Organizations API
  slug: open-ansible-playbooks-organizations-api
- collection_type: open
  name: Ansible Automation Controller Playbooks Auth Projects API
  slug: open-ansible-playbooks-projects-api
- collection_type: open
  name: Ansible Automation Controller Playbooks Auth Schedules API
  slug: open-ansible-playbooks-schedules-api
- collection_type: open
  name: Ansible Automation Controller Playbooks Auth Users API
  slug: open-ansible-playbooks-users-api
- collection_type: open
  name: Ansible Automation Controller Playbooks Auth Workflow Job Templates API
  slug: open-ansible-playbooks-workflow-job-templates-api
- collection_type: open
  name: Ansible Automation Controller Playbooks Auth Workflow Jobs API
  slug: open-ansible-playbooks-workflow-jobs-api
- collection_type: open
  name: Ansible Automation Controller Playbooks API
  slug: open-ansible-playbooks
common:
- group: commercial
  href: https://artifacts.apis.io/ansible-playbooks/plans/ansible-playbooks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ansible-playbooks-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ansible-playbooks/rate-limits/ansible-playbooks-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ansible-playbooks-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ansible-playbooks/finops/ansible-playbooks-finops.yml
  title: ''
  type: FinOps
  url: finops/ansible-playbooks-finops.yml
- group: other
  href: https://artifacts.apis.io/ansible-playbooks/capabilities/ansible-playbooks-capability-edges.yml
  title: Ansible Playbooks Business Capability Map
  type: CapabilityMap
  url: capabilities/ansible-playbooks-capability-edges.yml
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
- group: agent
  href: https://artifacts.apis.io/ansible-playbooks/agentic-access/ansible-playbooks-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ansible-playbooks-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ansible-playbooks/security/ansible-playbooks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ansible-playbooks-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ansible-playbooks/authentication/ansible-playbooks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ansible-playbooks-authentication.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ansible.com/ansible/latest/getting_started/
- group: other
  title: ''
  type: BestPractices
  url: https://docs.ansible.com/ansible/latest/tips_tricks/ansible_tips_tricks.html
- group: company
  title: ''
  type: Blog
  url: https://www.ansible.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.redhat.com/en/about/terms-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.redhat.com/en/about/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ansible
- group: operate
  title: ''
  type: Forums
  url: https://forum.ansible.com/
- group: docs
  title: Playbook Job Schema
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/ansible-playbooks/refs/heads/main/json-schema/ansible-playbooks-playbook-job-schema.json
- group: docs
  title: Inventory Schema
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/ansible-playbooks/refs/heads/main/json-schema/ansible-playbooks-inventory-schema.json
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/ansible-playbooks/refs/heads/main/vocabulary/ansible-playbooks-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/ansible-playbooks/terms/ansible-playbooks-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ansible-playbooks-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ansible-playbooks/eligibility/ansible-playbooks-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ansible-playbooks-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ansible-playbooks/ai-preferences/ansible-playbooks-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ansible-playbooks-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ansible-playbooks/data-license/ansible-playbooks-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ansible-playbooks-data-license.yml
created: '2024-01-15'
description: A curated collection of APIs, tools, and platforms for managing and executing Ansible playbooks for IT automation, configuration management, and orchestration. Covers the Ansible Automation Platform, AWX, Galaxy, Automation Hub, Runner, and Semaphore APIs that power modern infrastructure automation workflows.
examples:
- key_count: 13
  name: Ansible Playbooks Inventory Example
  slug: ansible-playbooks-inventory-example
- key_count: 17
  name: Ansible Playbooks Playbook Job Example
  slug: ansible-playbooks-playbook-job-example
features:
- description: Launch, monitor, and cancel Ansible playbook runs programmatically via REST API with support for extra vars, limits, and tags.
  name: Playbook Execution via API
- description: Create and manage dynamic and static inventories with groups, hosts, and host variables through the API.
  name: Inventory Management
- description: Securely store SSH keys, cloud credentials, and vault passwords in encrypted credential objects accessible to jobs.
  name: Credential Storage
- description: Chain multiple job templates into orchestrated workflows with conditional success/failure branching.
  name: Workflow Templates
- description: Schedule playbook runs on recurring schedules using rrule-based calendar expressions.
  name: Scheduling
- description: Discover, download, and manage Ansible collections and roles from Galaxy, Automation Hub, or private repositories.
  name: Collections and Role Management
finops:
- has_sources: true
  method: derived
  name: Ansible Playbooks Finops
  primary_unit: ''
  service_category: ''
  slug: ansible-playbooks-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ansible-playbooks.png
integrations:
- description: Deploy and configure OpenShift clusters and workloads using Ansible Automation Platform integrated with OpenShift pipelines.
  name: Red Hat OpenShift
- description: Trigger Ansible job templates from ServiceNow ITSM workflows for automated ticket remediation and change management.
  name: ServiceNow
- description: Use the Ansible Automation Platform GitHub Action to trigger playbook runs as part of GitHub CI/CD workflows.
  name: GitHub Actions
- description: Combine Terraform for infrastructure provisioning with Ansible for post-provisioning configuration management.
  name: Terraform
- description: Use Ansible collections to configure Splunk deployments and automate security alert remediation workflows.
  name: Splunk
json_schemas:
- name: Inventory
  property_count: 13
  slug: ansible-playbooks-inventory
- name: PlaybookJob
  property_count: 17
  slug: ansible-playbooks-playbook-job
json_structures:
- name: Ansible Playbooks Inventory Structure
  property_count: 13
  slug: ansible-playbooks-inventory-structure
- name: Ansible Playbooks Playbook Job Structure
  property_count: 17
  slug: ansible-playbooks-playbook-job-structure
jsonld:
- class_count: 4
  name: Ansible Playbooks Context
  property_count: 20
  slug: ansible-playbooks-context
layout: provider
modified: '2026-09-16'
name: Ansible Playbooks
nav: Providers
network: true
overview: 'Ansible Playbooks publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Auth API, Credentials API, Hosts API, and 15 more. Tagged areas include Ansible, Automation, Configuration Management, DevOps, and Infrastructure as Code.


  The Ansible Playbooks catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ansible Playbooks'' developer surface includes authentication, getting-started guide, engineering blog, and 24 more developer resources.'
plans:
- name: Ansible Playbooks Plans Pricing
  plan_count: 2
  slug: ansible-playbooks-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 5
  name: Ansible Playbooks Rate Limits
  slug: ansible-playbooks-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Ansible Playbooks — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: ansible-playbooks-jsonschema-spectral-rules
score:
  band: developing
  composite: 48.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.97
  coverage:
    artifact_dirs: 29
    catalog_earned: 59.3
    catalog_earned_first_party: 8.0
    catalog_gap: 55.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 9.8
    contract_quality: 55.3
    developer_ergonomics: 60.5
    discoverability: 66.1
    operational_transparency: 35.7
  previous_composite: 48.0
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
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ansible-playbooks/ansible-playbooks-2026-06-20T172018.png
security:
- kind: authentication
  name: Ansible Playbooks Authentication
  slug: ansible-playbooks-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Ansible Playbooks Domain Security
  slug: ansible-playbooks-domain-security
  summary_line: TLSv1.3 · HSTS
slug: ansible-playbooks
tags:
- Ansible
- Automation
- Configuration Management
- DevOps
- Infrastructure as Code
- Orchestration
- Playbooks
use_cases:
- description: Automate the provisioning of cloud resources, VMs, and bare-metal servers using Ansible playbooks triggered via API.
  name: Infrastructure Provisioning
- description: Enforce consistent configuration state across server fleets by scheduling and executing configuration playbooks via API.
  name: Configuration Management
- description: Trigger Ansible playbook runs as deployment steps within Jenkins, GitLab CI, GitHub Actions, and other CI/CD platforms.
  name: CI/CD Pipeline Integration
- description: Run compliance playbooks on demand or on schedule to detect and remediate drift from desired security baseline states.
  name: Compliance and Remediation
- description: Automate network device configuration, firmware upgrades, and compliance checks using Ansible network collections via the API.
  name: Network Automation
website: https://ansible.com
---
