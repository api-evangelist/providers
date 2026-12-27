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
    error_semantics: derived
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: BetterCloud Agentic Access
  operation_count: 18
  slug: bettercloud-agentic-access
  summary_line: 18 operations · 9 acting
api_count: 5
apis:
- baseURL: https://api.bettercloud.com/v1
  baseurl_source: declared
  description: Query audit events and activity logs
  name: BetterCloud Events API
  slug: bettercloud-events-api
- baseURL: https://api.bettercloud.com/v1
  baseurl_source: declared
  description: Manage groups and group memberships
  name: BetterCloud Groups API
  slug: bettercloud-groups-api
- baseURL: https://api.bettercloud.com/v1
  baseurl_source: declared
  description: Manage SaaS application integrations and connections
  name: BetterCloud Integrations API
  slug: bettercloud-integrations-api
- baseURL: https://api.bettercloud.com/v1
  baseurl_source: declared
  description: Manage users across integrated SaaS applications
  name: BetterCloud Users API
  slug: bettercloud-users-api
- baseURL: https://api.bettercloud.com/v1
  baseurl_source: declared
  description: Manage automation workflows and triggers
  name: BetterCloud Workflows API
  slug: bettercloud-workflows-api
artifact_total: 115
collections:
- collection_type: postman
  name: BetterCloud Platform Events API
  slug: postman-bettercloud-events-api
- collection_type: postman
  name: BetterCloud Platform Events Groups API
  slug: postman-bettercloud-groups-api
- collection_type: postman
  name: BetterCloud Platform Events Integrations API
  slug: postman-bettercloud-integrations-api
- collection_type: postman
  name: BetterCloud Platform Events Users API
  slug: postman-bettercloud-users-api
- collection_type: postman
  name: BetterCloud Platform Events Workflows API
  slug: postman-bettercloud-workflows-api
- collection_type: open
  name: BetterCloud Platform Events API
  slug: open-bettercloud-events-api
- collection_type: open
  name: BetterCloud Platform Events Groups API
  slug: open-bettercloud-groups-api
- collection_type: open
  name: BetterCloud Platform Events Integrations API
  slug: open-bettercloud-integrations-api
- collection_type: open
  name: BetterCloud Platform Events Users API
  slug: open-bettercloud-users-api
- collection_type: open
  name: BetterCloud Platform Events Workflows API
  slug: open-bettercloud-workflows-api
common:
- group: commercial
  href: https://artifacts.apis.io/bettercloud/plans/bettercloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bettercloud-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bettercloud/rate-limits/bettercloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bettercloud-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bettercloud/finops/bettercloud-finops.yml
  title: ''
  type: FinOps
  url: finops/bettercloud-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.bettercloud.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/bettercloud/overview
- group: agent
  href: https://artifacts.apis.io/bettercloud/agentic-access/bettercloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bettercloud-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bettercloud/security/bettercloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bettercloud-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bettercloud/authentication/bettercloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bettercloud-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bettercloud
- group: start
  title: ''
  type: Portal
  url: https://developer.bettercloud.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://support.bettercloud.com/s/article/BCCINT4000--BetterCloud-API-Overview-bc33451
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bettercloud.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.bettercloud.com/monitor/
- group: operate
  title: ''
  type: Support
  url: https://support.bettercloud.com/s/
- group: start
  title: ''
  type: Login
  url: https://support.bettercloud.com/s/login/
- group: start
  title: ''
  type: Signup
  url: https://www.bettercloud.com/monitor/sign-up/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BetterCloud
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/bettercloud/refs/heads/main/rules/bettercloud-spectral-rules.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/bettercloud/refs/heads/main/vocabulary/bettercloud-vocabulary.yaml
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/BetterCloud/bettercloud-openapi-rules/blob/1fa6df2beb0230a5f63ef7bcf2fc9b35eee0d633/.spectral.yml
created: '2026-03-16'
description: BetterCloud is the end-to-end SaaS management platform that enables IT teams to discover, manage, and secure the growing SaaS environment. The platform provides automated workflows, security policies, and management capabilities for SaaS applications in enterprise environments, handling billions of API calls per day across 100+ SaaS application integrations.
examples:
- key_count: 6
  name: BetterCloud Event Example
  slug: bettercloud-event-example
- key_count: 1
  name: BetterCloud Event List Response Example
  slug: bettercloud-event-list-response-example
- key_count: 3
  name: BetterCloud Group Create Request Example
  slug: bettercloud-group-create-request-example
- key_count: 7
  name: BetterCloud Group Example
  slug: bettercloud-group-example
- key_count: 1
  name: BetterCloud Group List Response Example
  slug: bettercloud-group-list-response-example
- key_count: 2
  name: BetterCloud Group Member Add Request Example
  slug: bettercloud-group-member-add-request-example
- key_count: 4
  name: BetterCloud Group Member Example
  slug: bettercloud-group-member-example
- key_count: 1
  name: BetterCloud Group Member List Response Example
  slug: bettercloud-group-member-list-response-example
- key_count: 0
  name: BetterCloud Group Member Response Example
  slug: bettercloud-group-member-response-example
- key_count: 0
  name: BetterCloud Group Response Example
  slug: bettercloud-group-response-example
- key_count: 5
  name: BetterCloud Integration Example
  slug: bettercloud-integration-example
- key_count: 1
  name: BetterCloud Integration List Response Example
  slug: bettercloud-integration-list-response-example
- key_count: 3
  name: BetterCloud Meta Response Example
  slug: bettercloud-meta-response-example
- key_count: 11
  name: BetterCloud User Example
  slug: bettercloud-user-example
- key_count: 1
  name: BetterCloud User List Response Example
  slug: bettercloud-user-list-response-example
- key_count: 0
  name: BetterCloud User Response Example
  slug: bettercloud-user-response-example
- key_count: 5
  name: BetterCloud User Update Request Example
  slug: bettercloud-user-update-request-example
- key_count: 4
  name: BetterCloud Workflow Create Request Example
  slug: bettercloud-workflow-create-request-example
- key_count: 8
  name: BetterCloud Workflow Example
  slug: bettercloud-workflow-example
- key_count: 1
  name: BetterCloud Workflow List Response Example
  slug: bettercloud-workflow-list-response-example
- key_count: 0
  name: BetterCloud Workflow Response Example
  slug: bettercloud-workflow-response-example
- key_count: 1
  name: BetterCloud Workflow Run Request Example
  slug: bettercloud-workflow-run-request-example
- key_count: 1
  name: BetterCloud Workflow Run Response Example
  slug: bettercloud-workflow-run-response-example
features:
- description: Automate user onboarding and offboarding workflows across all connected SaaS applications.
  name: User Lifecycle Management
- description: Automatically discover all SaaS applications in use across the organization.
  name: SaaS Discovery
- description: Build no-code automation workflows triggered by events, schedules, or manual action.
  name: Automated Workflows
- description: Create and enforce security policies that monitor and remediate violations across SaaS apps.
  name: Security Policy Enforcement
- description: Manage groups and memberships across Google Workspace, Azure AD, and other directory services.
  name: Group Management
- description: Comprehensive audit trail of all actions taken by users and automated workflows.
  name: Audit Logging
- description: Connect and manage 100+ enterprise SaaS applications including Google Workspace, Slack, Salesforce, and more.
  name: SaaS Integrations
- description: Track and optimize SaaS licenses to reduce spend and identify unused seats.
  name: License Management
finops:
- has_sources: false
  method: generated
  name: BetterCloud Finops
  primary_unit: request
  service_category: API
  slug: bettercloud-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bettercloud.png
integrations:
- description: Manage Google Workspace users, groups, Drive files, and calendar access.
  name: Google Workspace
- description: Manage Slack workspace users, channels, and app connections.
  name: Slack
- description: Manage Salesforce user provisioning and deprovisioning.
  name: Salesforce
- description: Manage Microsoft 365 users, licenses, and Azure AD groups.
  name: Microsoft 365
- description: Connect BetterCloud workflows with Okta identity management.
  name: Okta
- description: Trigger BetterCloud workflows from ServiceNow ITSM tickets.
  name: ServiceNow
- description: Integrate SaaS management actions with Jira issue workflows.
  name: Jira
json_schemas:
- name: EventListResponse
  property_count: 2
  slug: bettercloud-event-list-response
- name: Event
  property_count: 6
  slug: bettercloud-event
- name: GroupCreateRequest
  property_count: 3
  slug: bettercloud-group-create-request
- name: GroupListResponse
  property_count: 2
  slug: bettercloud-group-list-response
- name: GroupMemberAddRequest
  property_count: 2
  slug: bettercloud-group-member-add-request
- name: GroupMemberListResponse
  property_count: 1
  slug: bettercloud-group-member-list-response
- name: GroupMemberResponse
  property_count: 1
  slug: bettercloud-group-member-response
- name: GroupMember
  property_count: 4
  slug: bettercloud-group-member
- name: GroupResponse
  property_count: 1
  slug: bettercloud-group-response
- name: Group
  property_count: 7
  slug: bettercloud-group
- name: IntegrationListResponse
  property_count: 1
  slug: bettercloud-integration-list-response
- name: Integration
  property_count: 5
  slug: bettercloud-integration
- name: MetaResponse
  property_count: 3
  slug: bettercloud-meta-response
- name: UserListResponse
  property_count: 2
  slug: bettercloud-user-list-response
- name: UserResponse
  property_count: 1
  slug: bettercloud-user-response
- name: User
  property_count: 11
  slug: bettercloud-user
- name: UserUpdateRequest
  property_count: 5
  slug: bettercloud-user-update-request
- name: WorkflowCreateRequest
  property_count: 4
  slug: bettercloud-workflow-create-request
- name: WorkflowListResponse
  property_count: 2
  slug: bettercloud-workflow-list-response
- name: WorkflowResponse
  property_count: 1
  slug: bettercloud-workflow-response
- name: WorkflowRunRequest
  property_count: 1
  slug: bettercloud-workflow-run-request
- name: WorkflowRunResponse
  property_count: 1
  slug: bettercloud-workflow-run-response
- name: Workflow
  property_count: 8
  slug: bettercloud-workflow
json_structures:
- name: BetterCloud Event List Response Structure
  property_count: 2
  slug: bettercloud-event-list-response-structure
- name: BetterCloud Event Structure
  property_count: 6
  slug: bettercloud-event-structure
- name: BetterCloud Group Create Request Structure
  property_count: 3
  slug: bettercloud-group-create-request-structure
- name: BetterCloud Group List Response Structure
  property_count: 2
  slug: bettercloud-group-list-response-structure
- name: BetterCloud Group Member Add Request Structure
  property_count: 2
  slug: bettercloud-group-member-add-request-structure
- name: BetterCloud Group Member List Response Structure
  property_count: 1
  slug: bettercloud-group-member-list-response-structure
- name: BetterCloud Group Member Response Structure
  property_count: 1
  slug: bettercloud-group-member-response-structure
- name: BetterCloud Group Member Structure
  property_count: 4
  slug: bettercloud-group-member-structure
- name: BetterCloud Group Response Structure
  property_count: 1
  slug: bettercloud-group-response-structure
- name: BetterCloud Group Structure
  property_count: 7
  slug: bettercloud-group-structure
- name: BetterCloud Integration List Response Structure
  property_count: 1
  slug: bettercloud-integration-list-response-structure
- name: BetterCloud Integration Structure
  property_count: 5
  slug: bettercloud-integration-structure
- name: BetterCloud Meta Response Structure
  property_count: 3
  slug: bettercloud-meta-response-structure
- name: BetterCloud User List Response Structure
  property_count: 2
  slug: bettercloud-user-list-response-structure
- name: BetterCloud User Response Structure
  property_count: 1
  slug: bettercloud-user-response-structure
- name: BetterCloud User Structure
  property_count: 11
  slug: bettercloud-user-structure
- name: BetterCloud User Update Request Structure
  property_count: 5
  slug: bettercloud-user-update-request-structure
- name: BetterCloud Workflow Create Request Structure
  property_count: 4
  slug: bettercloud-workflow-create-request-structure
- name: BetterCloud Workflow List Response Structure
  property_count: 2
  slug: bettercloud-workflow-list-response-structure
- name: BetterCloud Workflow Response Structure
  property_count: 1
  slug: bettercloud-workflow-response-structure
- name: BetterCloud Workflow Run Request Structure
  property_count: 1
  slug: bettercloud-workflow-run-request-structure
- name: BetterCloud Workflow Run Response Structure
  property_count: 1
  slug: bettercloud-workflow-run-response-structure
- name: BetterCloud Workflow Structure
  property_count: 8
  slug: bettercloud-workflow-structure
jsonld:
- class_count: 28
  name: Bettercloud Context
  property_count: 24
  slug: bettercloud-context
layout: provider
modified: '2026-05-19'
name: BetterCloud
nav: Providers
network: true
overview: 'BetterCloud is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Events API, Groups API, Integrations API, and 2 more. Tagged areas include Automation, Compliance, Enterprise, IT Operations, and SaaS Management.


  The BetterCloud catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  BetterCloud''s developer surface includes authentication, developer portal, getting-started guide, pricing, engineering blog, support, signup flow, and 13 more developer resources.'
plans:
- name: BetterCloud Plans Pricing
  plan_count: 3
  slug: bettercloud-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 5
  name: BetterCloud Rate Limits
  slug: bettercloud-rate-limits
rules:
- authorship: provider
  effective_rule_count: 41
  extends:
  - spectral:oas
  - https://unpkg.com/@stoplight/spectral-owasp-ruleset@1.4.0/dist/ruleset.js
  - https://raw.githubusercontent.com/BetterCloud/spectral-redos-detector-ruleset/main/dist/ruleset.js
  - ./spectral/ruleset.yml
  name: BetterCloud — bettercloud openapi rules rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 4
  slug: bettercloud-bettercloud-openapi-rules-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: BetterCloud — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: bettercloud-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: BetterCloud API Rules
  rule_count: 34
  severity_counts:
    error: 13
    hint: 0
    info: 2
    warn: 19
  slug: bettercloud-spectral-rules
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.5
  coverage:
    artifact_dirs: 21
    catalog_earned: 59.0
    catalog_earned_first_party: 0.0
    catalog_gap: 56.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 6.1
    contract_quality: 25.5
    developer_ergonomics: 50.0
    discoverability: 78.6
    operational_transparency: 11.9
  previous_composite: 30.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 100.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bettercloud/bettercloud-2026-06-20T173204.png
security:
- kind: authentication
  name: BetterCloud Authentication
  slug: bettercloud-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: BetterCloud Domain Security
  slug: bettercloud-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bettercloud
tags:
- Automation
- Compliance
- Enterprise
- IT Operations
- SaaS Management
- Security
- Workflows
- User Lifecycle
use_cases:
- description: Automatically revoke access and deprovision users across all SaaS applications when an employee leaves.
  name: Employee Offboarding
- description: Automatically provision new employees with appropriate SaaS access based on role and department.
  name: Employee Onboarding
- description: Identify underutilized licenses and redundant applications to reduce SaaS spend.
  name: SaaS Spend Optimization
- description: Immediately suspend and deprovision compromised accounts across all SaaS platforms.
  name: Security Incident Response
- description: Generate audit reports showing who has access to what across all connected SaaS applications.
  name: Compliance Auditing
- description: Periodically review and certify user access to ensure least-privilege principles.
  name: Access Reviews
website: https://www.bettercloud.com/
---
