---
access_model:
  confidence: high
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
  - scopes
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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 26.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Autodesk BIM 360 Agentic Access
  operation_count: 44
  slug: autodesk-bim360-agentic-access
  summary_line: 44 operations · 19 acting
api_count: 2
apis:
- description: Automates setting up projects, assigning project admins, managing member and partner company directories, and synchronizing data with external systems. Enables programmatic control of BIM 360 account-
  name: BIM 360 Account Admin API
  slug: bim-360-account-admin-api
- description: Creates, tracks, and updates issues within BIM 360 projects. Issues are items created for tracking, managing, and communicating problems and other points of concern through to resolution. Version 2 of
  name: BIM 360 Issues API
  slug: bim-360-issues-api
- description: Connects BIM APIs to access, upload, and share 2D plans, 3D BIM models, and any other project documents to maximize collaboration. Provides programmatic access to BIM 360 Docs for document storage and
  name: BIM 360 Document Management API
  slug: bim-360-document-management-api
- description: Creates and manages assets in the BIM 360 Assets service, allowing developers to define settings such as categories, custom attributes, and sets of statuses. Provides full programmatic access to asset
  name: BIM 360 Assets API
  slug: bim-360-assets-api
- description: Provides access to cost and budget changes within construction projects, including budget, contract, and change order information. Enables integration with financial systems and programmatic managemen
  name: BIM 360 Cost Management API
  slug: bim-360-cost-management-api
- description: Provides full access to model coordination services used by the BIM 360 Model Coordination web application. Enables detection and management of clashes and issues that arise when 3D models from differ
  name: BIM 360 Model Coordination API
  slug: bim-360-model-coordination-api
- description: Creates, tracks, and updates RFIs (Requests for Information) within BIM 360 projects. Provides programmatic access to the RFI workflow, enabling integration with external project management and commun
  name: BIM 360 RFIs API
  slug: bim-360-rfis-api
- description: Creates and tracks quality checklists within BIM 360 projects. Supports field inspection workflows and quality assurance processes by providing programmatic access to checklist templates and responses
  name: BIM 360 Checklists API
  slug: bim-360-checklists-api
- description: Retrieves aggregated data from BIM 360 services including Admin, Issues, Locations, Submittals, Cost, and RFIs. Enables bulk data extraction for analytics, reporting, and integration with business int
  name: BIM 360 Data Connector API
  slug: bim-360-data-connector-api
- description: Manages and shares the hierarchy of building areas within construction projects. Provides programmatic access to location trees used to organize and contextualize issues, assets, and other project dat
  name: BIM 360 Locations API
  slug: bim-360-locations-api
- description: Creates, retrieves, and deletes links between entities across domains in BIM 360. Enables cross-domain data linking between issues, RFIs, assets, documents, and other project entities to provide trace
  name: BIM 360 Relationships API
  slug: bim-360-relationships-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Account Users API from Autodesk BIM 360 — 6 operation(s) for account users.
  name: Autodesk BIM 360 Account Users API
  slug: autodesk-bim360-account-users-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Business Units API from Autodesk BIM 360 — 1 operation(s) for business units.
  name: Autodesk BIM 360 Business Units API
  slug: autodesk-bim360-business-units-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Companies API from Autodesk BIM 360 — 7 operation(s) for companies.
  name: Autodesk BIM 360 Companies API
  slug: autodesk-bim360-companies-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Issue Attachments API from Autodesk BIM 360 — 3 operation(s) for issue attachments.
  name: Autodesk BIM 360 Issue Attachments API
  slug: autodesk-bim360-issue-attachments-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Issue Attribute Definitions API from Autodesk BIM 360 — 1 operation(s) for issue attribute definitions.
  name: Autodesk BIM 360 Issue Attribute Definitions API
  slug: autodesk-bim360-issue-attribute-definitions-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Issue Attribute Mappings API from Autodesk BIM 360 — 1 operation(s) for issue attribute mappings.
  name: Autodesk BIM 360 Issue Attribute Mappings API
  slug: autodesk-bim360-issue-attribute-mappings-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Issue Comments API from Autodesk BIM 360 — 1 operation(s) for issue comments.
  name: Autodesk BIM 360 Issue Comments API
  slug: autodesk-bim360-issue-comments-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Issue Root Cause Categories API from Autodesk BIM 360 — 1 operation(s) for issue root cause categories.
  name: Autodesk BIM 360 Issue Root Cause Categories API
  slug: autodesk-bim360-issue-root-cause-categories-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Issue Types API from Autodesk BIM 360 — 1 operation(s) for issue types.
  name: Autodesk BIM 360 Issue Types API
  slug: autodesk-bim360-issue-types-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Issues API from Autodesk BIM 360 — 2 operation(s) for issues.
  name: Autodesk BIM 360 Issues API
  slug: autodesk-bim360-issues-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Issues Profile API from Autodesk BIM 360 — 1 operation(s) for issues profile.
  name: Autodesk BIM 360 Issues Profile API
  slug: autodesk-bim360-issues-profile-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Project Users API from Autodesk BIM 360 — 3 operation(s) for project users.
  name: Autodesk BIM 360 Project Users API
  slug: autodesk-bim360-project-users-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The Projects API from Autodesk BIM 360 — 3 operation(s) for projects.
  name: Autodesk BIM 360 Projects API
  slug: autodesk-bim360-projects-api
- baseURL: https://developer.api.autodesk.com
  baseurl_source: declared
  description: The User Projects API from Autodesk BIM 360 — 1 operation(s) for user projects.
  name: Autodesk BIM 360 User Projects API
  slug: autodesk-bim360-user-projects-api
artifact_total: 60
collections:
- collection_type: open
  name: Construction.Account.Admin Account Users API
  slug: open-autodesk-bim360-account-users-api
- collection_type: open
  name: Construction.Account.Admin Account Users Business Units API
  slug: open-autodesk-bim360-business-units-api
- collection_type: open
  name: Construction.Account.Admin Account Users Companies API
  slug: open-autodesk-bim360-companies-api
- collection_type: open
  name: Construction.Account.Admin Account Users Issue Attachments API
  slug: open-autodesk-bim360-issue-attachments-api
- collection_type: open
  name: Construction.Account.Admin Account Users Issue Attribute Definitions API
  slug: open-autodesk-bim360-issue-attribute-definitions-api
- collection_type: open
  name: Construction.Account.Admin Account Users Issue Attribute Mappings API
  slug: open-autodesk-bim360-issue-attribute-mappings-api
- collection_type: open
  name: Construction.Account.Admin Account Users Issue Comments API
  slug: open-autodesk-bim360-issue-comments-api
- collection_type: open
  name: Construction.Account.Admin Account Users Issue Root Cause Categories API
  slug: open-autodesk-bim360-issue-root-cause-categories-api
- collection_type: open
  name: Construction.Account.Admin Account Users Issue Types API
  slug: open-autodesk-bim360-issue-types-api
- collection_type: open
  name: Construction.Account.Admin Account Users Issues API
  slug: open-autodesk-bim360-issues-api
- collection_type: open
  name: Construction.Account.Admin Account Users Issues Profile API
  slug: open-autodesk-bim360-issues-profile-api
- collection_type: open
  name: Construction.Account.Admin Account Users Project Users API
  slug: open-autodesk-bim360-project-users-api
- collection_type: open
  name: Construction.Account.Admin Account Users Projects API
  slug: open-autodesk-bim360-projects-api
- collection_type: open
  name: Construction.Account.Admin Account Users User Projects API
  slug: open-autodesk-bim360-user-projects-api
common:
- group: other
  href: https://artifacts.apis.io/autodesk-bim360/capabilities/autodesk-bim360-capability-edges.yml
  title: Autodesk BIM 360 Business Capability Map
  type: CapabilityMap
  url: capabilities/autodesk-bim360-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/autodesk-bim360/agentic-access/autodesk-bim360-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/autodesk-bim360-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/autodesk-bim360/security/autodesk-bim360-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autodesk-bim360-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/autodesk-bim360/authentication/autodesk-bim360-authentication.yml
  title: ''
  type: Authentication
  url: authentication/autodesk-bim360-authentication.yml
- group: auth
  href: https://artifacts.apis.io/autodesk-bim360/scopes/autodesk-bim360-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/autodesk-bim360-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://construction.autodesk.com/products/autodesk-bim-360/
- group: docs
  title: ''
  type: Documentation
  url: https://aps.autodesk.com/en/docs/bim360/v1/overview/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/autodesk-platform-services
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/autodeskplatformservices/
- group: company
  title: ''
  type: Blog
  url: https://aps.autodesk.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://aps.autodesk.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://health.autodesk.com
- group: other
  title: ''
  type: X
  url: https://twitter.com/BIM360
- group: commercial
  href: https://artifacts.apis.io/autodesk-bim360/plans/autodesk-bim360-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/autodesk-bim360-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/autodesk-bim360/rate-limits/autodesk-bim360-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/autodesk-bim360-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/autodesk-bim360/finops/autodesk-bim360-finops.yml
  title: ''
  type: FinOps
  url: finops/autodesk-bim360-finops.yml
created: '2026-06-13'
description: Autodesk BIM 360 is a cloud-based construction project management platform that provides a comprehensive suite of REST APIs enabling developers to integrate construction workflows into custom applications. The platform supports managing projects, documents, issues, RFIs, submittals, quality checklists, assets, cost management, and field reports throughout the construction lifecycle. BIM 360 APIs use OAuth 2.0 authentication through Autodesk Platform Services (APS) and allow teams to automate project setup, synchronize data with external systems, and extend platform capabilities. The APIs cover account administration, document management, model coordination, and field management, making it a central hub for construction data integration and workflow automation.
examples:
- key_count: 19
  name: Autodesk BIM 360 Issue Example
  slug: autodesk-bim360-issue-example
- key_count: 24
  name: Autodesk BIM 360 Project Example
  slug: autodesk-bim360-project-example
- key_count: 12
  name: Autodesk BIM 360 User Example
  slug: autodesk-bim360-user-example
finops:
- has_sources: false
  method: generated
  name: Autodesk BIM 360 Finops
  primary_unit: ''
  service_category: ''
  slug: autodesk-bim360-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/autodesk-bim360.png
json_schemas:
- name: attachment
  property_count: 20
  slug: autodesk-bim360-attachment
- name: BusinessUnit
  property_count: 8
  slug: autodesk-bim360-businessunit
- name: comment
  property_count: 10
  slug: autodesk-bim360-comment
- name: Company
  property_count: 15
  slug: autodesk-bim360-company
- name: Issue
  property_count: 42
  slug: autodesk-bim360-issue
- name: Project
  property_count: 37
  slug: autodesk-bim360-project
- name: ProjectUser
  property_count: 27
  slug: autodesk-bim360-projectuser
- name: Role
  property_count: 7
  slug: autodesk-bim360-role
- name: User
  property_count: 27
  slug: autodesk-bim360-user
jsonld:
- class_count: 23
  name: Autodesk Bim360 Context
  property_count: 38
  slug: autodesk-bim360-context
layout: provider
modified: '2026-06-13'
name: Autodesk BIM 360
nav: Providers
network: true
overview: 'Autodesk BIM 360 publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Account Users API, Business Units API, Companies API, and 22 more. Tagged areas include Construction, Project Management, BIM, Document Management, and Field Management.


  The Autodesk BIM 360 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Autodesk BIM 360''s developer surface includes authentication, documentation, engineering blog, pricing, and 12 more developer resources.'
plans:
- name: Autodesk BIM 360 Plans Pricing
  plan_count: 4
  slug: autodesk-bim360-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Autodesk BIM 360 Rate Limits
  slug: autodesk-bim360-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Autodesk BIM 360 — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: autodesk-bim360-jsonschema-spectral-rules
scopes:
- name: Autodesk BIM 360 Scopes
  scope_count: 17
  slug: autodesk-bim360-scopes
  summary_line: 17 scopes · clientCredentials/implicit/authorizationCode
score:
  band: thin
  composite: 35.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 32.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.21
  coverage:
    artifact_dirs: 20
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 58.6
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 35.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/autodesk-bim360/autodesk-bim360-2026-06-20T172629.png
security:
- kind: authentication
  name: Autodesk BIM 360 Authentication
  slug: autodesk-bim360-authentication
  summary_line: oauth2 · 3 schemes
- kind: domain-security
  name: Autodesk BIM 360 Domain Security
  slug: autodesk-bim360-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: autodesk-bim360
tags:
- Construction
- Project Management
- BIM
- Document Management
- Field Management
- Issues Tracking
- Cost Management
- Model Coordination
- RFIs
- Checklists
website: https://construction.autodesk.com/products/autodesk-bim-360/
---
