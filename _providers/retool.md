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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Retool Agentic Access
  operation_count: 17
  slug: retool-agentic-access
  summary_line: 17 operations · 10 acting
api_count: 1
apis:
- description: Retool implements a subset of the SCIM 2.0 API for automated user provisioning and group mapping through identity providers like Okta and Azure Active Directory (Entra ID). Available on Enterprise pla
  name: Retool SCIM 2.0 API
  slug: retool-scim-api
- description: Retool's low-code platform provides a visual development environment with 100+ pre-built components, native connectors to 70+ data sources, AI-powered app generation (AppGen), workflow automation, bui
  name: Retool Platform
  slug: retool-platform
- baseURL: https://api.retool.com/v1
  baseurl_source: spec
  description: Create and manage Retool applications. Apps are the core visual building blocks created in the Retool editor.
  name: Retool Apps API
  phrasing_intents:
  - id: listApps
    intent: List all apps in the organization
    question: Which apps exist across my whole Retool organization?
  - id: createApp
    intent: Create a new empty app
    question: How do I create a blank new app to build a dashboard in?
  - id: getApp
    intent: Get an app's details
    question: What are the configuration and access settings of one app?
  - id: updateApp
    intent: Rename or move an app
    question: How do I rename an existing app?
  - id: deleteApp
    intent: Permanently delete an app
    question: How do I delete an app I no longer use?
  phrasing_ops: 5
  slug: retool-apps-api
- baseURL: https://api.retool.com/v1
  baseurl_source: spec
  description: Organize apps, resources, and workflows into folders for better team organization.
  name: Retool Folders API
  phrasing_intents:
  - id: listFolders
    intent: List folders in the organization
    question: Which folders exist in my Retool organization?
  - id: createFolder
    intent: Create a folder to organize apps, resources or workflows
    question: How do I create a folder to group my apps?
  phrasing_ops: 2
  slug: retool-folders-api
- baseURL: https://api.retool.com/v1
  baseurl_source: spec
  description: Manage groups and group membership. Groups control access to apps, resources, and workflows within the organization.
  name: Retool Groups API
  phrasing_intents:
  - id: listGroups
    intent: List all groups in the organization
    question: Which groups exist in my Retool organization?
  - id: createGroup
    intent: Create a new group
    question: How do I create a group to organize users?
  - id: addGroupMember
    intent: Add a user to a group
    question: How do I give a user access to everything a group owns?
  - id: removeGroupMember
    intent: Remove a user from a group
    question: How do I take a user's access away by removing them from a group?
  phrasing_ops: 4
  slug: retool-groups-api
- baseURL: https://api.retool.com/v1
  baseurl_source: spec
  description: Manage data source connections (databases, APIs, services) that power Retool queries.
  name: Retool Resources API
  phrasing_intents:
  - id: listResources
    intent: List data source connections
    question: Which databases and third-party integrations are configured in my organization?
  phrasing_ops: 1
  slug: retool-resources-api
- baseURL: https://api.retool.com/v1
  baseurl_source: spec
  description: Create, read, update, and delete users within a Retool organization. Manage user roles (admin, standard, end-user) and activation status.
  name: Retool Users API
  phrasing_intents:
  - id: listUsers
    intent: List all users in the organization
    question: Who are all the users in my Retool organization?
  - id: createUser
    intent: Add a new user to the organization
    question: How do I invite a new person to my Retool organization?
  - id: getUser
    intent: Get a user's profile and groups
    question: What admin status and group memberships does a particular user have?
  - id: updateUser
    intent: Update a user's name, admin status or disable them
    question: How do I make an existing user an administrator?
  - id: deleteUser
    intent: Permanently remove a user
    question: What happens to a user's access when I delete them?
  phrasing_ops: 5
  slug: retool-users-api
artifact_total: 53
collections:
- collection_type: postman
  name: Retool Management Apps API
  slug: postman-retool-apps-api
- collection_type: postman
  name: Retool Management Apps Folders API
  slug: postman-retool-folders-api
- collection_type: postman
  name: Retool Management Apps Groups API
  slug: postman-retool-groups-api
- collection_type: postman
  name: Retool Management Apps Resources API
  slug: postman-retool-resources-api
- collection_type: postman
  name: Retool Management Apps Users API
  slug: postman-retool-users-api
- collection_type: open
  name: Retool Management Apps API
  slug: open-retool-apps-api
- collection_type: open
  name: Retool Management Apps Folders API
  slug: open-retool-folders-api
- collection_type: open
  name: Retool Management Apps Groups API
  slug: open-retool-groups-api
- collection_type: open
  name: Retool Management API
  slug: open-retool-management-api
- collection_type: open
  name: Retool Management Apps Resources API
  slug: open-retool-resources-api
- collection_type: open
  name: Retool Management Apps Users API
  slug: open-retool-users-api
common:
- group: commercial
  href: https://artifacts.apis.io/retool/plans/retool-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/retool-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/retool/rate-limits/retool-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/retool-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/retool/finops/retool-finops.yml
  title: ''
  type: FinOps
  url: finops/retool-finops.yml
- group: other
  href: https://artifacts.apis.io/retool/capabilities/retool-capability-edges.yml
  title: Retool Business Capability Map
  type: CapabilityMap
  url: capabilities/retool-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/retool/overview
- group: agent
  href: https://artifacts.apis.io/retool/agentic-access/retool-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/retool-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/retool/security/retool-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/retool-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/retool/security/retool-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/retool-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/retool/authentication/retool-authentication.yml
  title: ''
  type: Authentication
  url: authentication/retool-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://retool.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.retool.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.retool.com/reference/api/v2
- group: company
  title: ''
  type: Blog
  url: https://retool.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://retool.com/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.retool.com
- group: operate
  title: ''
  type: Support
  url: https://support.retool.com
- group: operate
  title: ''
  type: Community
  url: https://community.retool.com
- group: build
  title: ''
  type: GitHub
  url: https://github.com/tryretool
- group: commercial
  title: ''
  type: Pricing
  url: https://retool.com/pricing
- group: start
  title: ''
  type: Login
  url: https://login.retool.com
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/retool
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tryretool
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/retool/refs/heads/main/openapi/retool-management-api-openapi.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/retool/refs/heads/main/vocabulary/retool-vocabulary.yml
- group: build
  title: ''
  type: Integrations
  url: https://retool.com/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.retool.com/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tryretool/agent-plugins
created: '2025-01-08'
description: Retool is a low-code platform for building internal tools, dashboards, and admin panels quickly using pre-built UI components that connect to any database or API. Retool provides a management REST API for programmatically administering users, groups, apps, resources, permissions, and source control integrations. It supports enterprise features including SSO, SCIM 2.0 provisioning, self-hosting, and AI-powered app generation.
examples:
- key_count: 2
  name: Retool Create User Example
  slug: retool-create-user-example
- key_count: 2
  name: Retool List Groups Example
  slug: retool-list-groups-example
- key_count: 2
  name: Retool List Users Example
  slug: retool-list-users-example
finops:
- has_sources: true
  method: derived
  name: Retool Finops
  primary_unit: builder
  service_category: ''
  slug: retool-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/retool.png
json_schemas:
- name: AddGroupMemberRequest
  property_count: 1
  slug: retool-add-group-member-request
- name: AppListResponse
  property_count: 2
  slug: retool-app-list-response
- name: Retool App
  property_count: 8
  slug: retool-app
- name: CreateAppRequest
  property_count: 3
  slug: retool-create-app-request
- name: CreateFolderRequest
  property_count: 3
  slug: retool-create-folder-request
- name: CreateGroupRequest
  property_count: 1
  slug: retool-create-group-request
- name: CreateUserRequest
  property_count: 5
  slug: retool-create-user-request
- name: FolderListResponse
  property_count: 1
  slug: retool-folder-list-response
- name: Folder
  property_count: 5
  slug: retool-folder
- name: GroupListResponse
  property_count: 1
  slug: retool-group-list-response
- name: Retool Group
  property_count: 5
  slug: retool-group
- name: ResourceListResponse
  property_count: 1
  slug: retool-resource-list-response
- name: UpdateAppRequest
  property_count: 3
  slug: retool-update-app-request
- name: UpdateUserRequest
  property_count: 4
  slug: retool-update-user-request
- name: UserListResponse
  property_count: 4
  slug: retool-user-list-response
- name: Retool User
  property_count: 10
  slug: retool-user
json_structures:
- name: Retool Management Api Structure
  property_count: 0
  slug: retool-management-api-structure
jsonld:
- class_count: 13
  name: Retool Context
  property_count: 13
  slug: retool-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.retool.com over HTTP.
  name: Retool MCP Server
  slug: retool
modified: '2026-05-19'
name: Retool
nav: Providers
network: true
overview: 'Retool publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Apps API, Folders API, Groups API, and 4 more. Tagged areas include Admin Panel, Dashboards, Internal Tools, Low-Code, and No-Code.


  The Retool catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Retool''s developer surface includes authentication, documentation, API reference, engineering blog, changelog, support, GitHub presence, and 20 more developer resources.'
plans:
- name: Retool Plans Pricing
  plan_count: 8
  slug: retool-plans-pricing
- name: Retool Price Estimates
  plan_count: 0
  slug: retool-price-estimates
random_paper: 21
rate_limits:
- limit_count: 3
  name: Retool Rate Limits
  slug: retool-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Retool — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: retool-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Retool — management api rules
  rule_count: 9
  severity_counts:
    error: 3
    hint: 2
    info: 0
    warn: 4
  slug: retool-management-api-rules
- authorship: generated
  effective_rule_count: 60
  extends:
  - spectral:oas
  name: Retool API Rules
  rule_count: 19
  severity_counts:
    error: 17
    hint: 0
    info: 1
    warn: 1
  slug: retool-rules
score:
  band: developing
  composite: 49.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.74
  coverage:
    artifact_dirs: 40
    catalog_earned: 65.5
    catalog_earned_first_party: 12.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 71.1
    developer_ergonomics: 33.1
    discoverability: 66.7
    operational_transparency: 40.5
  previous_composite: 49.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/retool/retool-2026-06-20T193043.png
security:
- kind: authentication
  name: Retool Authentication
  slug: retool-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Retool Domain Security
  slug: retool-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Retool Vulnerability Disclosure
  slug: retool-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Retool Trust Center
  slug: retool-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 1
skills:
- name: retool-apps
  slug: retool-apps
  url: https://artifacts.apis.io/retool/skills/retool-apps.md
slug: retool
tags:
- Admin Panel
- Dashboards
- Internal Tools
- Low-Code
- No-Code
website: https://retool.com/
---
