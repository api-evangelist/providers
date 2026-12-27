---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 35.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Torii Agentic Access
  operation_count: 19
  slug: torii-agentic-access
  summary_line: 19 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.toriihq.com/v1.0
  baseurl_source: spec
  description: Manage applications discovered and tracked in your organization.
  name: Torii Apps API
  phrasing_intents:
  - id: getApps
    intent: List the apps used in the organization
    question: Which SaaS apps are in our organization?
  phrasing_ops: 1
  slug: torii-apps-api
- baseURL: https://api.toriihq.com/v1.0
  baseurl_source: spec
  description: Retrieve admin audit log entries.
  name: Torii Audit API
  phrasing_intents:
  - id: getAudit
    intent: Get admin audit log entries
    question: Who changed what in our SaaS tenant recently?
  phrasing_ops: 1
  slug: torii-audit-api
- baseURL: https://api.toriihq.com/v1.0
  baseurl_source: spec
  description: Manage SaaS contracts and renewal information.
  name: Torii Contracts API
  phrasing_intents:
  - id: getContract
    intent: Get a contract by ID
    question: How do I look up one contract by its ID?
  - id: updateContract
    intent: Update a contract
    question: How do I change the end date of a contract?
  phrasing_ops: 2
  slug: torii-contracts-api
- baseURL: https://api.toriihq.com/v1.0
  baseurl_source: spec
  description: Upload and manage files.
  name: Torii Files API
  phrasing_intents:
  - id: uploadFile
    intent: Upload a small file under 3MB
    question: How do I upload a CSV or PDF under 3MB to Torii?
  - id: getFileUploadUrl
    intent: Get a URL for a large file upload
    question: How do I upload a file bigger than 3MB?
  phrasing_ops: 2
  slug: torii-files-api
- baseURL: https://api.toriihq.com/v1.0
  baseurl_source: spec
  description: Retrieve field metadata for apps, users, and contracts.
  name: Torii Metadata API
  phrasing_intents:
  - id: getAppsMetadata
    intent: List the fields defined on apps
    question: What fields are defined on the apps in my tenant?
  - id: getUsersMetadata
    intent: List the fields defined on users
    question: What fields are defined on the users in my tenant?
  - id: getContractsMetadata
    intent: List the fields defined on contracts
    question: What fields are defined on the contracts in my tenant?
  phrasing_ops: 3
  slug: torii-metadata-api
- baseURL: https://api.toriihq.com/v1.0
  baseurl_source: spec
  description: Manage file parsing and column mapping.
  name: Torii Parsings API
  phrasing_intents:
  - id: getParsingRequest
    intent: Check a file parsing request
    question: Has my uploaded file finished being parsed yet?
  - id: updateParsingManual
    intent: Map CSV columns for manual parsing
    question: How do I map the columns of a CSV file I uploaded for parsing?
  phrasing_ops: 2
  slug: torii-parsings-api
- baseURL: https://api.toriihq.com/v1.0
  baseurl_source: spec
  description: SCIM 2.0 user provisioning endpoints.
  name: Torii SCIM API
  phrasing_intents:
  - id: listScimUsers
    intent: List users via SCIM
    question: How do I pull a list of users from my identity provider using SCIM?
  - id: createScimUser
    intent: Create a user via SCIM
    question: How do I provision a new user through SCIM?
  - id: getScimUser
    intent: Get a SCIM user
    question: How do I look up one user by SCIM ID?
  - id: patchScimUser
    intent: Update a SCIM user with SCIM 2.0 patch
    question: How do I change a single attribute of a SCIM user without resending the full user?
  - id: deleteScimUser
    intent: Delete a SCIM user
    question: How do I remove a user from SCIM?
  phrasing_ops: 5
  slug: torii-scim-api
- baseURL: https://api.toriihq.com/v1.0
  baseurl_source: spec
  description: The Services API from Torii — 1 operation(s) for services.
  name: Torii Services API
  phrasing_intents:
  - id: syncCustomIntegration
    intent: Sync custom integration user and license data
    question: How do I push my custom app's user and license data into Torii?
  phrasing_ops: 1
  slug: torii-services-api
- baseURL: https://api.toriihq.com/v1.0
  baseurl_source: spec
  description: Manage users in your organization.
  name: Torii Users API
  phrasing_intents:
  - id: getUsers
    intent: List users in the organization
    question: Who are the users in my organization?
  phrasing_ops: 1
  slug: torii-users-api
- baseURL: https://api.toriihq.com/v1.0
  baseurl_source: spec
  description: The Workflows API from Torii — 1 operation(s) for workflows.
  name: Torii Workflows API
  phrasing_intents:
  - id: getWorkflowActionExecutions
    intent: List workflow action executions
    question: Which actions have been run by my workflows?
  phrasing_ops: 1
  slug: torii-workflows-api
artifact_total: 91
collections:
- collection_type: postman
  name: Torii Apps API
  slug: postman-torii-apps-api
- collection_type: postman
  name: Torii Apps Audit API
  slug: postman-torii-audit-api
- collection_type: postman
  name: Torii Apps Contracts API
  slug: postman-torii-contracts-api
- collection_type: postman
  name: Torii Apps Files API
  slug: postman-torii-files-api
- collection_type: postman
  name: Torii Apps Metadata API
  slug: postman-torii-metadata-api
- collection_type: postman
  name: Torii Apps Parsings API
  slug: postman-torii-parsings-api
- collection_type: postman
  name: Torii Apps SCIM API
  slug: postman-torii-scim-api
- collection_type: postman
  name: Torii Apps Services API
  slug: postman-torii-services-api
- collection_type: postman
  name: Torii Apps Users API
  slug: postman-torii-users-api
- collection_type: postman
  name: Torii Apps Workflows API
  slug: postman-torii-workflows-api
- collection_type: open
  name: Torii Apps API
  slug: open-torii-apps-api
- collection_type: open
  name: Torii Apps Audit API
  slug: open-torii-audit-api
- collection_type: open
  name: Torii Apps Contracts API
  slug: open-torii-contracts-api
- collection_type: open
  name: Torii Apps Files API
  slug: open-torii-files-api
- collection_type: open
  name: Torii Apps Metadata API
  slug: open-torii-metadata-api
- collection_type: open
  name: Torii Apps Parsings API
  slug: open-torii-parsings-api
- collection_type: open
  name: Torii Apps SCIM API
  slug: open-torii-scim-api
- collection_type: open
  name: Torii Apps Services API
  slug: open-torii-services-api
- collection_type: open
  name: Torii API
  slug: open-torii-torii
- collection_type: open
  name: Torii Apps Users API
  slug: open-torii-users-api
- collection_type: open
  name: Torii Apps Workflows API
  slug: open-torii-workflows-api
common:
- group: commercial
  href: https://artifacts.apis.io/torii/plans/torii-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/torii-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/torii/rate-limits/torii-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/torii-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/torii/finops/torii-finops.yml
  title: ''
  type: FinOps
  url: finops/torii-finops.yml
- group: other
  href: https://artifacts.apis.io/torii/capabilities/torii-capability-edges.yml
  title: Torii Business Capability Map
  type: CapabilityMap
  url: capabilities/torii-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/torii/overview
- group: agent
  href: https://artifacts.apis.io/torii/agentic-access/torii-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/torii-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/torii/security/torii-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/torii-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/torii/security/torii-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/torii-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/torii/authentication/torii-authentication.yml
  title: ''
  type: Authentication
  url: authentication/torii-authentication.yml
- group: company
  title: LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/toriihq/
- group: company
  title: Torii Website
  type: Website
  url: https://www.toriihq.com/
- group: docs
  title: Torii Developer Documentation
  type: Documentation
  url: https://developers.toriihq.com
- group: company
  title: About Torii
  type: About
  url: https://www.toriihq.com/about
- group: build
  title: Integrations
  type: Integrations
  url: https://www.toriihq.com/integration/page/14
- group: commercial
  title: Pricing
  type: Pricing
  url: https://www.toriihq.com/pricing
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://www.toriihq.com/terms
- group: commercial
  title: Security
  type: PrivacyPolicy
  url: https://www.toriihq.com/security
- group: other
  title: Customers
  type: Customers
  url: https://www.toriihq.com/customers
- group: company
  title: Partners
  type: Partners
  url: https://www.toriihq.com/partners
- group: other
  title: Brand Guidelines
  type: Branding
  url: https://www.toriihq.com/brand-guidelines
- group: start
  title: Torii Login
  type: Login
  url: https://app.toriihq.com/login
- group: design
  href: https://artifacts.apis.io/torii/json-ld/torii-context.jsonld
  title: Torii JSON-LD Context
  type: JSONLD
  url: json-ld/torii-context.jsonld
- group: design
  href: https://artifacts.apis.io/torii/json-structure/torii-app-structure.json
  title: Torii App JSON Structure
  type: JSONStructure
  url: json-structure/torii-app-structure.json
- group: design
  href: https://artifacts.apis.io/torii/rules/torii-rules.yml
  title: Torii Spectral Rules
  type: SpectralRules
  url: rules/torii-rules.yml
- group: design
  href: https://artifacts.apis.io/torii/vocabulary/torii-vocabulary.yml
  title: Torii Vocabulary
  type: Vocabulary
  url: vocabulary/torii-vocabulary.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.toriihq.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.toriihq.com/feed/
- group: other
  href: https://artifacts.apis.io/torii/compliance/torii-compliance.yml
  title: ''
  type: Attestations
  url: compliance/torii-compliance.yml
created: '2025-07-15'
description: Torii is the market leading SaaS Management Platform built to bring all your software into one place. Discover shadow IT, enforce governance, cut costs, and operationalize every app. Torii integrates with 180+ SaaS applications to provide license and usage data, automate user onboarding and offboarding workflows, manage SaaS contracts and renewals, and maintain compliance audit trails.
examples:
- key_count: 4
  name: Torii List Apps Example
  slug: torii-list-apps-example
- key_count: 4
  name: Torii Sync Custom Integration Example
  slug: torii-sync-custom-integration-example
features:
- name: SaaS Management Platform
- name: Shadow IT Discovery
- name: App Lifecycle Management
- name: License Optimization
- name: Contract and Renewal Management
- name: Workflow Automation
- name: User Onboarding and Offboarding
- name: SCIM 2.0 Provisioning
- name: Compliance Audit Logs
- name: Custom Integrations
- name: Browser Extension
- name: 180+ Native Integrations
finops:
- has_sources: true
  method: derived
  name: Torii Finops
  primary_unit: ''
  service_category: ''
  slug: torii-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/torii.png
integrations:
- name: Okta
- name: Microsoft Entra ID
- name: Google Workspace
- name: Slack
- name: Salesforce
- name: Jira Cloud
- name: GitHub Enterprise
- name: Azure DevOps
- name: Zoom
- name: Microsoft Teams
- name: Datadog
- name: ServiceNow
- name: BambooHR
- name: Workday HCM
- name: Rippling
- name: HubSpot
- name: Zendesk
- name: PagerDuty
- name: Confluence
- name: Notion
json_schemas:
- name: Torii App
  property_count: 11
  slug: app
- name: Torii Audit Log Entry
  property_count: 7
  slug: audit-log-entry
- name: Torii Contract
  property_count: 12
  slug: contract
- name: Torii Field Metadata
  property_count: 5
  slug: field-metadata
- name: Torii Parsing Request
  property_count: 5
  slug: parsing-request
- name: Torii SCIM User
  property_count: 8
  slug: scim-user
- name: Torii User
  property_count: 9
  slug: user
json_structures:
- name: Torii App Structure
  property_count: 0
  slug: torii-app-structure
jsonld:
- class_count: 48
  name: Torii Context
  property_count: 0
  slug: torii-context
layout: provider
mcp_servers:
- description: Remote MCP server at developers.toriihq.com over HTTP.
  name: Torii MCP Server
  slug: torii
modified: '2026-05-19'
name: Torii
nav: Providers
network: true
overview: 'Torii publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Apps API, Audit API, Contracts API, and 7 more. Tagged areas include Application, Compliance, Cost Optimization, Governance, and IT Management.


  The Torii catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Torii''s developer surface includes authentication, documentation, pricing, engineering blog, and 24 more developer resources.'
plans:
- name: Torii Plans Pricing
  plan_count: 3
  slug: torii-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 5
  name: Torii Rate Limits
  slug: torii-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Torii — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: torii-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Torii API Rules
  rule_count: 10
  severity_counts:
    error: 4
    hint: 1
    info: 0
    warn: 5
  slug: torii-rules
score:
  band: developing
  composite: 50.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.45
  coverage:
    artifact_dirs: 31
    catalog_earned: 73.0
    catalog_earned_first_party: 12.0
    catalog_gap: 42.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 27.3
    contract_quality: 77.5
    developer_ergonomics: 24.4
    discoverability: 66.7
    operational_transparency: 7.1
  previous_composite: 50.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/torii/torii-2026-06-20T195457.png
security:
- kind: authentication
  name: Torii Authentication
  slug: torii-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Torii Domain Security
  slug: torii-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Torii Trust Center
  slug: torii-trust-center
  summary_line: SOC 2
slug: torii
tags:
- Application
- Compliance
- Cost Optimization
- Governance
- IT Management
- SaaS Management
use_cases:
- name: Shadow IT Discovery
- name: Onboarding and Offboarding Automation
- name: SaaS Spend Management
- name: SaaS Vendor and Renewal Management
- name: Compliance and Governance
- name: Open Platform Integration
- name: AI Powered SaaS Management
website: https://www.toriihq.com/
---
