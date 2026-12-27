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
    error_semantics: false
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
  score: 23.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Ansible Automation Platform Agentic Access
  operation_count: 5
  slug: ansible-automation-platform-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 8
apis:
- description: RESTful API for the Ansible Automation Controller (formerly Ansible Tower) providing programmatic access to job templates, workflows, inventories, credentials, projects, and job execution. Supports CR
  name: Ansible Automation Controller API
  slug: controller-api
- description: REST API for Ansible Automation Hub providing access to certified and validated Ansible content collections, roles, and execution environments. Supports searching, downloading, and publishing automati
  name: Ansible Automation Hub API
  slug: hub-api
- description: API for Event-Driven Ansible (EDA) Controller enabling management of rulebooks, activations, and event sources for automated response to infrastructure and application events.
  name: Ansible Event-Driven Automation API
  slug: event-driven-api
- description: REST API for Ansible Galaxy, the community hub for sharing Ansible roles and collections. Supports searching, downloading, and rating community automation content.
  name: Ansible Galaxy API
  slug: galaxy-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: Manage inventories
  name: Ansible Automation Platform Inventories API
  slug: ansible-automation-platform-inventories-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: Manage job templates
  name: Ansible Automation Platform Job Templates API
  slug: ansible-automation-platform-job-templates-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: Manage and execute jobs
  name: Ansible Automation Platform Jobs API
  slug: ansible-automation-platform-jobs-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: Manage projects
  name: Ansible Automation Platform Projects API
  slug: ansible-automation-platform-projects-api
artifact_total: 37
collections:
- collection_type: open
  name: Ansible Automation Controller Inventories API
  slug: open-ansible-automation-platform-inventories-api
- collection_type: open
  name: Ansible Automation Controller Inventories Job Templates API
  slug: open-ansible-automation-platform-job-templates-api
- collection_type: open
  name: Ansible Automation Controller Inventories Jobs API
  slug: open-ansible-automation-platform-jobs-api
- collection_type: open
  name: Ansible Automation Controller Inventories Projects API
  slug: open-ansible-automation-platform-projects-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/ansible-automation-platform/overview
- group: commercial
  href: https://artifacts.apis.io/ansible-automation-platform/plans/ansible-automation-platform-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ansible-automation-platform-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ansible-automation-platform/rate-limits/ansible-automation-platform-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ansible-automation-platform-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ansible-automation-platform/finops/ansible-automation-platform-finops.yml
  title: ''
  type: FinOps
  url: finops/ansible-automation-platform-finops.yml
- group: company
  title: ''
  type: Website
  url: https://ansible.com
- group: agent
  href: https://artifacts.apis.io/ansible-automation-platform/agentic-access/ansible-automation-platform-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ansible-automation-platform-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ansible-automation-platform/security/ansible-automation-platform-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ansible-automation-platform-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ansible-automation-platform/authentication/ansible-automation-platform-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ansible-automation-platform-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ansible
- group: start
  title: ''
  type: Portal
  url: https://docs.ansible.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ansible.com/automation-controller/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ansible.com/ansible/latest/getting_started/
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
  type: Support
  url: https://access.redhat.com/products/ansible-automation-platform
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.redhat.com/en/about/agreements
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.redhat.com/en/about/privacy-policy
- group: learn
  title: ''
  type: Training
  url: https://www.ansible.com/products/training-certification
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/ansibleautomation
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/ansible
- group: commercial
  title: ''
  type: Pricing
  url: https://www.redhat.com/en/technologies/management/ansible/pricing
created: '2024-01-01'
description: Ansible Automation Platform (formerly Ansible Tower) provides a REST API for managing automation workflows, job templates, inventories, credentials, and projects. The API enables programmatic access to the automation controller for launching jobs, managing infrastructure inventory, and orchestrating complex multi-tier deployments across hybrid cloud environments.
features:
- description: Define and manage reusable automation job templates with variables, credentials, and inventory assignments.
  name: Job Template Management
- description: Build multi-step automation workflows with conditional logic, error handling, and approval gates.
  name: Workflow Orchestration
- description: Manage dynamic and static inventories of infrastructure hosts with grouping and variable assignment.
  name: Inventory Management
- description: Fine-grained access control for automation resources with teams, users, and permission assignments.
  name: Role-Based Access Control
- description: Automatically respond to infrastructure events with rulebook-driven automation triggers.
  name: Event-Driven Automation
- description: Discover, install, and manage certified Ansible content collections from Automation Hub.
  name: Content Collections
finops:
- has_sources: false
  method: generated
  name: Ansible Automation Platform Finops
  primary_unit: request
  service_category: API
  slug: ansible-automation-platform-finops
  template: true
image: /assets/icons/ansible-automation-platform.png
integrations:
- description: Integration with Red Hat Satellite for content management and patch automation.
  name: Red Hat Satellite
- description: ITSM integration for change management approval workflows and incident remediation.
  name: ServiceNow
- description: Cloud automation modules for AWS services including EC2, S3, RDS, and CloudFormation.
  name: AWS
- description: Cloud automation modules for Azure services including VMs, AKS, and Azure Resource Manager.
  name: Azure
- description: Infrastructure as code integration for provisioning with Terraform and configuring with Ansible.
  name: Terraform
- description: CI/CD pipeline integration for automated deployment workflows triggered by Jenkins.
  name: Jenkins
jsonld:
- class_count: 3
  name: Ansible Automation Platform Context
  property_count: 9
  slug: ansible-automation-platform-context
layout: provider
modified: '2026-09-16'
name: Ansible Automation Platform
nav: Providers
network: true
overview: 'Ansible Automation Platform is listed with 8 APIs on the [APIs.io](https://apis.io/) network, including Inventories API, Job Templates API, Jobs API, and 5 more. Tagged areas include Automation, Configuration Management, DevOps, Infrastructure as Code, and Orchestration.


  The Ansible Automation Platform catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ansible Automation Platform''s developer surface includes authentication, developer portal, documentation, getting-started guide, engineering blog, support, training material, and 14 more developer resources.'
plans:
- name: Ansible Automation Platform Plans Pricing
  plan_count: 3
  slug: ansible-automation-platform-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 5
  name: Ansible Automation Platform Rate Limits
  slug: ansible-automation-platform-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Ansible Automation Platform API Rules
  rule_count: 12
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 7
  slug: ansible-automation-platform-spectral-rules
score:
  band: thin
  composite: 32.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.16
  coverage:
    artifact_dirs: 15
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 11.4
    contract_quality: 19.8
    developer_ergonomics: 54.7
    discoverability: 71.4
    operational_transparency: 11.9
  previous_composite: 32.2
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
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ansible-automation-platform/ansible-automation-platform-2026-06-20T172017.png
security:
- kind: authentication
  name: Ansible Automation Platform Authentication
  slug: ansible-automation-platform-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Ansible Automation Platform Domain Security
  slug: ansible-automation-platform-domain-security
  summary_line: TLSv1.3 · HSTS
slug: ansible-automation-platform
tags:
- Automation
- Configuration Management
- DevOps
- Infrastructure as Code
- Orchestration
use_cases:
- description: Automate provisioning of servers, networks, and cloud resources across hybrid environments.
  name: Infrastructure Provisioning
- description: Maintain consistent configuration across thousands of servers with idempotent automation.
  name: Configuration Management
- description: Automate application deployment pipelines with rolling updates and rollback capabilities.
  name: Application Deployment
- description: Enforce security policies and compliance standards through automated remediation workflows.
  name: Security Compliance
- description: Automate network device configuration and management across multi-vendor environments.
  name: Network Automation
website: https://ansible.com
---
