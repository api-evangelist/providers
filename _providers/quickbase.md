---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 0
  name: Quickbase Agentic Access
  operation_count: 67
  slug: quickbase-agentic-access
  summary_line: 67 operations · 38 acting
api_count: 1
apis:
- baseURL: https://api.quickbase.com/v1
  baseurl_source: declared
  description: The Apps API from Quickbase — 5 operation(s) for apps.
  name: Quickbase Apps API
  phrasing_intents:
  - id: createApp
    intent: Create an application
    question: How do I create a new app in my Quickbase account?
  - id: getApp
    intent: Get an application's properties
    question: What are the main properties of an app?
  - id: updateApp
    intent: Update an application's properties
    question: How do I rename an existing app?
  - id: deleteApp
    intent: Delete an application
    question: How do I delete an app and all its tables and data?
  - id: getAppEvents
    intent: List an app's triggers
    question: What triggers can be set on an app?
  - id: copyApp
    intent: Copy an application
    question: How do I copy an app to a new app with the same schema?
  - id: getRoles
    intent: List an app's roles
    question: Who has access to an app and what roles do they hold?
  phrasing_ops: 7
  slug: quickbase-apps-api
- baseURL: https://api.quickbase.com/v1
  baseurl_source: declared
  description: The Audit API from Quickbase — 1 operation(s) for audit.
  name: Quickbase Audit API
  phrasing_intents:
  - id: audit
    intent: Get audit logs for a day
    question: How do I pull the audit log for a single day?
  phrasing_ops: 1
  slug: quickbase-audit-api
- baseURL: https://api.quickbase.com/v1
  baseurl_source: declared
  description: The Auth API from Quickbase — 2 operation(s) for auth.
  name: Quickbase Auth API
  phrasing_intents:
  - id: getTempTokenDBID
    intent: Get a temporary token for an app or table
    question: How do I get a temporary token for a Quickbase app or table?
  - id: exchangeSsoToken
    intent: Exchange a SAML assertion for a Quickbase token
    question: How do I exchange a SAML assertion for a Quickbase token?
  phrasing_ops: 2
  slug: quickbase-auth-api
- baseURL: https://api.quickbase.com/v1
  baseurl_source: declared
  description: The Document Templates API from Quickbase — 1 operation(s) for document templates.
  name: Quickbase Document Templates API
  phrasing_intents:
  - id: generateDocument
    intent: Generate a document from a template
    question: How do I generate a PDF from a document template?
  phrasing_ops: 1
  slug: quickbase-document-templates-api
- baseURL: https://api.quickbase.com/v1
  baseurl_source: declared
  description: The Fields API from Quickbase — 4 operation(s) for fields.
  name: Quickbase Fields API
  phrasing_intents:
  - id: getFields
    intent: List all fields in a table
    question: What properties do all the fields in a table have?
  - id: createField
    intent: Create a field in a table
    question: How do I add a new field to a table?
  - id: deleteFields
    intent: Delete fields from a table
    question: How do I delete several fields from a table at once?
  - id: getField
    intent: Get one field's properties
    question: What properties does a single field have?
  - id: updateField
    intent: Update a field's properties
    question: How do I make an existing field required or unique?
  - id: getFieldsUsage
    intent: Get usage statistics for all fields
    question: Which fields in my table are used most?
  - id: getFieldUsage
    intent: Get usage statistics for one field
    question: How many times has a particular field been used?
  phrasing_ops: 7
  slug: quickbase-fields-api
- baseURL: https://api.quickbase.com/v1
  baseurl_source: declared
  description: The Files API from Quickbase — 1 operation(s) for files.
  name: Quickbase Files API
  phrasing_intents:
  - id: downloadFile
    intent: Download a file attachment version
    question: How do I download a specific version of a file attached to a record?
  - id: deleteFile
    intent: Delete a file attachment version
    question: How do I remove an old version of a file attachment?
  phrasing_ops: 2
  slug: quickbase-files-api
- baseURL: https://api.quickbase.com/v1
  baseurl_source: declared
  description: The Formulas API from Quickbase — 1 operation(s) for formulas.
  name: Quickbase Formulas API
  phrasing_intents:
  - id: runFormula
    intent: Run a formula and return its value
    question: How do I get the result of a formula without a field on a record?
  phrasing_ops: 1
  slug: quickbase-formulas-api
- baseURL: https://api.quickbase.com/v1
  baseurl_source: declared
  description: The Groups API from Quickbase — 3 operation(s) for groups.
  name: Quickbase Groups API
  phrasing_intents:
  - id: addMembersToGroup
    intent: Add users as members of a group
    question: How do I add several users to a group at once?
  - id: removeMembersFromGroup
    intent: Remove users from a group
    question: How do I take users off a group?
  - id: addManagersToGroup
    intent: Add users as managers of a group
    question: How do I make several users group managers?
  - id: removeManagersFromGroup
    intent: Remove managers from a group
    question: How do I take managers off a group?
  - id: addSubgroupsToGroup
    intent: Add child groups to a group
    question: How do I nest other groups inside a group?
  - id: removeSubgroupsFromGroup
    intent: Remove child groups from a group
    question: How do I take child groups out of a group?
  phrasing_ops: 6
  slug: quickbase-groups-api
- baseURL: https://api.quickbase.com/v1
  baseurl_source: declared
  description: The Platform Analytics API from Quickbase — 2 operation(s) for platform analytics.
  name: Quickbase Platform Analytics API
  phrasing_intents:
  - id: platformAnalyticReads
    intent: Get read summaries for a day
    question: How many user and integration reads happened on a given day?
  - id: platformAnalyticEventSummaries
    intent: Summarize platform events over a date range
    question: How do I summarize platform events across a date range?
  phrasing_ops: 2
  slug: quickbase-platform-analytics-api
- baseURL: https://api.quickbase.com/v1
  baseurl_source: declared
  description: The Records API from Quickbase — 3 operation(s) for records.
  name: Quickbase Records API
  phrasing_intents:
  - id: upsert
    intent: Insert or update records
    question: How do I create a new record or update an existing one in Quickbase?
  - id: deleteRecords
    intent: Delete records matching a query
    question: How do I delete records that match a filter?
  - id: runQuery
    intent: Query records in a table
    question: How do I fetch records from a table using the Quickbase query language?
  - id: recordsModifiedSince
    intent: List records changed since a timestamp
    question: Which records changed on my table since a given date?
  phrasing_ops: 4
  slug: quickbase-records-api
- baseURL: https://api.quickbase.com/v1
  baseurl_source: declared
  description: The Reports API from Quickbase — 3 operation(s) for reports.
  name: Quickbase Reports API
  phrasing_intents:
  - id: getTableReports
    intent: List reports on a table
    question: Which reports are defined on a table?
  - id: getReport
    intent: Get a report's schema
    question: What fields does a specific report return?
  - id: runReport
    intent: Run a report and return its data
    question: How do I get the raw data behind a report?
  phrasing_ops: 3
  slug: quickbase-reports-api
- baseURL: https://api.quickbase.com/v1
  baseurl_source: declared
  description: The Solutions API from Quickbase — 8 operation(s) for solutions.
  name: Quickbase Solutions API
  phrasing_intents:
  - id: exportSolution
    intent: Export a solution as QBL
    question: How do I get the QBL definition of a solution?
  - id: updateSolution
    intent: Update a solution with QBL
    question: How do I apply new QBL to an existing solution?
  - id: createSolution
    intent: Create a solution from QBL
    question: How do I create a new solution from a QBL definition?
  - id: exportSolutionToRecord
    intent: Export a solution as QBL to a table record
    question: How do I export a solution as QBL and attach the resulting file to a record in a table?
  - id: createSolutionFromRecord
    intent: Create a solution from a record's QBL
    question: How do I create a solution from the QBL stored in a record?
  - id: updateSolutionFromRecord
    intent: Update a solution from a record's QBL
    question: How do I update an existing solution with the QBL from a record?
  - id: changesetSolution
    intent: Preview changes a QBL would make to a solution
    question: How do I preview what a QBL would change in a solution without applying it?
  - id: changesetSolutionFromRecord
    intent: Preview changes from a record's QBL
    question: How do I preview changes a QBL in a record would make to a solution?
  phrasing_ops: 9
  slug: quickbase-solutions-api
- baseURL: https://api.quickbase.com/v1
  baseurl_source: declared
  description: The Tables API from Quickbase — 5 operation(s) for tables.
  name: Quickbase Tables API
  phrasing_intents:
  - id: getAppTables
    intent: List the tables in an app
    question: Which tables exist in my Quickbase app?
  - id: createTable
    intent: Create a table in an app
    question: How do I create a new table in an app?
  - id: getTable
    intent: Get a table's properties
    question: What are the properties of one table in my app?
  - id: updateTable
    intent: Rename or redescribe a table
    question: How do I rename a table or change its description?
  - id: deleteTable
    intent: Delete a table and its data
    question: How do I delete a table along with all of its records?
  - id: getRelationships
    intent: List relationships defined on a table
    question: What relationships point to a table in Quickbase?
  - id: createRelationship
    intent: Create a relationship between tables
    question: How do I link two tables in the same app with a relationship?
  - id: updateRelationship
    intent: Add lookup or summary fields to a relationship
    question: How do I add summary fields to an existing relationship?
  phrasing_ops: 9
  slug: quickbase-tables-api
- baseURL: https://api.quickbase.com/v1
  baseurl_source: declared
  description: The Trustees API from Quickbase — 1 operation(s) for trustees.
  name: Quickbase Trustees API
  phrasing_intents:
  - id: getTrustees
    intent: List trustees of an app
    question: Who are the trustees of a QuickBase app?
  - id: addTrustees
    intent: Add trustees to an app
    question: How do I grant trustee access to a user or group on an app?
  - id: removeTrustees
    intent: Remove trustees from an app
    question: How do I revoke trustee access from an app?
  - id: updateTrustees
    intent: Update trustees of an app
    question: Can I change who has trustee access on an app?
  phrasing_ops: 4
  slug: quickbase-trustees-api
- baseURL: https://api.quickbase.com/v1
  baseurl_source: declared
  description: The Users API from Quickbase — 5 operation(s) for users.
  name: Quickbase Users API
  phrasing_intents:
  - id: getUsers
    intent: List users in an account
    question: How do I get every user in my Quickbase account?
  - id: denyUsers
    intent: Deny users access to the realm
    question: How do I revoke a user's access to the realm without removing them from groups?
  - id: denyUsersAndGroups
    intent: Deny users and remove them from groups
    question: How do I revoke a user's access and also take them out of every group?
  - id: undenyUsers
    intent: Restore denied users' access
    question: How do I let users back into the realm after I denied them?
  - id: getUserApps
    intent: List apps a user has access to
    question: Which applications does a given user have access to?
  phrasing_ops: 5
  slug: quickbase-users-api
- baseURL: https://api.quickbase.com/v1
  baseurl_source: declared
  description: The User Token API from Quickbase — 4 operation(s) for user token.
  name: Quickbase User Token API
  phrasing_intents:
  - id: cloneUserToken
    intent: Clone the current user token
    question: How do I duplicate my own user token so every app I use gets the clone?
  - id: transferUserToken
    intent: Transfer a user token to another user
    question: Can I hand over a user token I own to someone else?
  - id: deactivateUserToken
    intent: Deactivate a user token
    question: How do I disable my Quickbase user token so it can't be used?
  - id: deleteUserToken
    intent: Delete a user token
    question: Can I permanently delete my own user token?
  phrasing_ops: 4
  slug: quickbase-user-token-api
artifact_total: 53
asyncapis:
- description: ''
  name: Quickbase Webhooks
  slug: quickbase-webhooks
common:
- group: other
  href: https://artifacts.apis.io/quickbase/capabilities/quickbase-capability-edges.yml
  title: Quickbase Business Capability Map
  type: CapabilityMap
  url: capabilities/quickbase-capability-edges.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.quickbase.com/news
- group: agent
  href: https://artifacts.apis.io/quickbase/agentic-access/quickbase-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/quickbase-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/quickbase/rate-limits/quickbase-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/quickbase-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/quickbase/plans/quickbase-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quickbase-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/quickbase/rules/quickbase-rules.yml
  title: ''
  type: Spectral
  url: rules/quickbase-rules.yml
- group: design
  href: https://artifacts.apis.io/quickbase/json-ld/quickbase-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/quickbase-context.jsonld
- group: design
  href: https://artifacts.apis.io/quickbase/vocabulary/quickbase-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/quickbase-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/quickbase/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/quickbase/asyncapi/quickbase-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/quickbase-webhooks.yml
- group: design
  href: https://artifacts.apis.io/quickbase/data-model/quickbase-data-model.yml
  title: ''
  type: DataModel
  url: data-model/quickbase-data-model.yml
- group: design
  href: https://artifacts.apis.io/quickbase/components/quickbase-components.yml
  title: ''
  type: Components
  url: components/quickbase-components.yml
- group: build
  href: https://artifacts.apis.io/quickbase/cli/quickbase-cli.yml
  title: ''
  type: CLI
  url: cli/quickbase-cli.yml
- group: operate
  href: https://artifacts.apis.io/quickbase/changelog/quickbase-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/quickbase-changelog.yml
- group: design
  href: https://artifacts.apis.io/quickbase/conventions/quickbase-conventions.yml
  title: ''
  type: Conventions
  url: conventions/quickbase-conventions.yml
- group: start
  href: https://artifacts.apis.io/quickbase/sandbox/quickbase-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/quickbase-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.quickbase.com/compliance
- group: auth
  title: ''
  type: Security
  url: https://www.quickbase.com/report-a-security-issue
- group: auth
  href: https://artifacts.apis.io/quickbase/authentication/quickbase-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quickbase-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://help.quickbase.com/docs/what-is-the-quickbase-sandbox.md
- group: operate
  title: ''
  type: StatusPage
  url: https://service.quickbase.com/
- group: design
  href: https://artifacts.apis.io/quickbase/lifecycle/quickbase-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/quickbase-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/quickbase/errors/quickbase-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/quickbase-problem-types.yml
- group: design
  href: https://artifacts.apis.io/quickbase/conformance/quickbase-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quickbase-conformance.yml
- group: other
  href: https://artifacts.apis.io/quickbase/overlays/quickbase-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/quickbase-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/quickbase/llms/quickbase-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quickbase-llms.txt
- group: auth
  href: https://artifacts.apis.io/quickbase/well-known/quickbase-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/quickbase-security.txt
- group: auth
  href: https://artifacts.apis.io/quickbase/well-known/quickbase-quickbase-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/quickbase-quickbase-security.txt
- group: agent
  href: https://artifacts.apis.io/quickbase/well-known/quickbase-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quickbase-well-known.yml
- group: other
  href: https://artifacts.apis.io/quickbase/hosts/quickbase-hosts.yml
  title: ''
  type: Hosts
  url: hosts/quickbase-hosts.yml
- group: build
  href: https://artifacts.apis.io/quickbase/integrations/quickbase-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/quickbase-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/quickbase/vendors/quickbase-vendors.yml
  title: ''
  type: Vendors
  url: vendors/quickbase-vendors.yml
- group: build
  href: https://artifacts.apis.io/quickbase/packages/quickbase-packages.yml
  title: ''
  type: SDKs
  url: packages/quickbase-packages.yml
- group: build
  href: https://artifacts.apis.io/quickbase/packages/quickbase-packages.yml
  title: ''
  type: Packages
  url: packages/quickbase-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.quickbase.com/docs/before-you-begin-user-setup
- group: company
  title: ''
  type: Website
  url: https://www.quickbase.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.quickbase.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.quickbase.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.quickbase.com/docs/welcome-to-the-quickbase-api-guide
- group: auth
  title: ''
  type: Authentication
  url: https://developer.quickbase.com/auth
- group: operate
  title: ''
  type: Support
  url: https://www.quickbase.com/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.quickbase.com/
- group: operate
  title: ''
  type: Forum
  url: https://community.quickbase.com/
- group: company
  title: ''
  type: Blog
  url: https://www.quickbase.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/QuickBase
- group: commercial
  title: ''
  type: Pricing
  url: https://www.quickbase.com/plans-and-pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.quickbase.com/trial-register
- group: start
  title: ''
  type: Login
  url: https://login.quickbase.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.quickbase.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.quickbase.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/quickbase
- group: auth
  href: https://artifacts.apis.io/quickbase/security/quickbase-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/quickbase-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/quickbase/security/quickbase-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/quickbase-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/quickbase/security/quickbase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quickbase-domain-security.yml
- group: operate
  href: https://artifacts.apis.io/quickbase/deprecation/quickbase-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/quickbase-deprecation-policy.yml
- group: commercial
  href: https://artifacts.apis.io/quickbase/terms/quickbase-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/quickbase-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/quickbase/privacy/quickbase-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/quickbase-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/quickbase/compliance/quickbase-compliance.yml
  title: ''
  type: Attestations
  url: compliance/quickbase-compliance.yml
- group: other
  href: https://artifacts.apis.io/quickbase/eligibility/quickbase-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/quickbase-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/quickbase/ai-preferences/quickbase-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/quickbase-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/quickbase/data-license/quickbase-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/quickbase-data-license.yml
created: '2026-10-18'
description: Quickbase is a no-code / low-code application platform for dynamic work and complex project management, letting business teams build custom apps on shared data to improve their processes. Developers can access Quickbase apps programmatically through the Quickbase JSON RESTful API (developer.quickbase.com, downloadable as OpenAPI), covering apps, tables, fields, reports, records, files, users, groups, audit and platform analytics, alongside the legacy XML/HTTP API.
finops:
- has_sources: true
  method: derived
  name: Quickbase Finops
  primary_unit: seat
  service_category: ''
  slug: quickbase-finops
  template: false
image: https://payload-assets-us-west-2.marketing.quickbase.com/share-general-seo-image-eden%20(1)-1200x630.png
json_schemas:
- name: appResponse
  property_count: 13
  slug: quickbase-app-response
- name: fieldResponse
  property_count: 15
  slug: quickbase-field-response
- name: fieldUsageResponse
  property_count: 0
  slug: quickbase-field-usage-response
- name: groupInput
  property_count: 0
  slug: quickbase-group-input
- name: groupMemberAddResponse
  property_count: 2
  slug: quickbase-group-member-add-response
- name: groupMemberRemoveResponse
  property_count: 2
  slug: quickbase-group-member-remove-response
- name: reportResponse
  property_count: 9
  slug: quickbase-report-response
- name: runQueryResponse
  property_count: 3
  slug: quickbase-run-query-response
- name: runReportResponse
  property_count: 3
  slug: quickbase-run-report-response
- name: subgroupAddResponse
  property_count: 2
  slug: quickbase-subgroup-add-response
- name: subgroupRemoveResponse
  property_count: 2
  slug: quickbase-subgroup-remove-response
- name: tableId
  property_count: 0
  slug: quickbase-table-id
- name: tableResponse
  property_count: 16
  slug: quickbase-table-response
- name: trusteeChangeResponse
  property_count: 2
  slug: quickbase-trustee-change-response
- name: trusteeList
  property_count: 0
  slug: quickbase-trustee-list
- name: trusteeUpdateList
  property_count: 0
  slug: quickbase-trustee-update-list
- name: trusteeUpdateResponse
  property_count: 2
  slug: quickbase-trustee-update-response
- name: userDenyResponse
  property_count: 2
  slug: quickbase-user-deny-response
- name: userInput
  property_count: 0
  slug: quickbase-user-input
- name: userUndenyResponse
  property_count: 2
  slug: quickbase-user-undeny-response
jsonld:
- class_count: 21
  name: Quickbase Context
  property_count: 64
  slug: quickbase-context
layout: provider
modified: '2026-10-18'
name: Quickbase
nav: Providers
network: true
overview: 'Quickbase publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Apps API, Audit API, Auth API, and 13 more. Tagged areas include Company, Low-Code, No-Code, Application Development, and Project Management.


  The Quickbase catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Quickbase''s developer surface includes CLI, changelog, sandbox, authentication, getting-started guide, API reference, documentation, and 54 more developer resources.'
plans:
- name: Quickbase Plans Pricing
  plan_count: 4
  slug: quickbase-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 4
  name: Quickbase Rate Limits
  slug: quickbase-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Quickbase API Rules
  rule_count: 48
  severity_counts:
    error: 37
    hint: 0
    info: 3
    warn: 8
  slug: quickbase-rules
score:
  band: exemplar
  composite: 74.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 70.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.94
  coverage:
    artifact_dirs: 48
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 22.0
    contract_quality: 67.2
    developer_ergonomics: 52.9
    discoverability: 85.7
    operational_transparency: 90.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 74.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/quickbase/quickbase-2026-11-03T141831.png
security:
- kind: authentication
  name: Quickbase Authentication
  slug: quickbase-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Quickbase Domain Security
  slug: quickbase-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Quickbase Vulnerability Disclosure
  slug: quickbase-vulnerability-disclosure
  summary_line: Intigriti · security.txt · contact published
- kind: trust-center
  name: Quickbase Trust Center
  slug: quickbase-trust-center
  summary_line: HIPAA
skill_count: 6
skills:
- name: quickbase-build-an-app
  slug: quickbase-build-an-app
  url: https://artifacts.apis.io/quickbase/skills/quickbase-build-an-app.md
- name: quickbase-manage-group-membership
  slug: quickbase-manage-group-membership
  url: https://artifacts.apis.io/quickbase/skills/quickbase-manage-group-membership.md
- name: quickbase-query-records
  slug: quickbase-query-records
  url: https://artifacts.apis.io/quickbase/skills/quickbase-query-records.md
- name: quickbase-run-a-report
  slug: quickbase-run-a-report
  url: https://artifacts.apis.io/quickbase/skills/quickbase-run-a-report.md
- name: quickbase-sync-changed-records
  slug: quickbase-sync-changed-records
  url: https://artifacts.apis.io/quickbase/skills/quickbase-sync-changed-records.md
- name: quickbase-upsert-records
  slug: quickbase-upsert-records
  url: https://artifacts.apis.io/quickbase/skills/quickbase-upsert-records.md
slug: quickbase
tags:
- Company
- Low-Code
- No-Code
- Application Development
- Project Management
- Workflow Automation
- Database
website: https://www.quickbase.com/
---
