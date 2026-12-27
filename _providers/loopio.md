---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.loopio.com/data/v2
  baseurl_source: declared
  description: An asynchronous endpoint
  name: Loopio Asynchronous API
  phrasing_intents:
  - id: bulkCreateLibraryEntries
    intent: Bulk create library entries
    question: Can I create many library entries in one request?
  - id: getMegeVariableDeleteStatus
    intent: Check a merge variable delete task
    question: Has my request to delete merge variables finished?
  - id: getAsyncStatus
    intent: Check the status of an async request
    question: Is my queued asynchronous request done yet?
  - id: getProjectTemplateCopyAsyncStatus
    intent: Check a project-from-template copy task
    question: Has my project template copy finished?
  phrasing_ops: 4
  slug: loopio-asynchronous-api
- baseURL: https://api.loopio.com/data/v2
  baseurl_source: declared
  description: The CRM API from Loopio — 2 operation(s) for crm.
  name: Loopio CRM API
  phrasing_intents:
  - id: listCRMProjects
    intent: List projects on a CRM opportunity
    question: Which Loopio projects are linked to a given Salesforce opportunity?
  - id: createOpportunityLink
    intent: Link a project to a CRM opportunity
    question: How do I link a Loopio project to a Salesforce opportunity?
  phrasing_ops: 2
  slug: loopio-crm-api
- baseURL: https://api.loopio.com/data/v2
  baseurl_source: declared
  description: Create and manage Custom Project Fields
  name: Loopio Custom Project Fields API
  phrasing_intents:
  - id: getCustomProjectFieldValuesForProject
    intent: Get custom field values for a project
    question: What values are stored in my custom project fields?
  - id: setCustomProjectFieldValuesForProject
    intent: Edit custom field values for a project
    question: How do I update the values of custom fields on a project?
  - id: listCustomProjectFields
    intent: List custom project fields
    question: What custom project fields are defined?
  - id: createCustomProjectField
    intent: Create a custom project field
    question: How do I add a new custom field to projects?
  - id: getCustomProjectField
    intent: Get a custom project field
    question: What type and instructions does a custom field have?
  - id: updateCustomProjectField
    intent: Update a custom project field
    question: Can I change the instructions on an existing custom field?
  - id: deleteCustomProjectField
    intent: Delete a custom project field
    question: How do I remove a custom field from projects?
  phrasing_ops: 7
  slug: loopio-custom-project-fields-api
- baseURL: https://api.loopio.com/data/v2
  baseurl_source: declared
  description: Get information about Customer instances
  name: Loopio Customers API
  phrasing_intents:
  - id: getCustomerActiveLanguages
    intent: List languages used in a customer's library entries
    question: Which languages are in use across a customer's library entries?
  - id: getCustomer
    intent: Get a customer's id and guid
    question: What id and guid does a customer have?
  phrasing_ops: 2
  slug: loopio-customers-api
- baseURL: https://api.loopio.com/data/v2
  baseurl_source: declared
  description: Manage Loopio files
  name: Loopio Files API
  phrasing_intents:
  - id: showFile
    intent: Get a file's details
    question: How do I see the details of a file I uploaded?
  - id: deleteFile
    intent: Delete a file
    question: How do I delete a file I no longer need?
  - id: addProjectSourceDocument
    intent: Attach a source document to a project
    question: How do I add a file as a source document to a project?
  - id: listProjectSourceDocuments
    intent: List a project's source documents
    question: Which source files are attached to a project?
  phrasing_ops: 4
  slug: loopio-files-api
- baseURL: https://api.loopio.com/data/v2
  baseurl_source: declared
  description: Create and manage Library Entries
  name: Loopio Library Entries API
  phrasing_intents:
  - id: listLibraryEntries
    intent: List library entries
    question: Which library entries can I interact with?
  - id: createLibraryEntry
    intent: Create a library entry
    question: How do I add a new library entry with questions and an answer?
  - id: bulkCreateLibraryEntries
    intent: Create many library entries at once
    question: Can I create several library entries in one request?
  - id: getLibraryEntry
    intent: Get a library entry
    question: What questions and answer does a library entry contain?
  - id: updateLibraryEntry
    intent: Update a library entry's core properties
    question: Can I change the core properties of an existing library entry?
  - id: deleteLibraryEntry
    intent: Delete a library entry
    question: How do I delete a library entry?
  - id: getLibraryEntryFiles
    intent: List a library entry's attachments
    question: Which attachments are attached to a library entry?
  - id: uploadLibraryEntryAttachment
    intent: Upload an attachment to a library entry
    question: How do I attach a file to a library entry?
  phrasing_ops: 12
  slug: loopio-library-entries-api
- baseURL: https://api.loopio.com/data/v2
  baseurl_source: declared
  description: Reusable Library/Project-wide variables
  name: Loopio Merge Variables API
  phrasing_intents:
  - id: getMegeVariableDeleteStatus
    intent: Check a merge variable deletion task
    question: Has my request to delete a merge variable finished?
  - id: listMergeVariables
    intent: List merge variables
    question: Which merge variables are defined in my account?
  - id: createMergeVariable
    intent: Create a merge variable
    question: How do I add a new merge variable with a value?
  - id: getMergeVariable
    intent: Get a merge variable
    question: What value is stored in a particular merge variable?
  - id: updateMergeVariable
    intent: Update a merge variable
    question: How do I change the value of an existing merge variable?
  - id: deleteMergeVariable
    intent: Delete a merge variable
    question: How do I delete a merge variable?
  - id: getMergeVariableHistory
    intent: View a merge variable's edit history
    question: Who changed a merge variable and when?
  - id: getMergeVariableValuesForProject
    intent: Get merge variable values for a project
    question: What values do the merge variables have in a project?
  phrasing_ops: 9
  slug: loopio-merge-variables-api
- baseURL: https://api.loopio.com/data/v2
  baseurl_source: declared
  description: Get Information about Project Templates
  name: Loopio Project Templates API
  phrasing_intents:
  - id: listProjectTemplates
    intent: List published project templates
    question: Which project templates have been published?
  phrasing_ops: 1
  slug: loopio-project-templates-api
- baseURL: https://api.loopio.com/data/v2
  baseurl_source: declared
  description: Create and manage Projects
  name: Loopio Projects API
  phrasing_intents:
  - id: getProjectComplianceSets
    intent: List a project's compliance sets
    question: Which compliance sets are defined for a project?
  - id: createComplianceSet
    intent: Create a compliance set on a project
    question: How do I add a new compliance set to a project?
  - id: getProjectComplianceSet
    intent: Get one compliance set on a project
    question: What options does a specific compliance set on a project contain?
  - id: updateProjectComplianceSet
    intent: Update a compliance set on a project
    question: Can I rename an existing compliance set on a project?
  - id: deleteProjectComplianceSet
    intent: Delete a compliance set from a project
    question: How do I remove a compliance set from a project?
  - id: listProjects
    intent: List projects I can interact with
    question: Which projects can I work with?
  - id: createProject
    intent: Create a project
    question: How do I create a new project?
  - id: getProject
    intent: Get a project's data
    question: What are the details of a project?
  phrasing_ops: 42
  slug: loopio-projects-api
- baseURL: https://api.loopio.com/data/v2
  baseurl_source: declared
  description: The Roles API from Loopio — 2 operation(s) for roles.
  name: Loopio Roles API
  phrasing_intents:
  - id: listRoles
    intent: List user roles
    question: What roles are available for users in Loopio?
  - id: getRole
    intent: Get a user role
    question: How do I look up one user role by its ID?
  phrasing_ops: 2
  slug: loopio-roles-api
- baseURL: https://api.loopio.com/data/v2
  baseurl_source: declared
  description: View accessible stacks or Library structure
  name: Loopio Stacks API
  phrasing_intents:
  - id: listStacks
    intent: List accessible stacks
    question: Which stacks can I access?
  phrasing_ops: 1
  slug: loopio-stacks-api
- baseURL: https://api.loopio.com/data/v2
  baseurl_source: declared
  description: Create and manage Tags
  name: Loopio Tags API
  phrasing_intents:
  - id: getTags
    intent: List available tags
    question: What tags are available in Loopio?
  phrasing_ops: 1
  slug: loopio-tags-api
- baseURL: https://api.loopio.com/data/v2
  baseurl_source: declared
  description: Get Information about Teams
  name: Loopio Teams API
  phrasing_intents:
  - id: listTeams
    intent: List teams
    question: Which teams exist in our Loopio account?
  - id: getTeam
    intent: Get a team's data
    question: What is the name and description of a team?
  phrasing_ops: 2
  slug: loopio-teams-api
- baseURL: https://api.loopio.com/data/v2
  baseurl_source: declared
  description: Create and manage Users
  name: Loopio Users API
  phrasing_intents:
  - id: bulkAssignBusinessUnitUsers
    intent: Assign users to business units
    question: How do I assign several users to a business unit at once?
  - id: identifyUser
    intent: Get my own user details from a JWT
    question: How can I find out which user a JWT belongs to?
  - id: listUsers
    intent: List users
    question: Who are the users in my account?
  - id: createUser
    intent: Create a user
    question: How do I add a new user to my account?
  - id: bulkUserDisableByEmail
    intent: Disable users by email
    question: How do I deactivate several users at once when I only have their emails?
  - id: bulkResendActivationEmail
    intent: Resend activation emails to pending users
    question: How do I send activation emails again to pending users?
  - id: bulkAssignRole
    intent: Assign a role to users
    question: How do I give a role to many users in one request?
  - id: bulkAssignUsersToTeams
    intent: Replace users' team memberships
    question: How do I assign users to teams and replace their existing teams?
  phrasing_ops: 11
  slug: loopio-users-api
- baseURL: https://api.loopio.com/data/v2
  baseurl_source: declared
  description: Create & Manage webhook subscriptions
  name: Loopio Webhooks API
  phrasing_intents:
  - id: listWebhookSubscriptions
    intent: List my webhook subscriptions
    question: Which events am I currently subscribed to?
  - id: createWebhookSubscription
    intent: Subscribe to events with a webhook
    question: How do I start receiving webhook notifications for events?
  - id: getWebhookSubscription
    intent: Get a webhook subscription
    question: What events and URL does a specific webhook subscription use?
  - id: updateWebhookSubscription
    intent: Change a webhook subscription
    question: How do I change the events a webhook listens for?
  - id: cancelWebhookSubscription
    intent: Cancel a webhook subscription
    question: How do I stop receiving webhook notifications?
  - id: refreshWebhookSigningSecret
    intent: Rotate a webhook's signing secret
    question: How do I rotate the signing secret on a webhook?
  phrasing_ops: 6
  slug: loopio-webhooks-api
artifact_total: 26
asyncapis:
- description: ''
  name: Loopio Events Webhooks
  slug: loopio-events-webhooks
common:
- group: other
  href: https://artifacts.apis.io/loopio/capabilities/loopio-capability-edges.yml
  title: Loopio Business Capability Map
  type: CapabilityMap
  url: capabilities/loopio-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/loopio/security/loopio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loopio-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/loopio/scopes/loopio-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/loopio-scopes.yml
- group: auth
  href: https://artifacts.apis.io/loopio/authentication/loopio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/loopio-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://loopio.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.loopio.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.loopio.com/docs/loopio-api/c56ffe1fdae3e-getting-started-with-the-loopio-api
- group: docs
  title: ''
  type: APIReference
  url: https://developer.loopio.com/docs/loopio-api/68a341c676710-loopio
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.loopio.com/docs/loopio-api/c56ffe1fdae3e-getting-started-with-the-loopio-api
- group: operate
  title: ''
  type: Support
  url: https://support.loopio.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://loopio.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://loopio.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://loopio.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://loopio.com/legal/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.loopiostatus.com/
- group: agent
  href: https://artifacts.apis.io/loopio/well-known/loopio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/loopio-well-known.yml
- group: agent
  href: https://artifacts.apis.io/loopio/llms/loopio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/loopio-llms.txt
- group: build
  href: https://artifacts.apis.io/loopio/packages/loopio-packages.yml
  title: ''
  type: Packages
  url: packages/loopio-packages.yml
- group: design
  href: https://artifacts.apis.io/loopio/conventions/loopio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/loopio-conventions.yml
- group: design
  href: https://artifacts.apis.io/loopio/errors/loopio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/loopio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/loopio/data-model/loopio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/loopio-data-model.yml
- group: design
  href: https://artifacts.apis.io/loopio/lifecycle/loopio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/loopio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/loopio/conformance/loopio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/loopio-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://loopio.com/legal/compliance-statement/
- group: design
  href: https://artifacts.apis.io/loopio/asyncapi/loopio-events-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/loopio-events-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/loopio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/loopio/rate-limits/loopio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/loopio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/loopio/plans/loopio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/loopio-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/loopio/overlays/loopio-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/loopio-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/loopio/privacy/loopio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/loopio-privacy-policy.yml
created: '2026-08-25'
description: Loopio is a Toronto-based response management platform used by teams to answer RFPs, RFIs, DDQs, and security questionnaires from a governed, reusable content Library. It publishes a public REST API — the Loopio Public API v2 at https://api.loopio.com/data/v2 — documented on a Stoplight developer portal at developer.loopio.com, with a 96-operation OpenAPI 3.0.1 contract covering Library Entries, Projects, Project Entries, Sections and subSections, Custom Project Fields, Merge Variables, Compliance Sets, Project Templates, Stacks, Tags, Teams, Users, Roles, Files, CRM opportunity links, asynchronous task status, and webhook subscriptions. Authentication is OAuth 2.0 client credentials against https://api.loopio.com/oauth2/access_token with 22 in-spec scopes, and the authorization server publishes RFC 8414 and RFC 9728 discovery documents that advertise a wider 51-scope surface including SCIM user/group provisioning and MCP tool/prompt/resource scopes.
image: https://cdn.loopio.com/cache/8.328.b01/resources/images/favicon.png
layout: provider
modified: '2026-08-25'
name: Loopio
nav: Providers
network: true
overview: 'Loopio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Asynchronous API, CRM API, Custom Project Fields API, and 12 more. Tagged areas include Company, RFP, Proposals, Response Management, and Content Library.


  The Loopio catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Loopio''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 23 more developer resources.'
plans:
- name: Loopio Plans Pricing
  plan_count: 0
  slug: loopio-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Loopio Rate Limits
  slug: loopio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Loopio API Rules
  rule_count: 67
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 11
  slug: loopio-rules
scopes:
- name: Loopio Scopes
  scope_count: 52
  slug: loopio-scopes
  summary_line: 52 scopes · authorizationCode/clientCredentials
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.5
      facet: regulatory
      mean: 18.4
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.69
  coverage:
    artifact_dirs: 29
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 31.8
    contract_quality: 58.1
    developer_ergonomics: 18.0
    discoverability: 73.2
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 32.7
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/loopio/loopio-2026-09-02T150315.png
security:
- kind: authentication
  name: Loopio Authentication
  slug: loopio-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Loopio Domain Security
  slug: loopio-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: loopio-answer-project-entries
  slug: loopio-answer-project-entries
  url: https://artifacts.apis.io/loopio/skills/loopio-answer-project-entries.md
- name: loopio-launch-project-from-template
  slug: loopio-launch-project-from-template
  url: https://artifacts.apis.io/loopio/skills/loopio-launch-project-from-template.md
- name: loopio-provision-users
  slug: loopio-provision-users
  url: https://artifacts.apis.io/loopio/skills/loopio-provision-users.md
- name: loopio-sync-library-content
  slug: loopio-sync-library-content
  url: https://artifacts.apis.io/loopio/skills/loopio-sync-library-content.md
slug: loopio
tags:
- Company
- RFP
- Proposals
- Response Management
- Content Library
- Sales Enablement
- Questionnaire
- Compliance
- Collaboration
- Documents
- Webhook
- Software-as-a-Service
website: https://loopio.com/
---
