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
  - rate-limits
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
    auth_clarity: negotiable
    cli: quarter
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: templated
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Microsoft Power Apps Agentic Access
  operation_count: 12
  slug: microsoft-power-apps-agentic-access
  summary_line: 12 operations · 6 acting
api_count: 1
apis:
- description: API for administrative tasks including environment management, app sharing, and user permissions.
  name: Power Apps Management API
  slug: power-apps-management-api
- description: API for working with custom and standard connectors to integrate external services and data sources.
  name: Power Apps Connectors API
  slug: power-apps-connectors-api
- description: API specific to Canvas Apps for creating pixel-perfect user interfaces with drag-and-drop functionality.
  name: Power Apps Canvas Apps API
  slug: power-apps-canvas-apps-api
- description: API for Model-driven Apps that automatically generate UI based on data model and business logic.
  name: Power Apps Model-driven Apps API
  slug: power-apps-model-driven-apps-api
- description: Framework API for professional developers to create reusable code components for model-driven and canvas apps using TypeScript and web technologies.
  name: Power Apps Component Framework (PCF) API
  slug: power-apps-component-framework-pcf-api
- description: Unified RESTful API for Power Platform administration including environment management, governance, licensing, app management, and capacity reporting.
  name: Power Platform REST API
  slug: power-platform-rest-api
- description: Web API for Power Pages (formerly Power Apps Portals) enabling CRUD operations on Dataverse tables from external-facing portal web pages.
  name: Power Pages Web API
  slug: power-pages-web-api
- description: .NET SDK providing strongly-typed access to Microsoft Dataverse through the IOrganizationService interface for server-side development and plugins.
  name: Dataverse Organization Service SDK
  slug: dataverse-organization-service-sdk
- description: API and SDK for building code-first Power Apps using popular frameworks like React and Vue, developed in any code-first IDE and deployed to Power Apps.
  name: Power Apps Code Apps API
  slug: power-apps-code-apps-api
- baseURL: https://api.powerapps.com
  baseurl_source: declared
  description: Operations on the account entity set. An account represents a business that is a customer or potential customer, typically the company billed in business transactions.
  name: Microsoft Power Apps Accounts API
  phrasing_intents:
  - id: getAccounts
    intent: List accounts in Dataverse
    question: How do I list all accounts in my Dataverse environment?
  - id: createAccount
    intent: Create an account record
    question: How do I add a new company account to Dataverse?
  - id: getAccount
    intent: Retrieve one account
    question: How do I look up a single account by its ID?
  - id: updateAccount
    intent: Update an existing account
    question: How do I change an existing account's revenue or phone number?
  - id: deleteAccount
    intent: Delete an account
    question: How do I delete an account record?
  phrasing_ops: 5
  slug: microsoft-power-apps-accounts-api
- baseURL: https://api.powerapps.com
  baseurl_source: declared
  description: Operations on the contact entity set. A contact represents a person with whom a business unit has a relationship, such as a customer, supplier, or colleague.
  name: Microsoft Power Apps Contacts API
  phrasing_intents:
  - id: getContacts
    intent: List contacts in Dataverse
    question: How do I pull all the contacts stored in my Dataverse environment?
  - id: createContact
    intent: Create a contact record
    question: How do I add a new person to my Dataverse contacts?
  - id: getContact
    intent: Get one contact by ID
    question: How do I look up a single contact when I know its GUID?
  - id: updateContact
    intent: Update a contact's details
    question: How do I change an existing contact's email or phone number?
  - id: deleteContact
    intent: Delete a contact
    question: How do I remove a contact from Dataverse?
  phrasing_ops: 5
  slug: microsoft-power-apps-contacts-api
- baseURL: https://api.powerapps.com
  baseurl_source: declared
  description: Operations on the entity definition entity set. Provides metadata about Dataverse tables (entities) including their logical names, collection names, and structural information. Read-only access via Re
  name: Microsoft Power Apps Entities API
  phrasing_intents:
  - id: getEntities
    intent: List entity definitions in Dataverse
    question: Which tables are available in my Dataverse environment?
  - id: getEntity
    intent: Get one entity definition
    question: What are the details of a specific table definition?
  phrasing_ops: 2
  slug: microsoft-power-apps-entities-api
- description: APIs for building custom components using the Power Apps Component Framework (PCF).
  name: Power Apps Component Framework API
  slug: power-apps-component-framework-api
- description: Client API reference for model-driven apps providing JavaScript libraries for form scripting, UI manipulation, data access, and the Xrm object model including Xrm.WebApi for data operations.
  name: Model-Driven Apps Client API
  slug: model-driven-apps-client-api
- description: Custom connectors allow you to create wrappers around REST or SOAP APIs for use in Power Apps, Power Automate, Logic Apps, and Copilot Studio, enabling integration with services not available as prebu
  name: Custom Connectors API
  slug: custom-connectors-api
artifact_total: 80
collections:
- collection_type: postman
  name: Microsoft Power Apps Microsoft Dataverse Web Accounts API
  slug: postman-microsoft-power-apps-accounts-api
- collection_type: postman
  name: Microsoft Power Apps Microsoft Dataverse Web Accounts Contacts API
  slug: postman-microsoft-power-apps-contacts-api
- collection_type: postman
  name: Microsoft Power Apps Microsoft Dataverse Web Accounts Entities API
  slug: postman-microsoft-power-apps-entities-api
- collection_type: open
  name: Microsoft Power Apps Microsoft Dataverse Web Accounts API
  slug: open-microsoft-power-apps-accounts-api
- collection_type: open
  name: Microsoft Power Apps Microsoft Dataverse Web Accounts Contacts API
  slug: open-microsoft-power-apps-contacts-api
- collection_type: open
  name: Microsoft Power Apps Microsoft Dataverse Web API
  slug: open-microsoft-power-apps-dataverse-web-api
- collection_type: open
  name: Microsoft Power Apps Microsoft Dataverse Web Accounts Entities API
  slug: open-microsoft-power-apps-entities-api
common:
- group: agent
  href: https://artifacts.apis.io/microsoft-power-apps/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/microsoft-power-apps/cli/microsoft-power-apps-cli.yml
  title: ''
  type: CLI
  url: cli/microsoft-power-apps-cli.yml
- group: design
  href: https://artifacts.apis.io/microsoft-power-apps/conventions/microsoft-power-apps-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-power-apps-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://learn.microsoft.com/en-us/power-platform/important-changes-coming
- group: design
  href: https://artifacts.apis.io/microsoft-power-apps/lifecycle/microsoft-power-apps-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-power-apps-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-power-apps/rules/microsoft-power-apps-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-power-apps-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-power-apps/rules/microsoft-power-apps-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-power-apps-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-power-apps/rules/microsoft-power-apps-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-power-apps-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-power-apps/json-ld/microsoft-power-apps-dataverse-web-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-power-apps-dataverse-web-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-power-apps/vocabulary/microsoft-power-apps-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-power-apps-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/microsoft-power-apps/data-model/microsoft-power-apps-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-power-apps-data-model.yml
- group: design
  href: https://artifacts.apis.io/microsoft-power-apps/errors/microsoft-power-apps-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-power-apps-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-power-apps/conformance/microsoft-power-apps-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-power-apps-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-power-apps/llms/microsoft-power-apps-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-power-apps-llms.txt
- group: build
  href: https://artifacts.apis.io/microsoft-power-apps/packages/microsoft-power-apps-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-power-apps-packages.yml
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: other
  href: https://artifacts.apis.io/microsoft-power-apps/capabilities/microsoft-power-apps-capability-edges.yml
  title: Microsoft Power Apps Business Capability Map
  type: CapabilityMap
  url: capabilities/microsoft-power-apps-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-power-apps/plans/microsoft-power-apps-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-power-apps-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-power-apps/rate-limits/microsoft-power-apps-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-power-apps-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-power-apps/finops/microsoft-power-apps-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-power-apps-finops.yml
- group: start
  title: ''
  type: Portal
  url: https://make.powerapps.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/microsoft/PowerApps-Samples
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/power-platform/developer/get-started
- group: other
  title: ''
  type: Resources
  url: https://learn.microsoft.com/en-us/power-platform/alm/overview-alm
- group: other
  title: ''
  type: Resources
  url: https://learn.microsoft.com/en-us/power-apps/developer/data-platform/developer-tools
- group: other
  title: ''
  type: Resources
  url: https://learn.microsoft.com/en-us/power-platform/alm/devops-github-actions
- group: operate
  title: ''
  type: ChangeLog
  url: https://learn.microsoft.com/en-us/power-platform/admin/programmability-whats-new-changed
- group: other
  title: ''
  type: Resources
  url: https://learn.microsoft.com/en-us/connectors/connector-reference/
- group: agent
  title: ''
  type: MCPServer
  url: https://github.com/microsoft/powerbi-modeling-mcp
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/microsoft/power-platform-skills
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/microsoft-power-apps/overview
- group: agent
  href: https://artifacts.apis.io/microsoft-power-apps/agentic-access/microsoft-power-apps-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-power-apps-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-power-apps/security/microsoft-power-apps-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-power-apps-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-power-apps/security/microsoft-power-apps-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-power-apps-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-power-apps/authentication/microsoft-power-apps-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-power-apps-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-power-apps/scopes/microsoft-power-apps-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-power-apps-scopes.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.microsoft.com/en-us/power-apps/developer/
- group: operate
  title: ''
  type: Community
  url: https://powerusers.microsoft.com/
- group: company
  title: ''
  type: Blog
  url: https://powerapps.microsoft.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://powerapps.microsoft.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.powerplatform.microsoft.com/
- group: operate
  title: ''
  type: Support
  url: https://powerapps.microsoft.com/support/
- group: learn
  title: ''
  type: Training
  url: https://docs.microsoft.com/en-us/learn/powerplatform/power-apps
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/microsoft/PowerApps-Samples
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/licensing/terms/productoffering/MicrosoftPowerApps
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/
- group: docs
  title: ALM Documentation
  type: Documentation
  url: https://learn.microsoft.com/en-us/power-platform/alm/
- group: docs
  title: Pipelines
  type: Documentation
  url: https://learn.microsoft.com/en-us/power-platform/alm/pipelines
- group: docs
  title: Power Platform Developer Documentation
  type: Documentation
  url: https://learn.microsoft.com/en-us/power-platform/developer/
- group: build
  title: ''
  type: CLI
  url: https://learn.microsoft.com/en-us/power-platform/developer/cli/reference/pipeline
- group: auth
  title: ''
  type: Security
  url: https://learn.microsoft.com/en-us/power-platform/admin/wp-security
- group: docs
  title: Power Fx Overview
  type: Documentation
  url: https://learn.microsoft.com/en-us/power-platform/power-fx/overview
- group: docs
  title: Power Fx Formula Reference
  type: Documentation
  url: https://learn.microsoft.com/en-us/power-platform/power-fx/formula-reference-overview
- group: learn
  title: Deployment Training
  type: Training
  url: https://learn.microsoft.com/en-us/training/paths/simplify-power-platform-deployments/
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://learn.microsoft.com/en-us/power-platform/release-plan/2025wave1/power-apps/planned-features
created: '2024'
description: Collection of APIs for Microsoft Power Apps platform enabling low-code application development, automation, and data connectivity.
examples:
- key_count: 4
  name: Microsoft Power Apps Dataverse Web Account Collection Example
  slug: microsoft-power-apps-dataverse-web-account-collection-example
- key_count: 69
  name: Microsoft Power Apps Dataverse Web Account Example
  slug: microsoft-power-apps-dataverse-web-account-example
- key_count: 4
  name: Microsoft Power Apps Dataverse Web Contact Collection Example
  slug: microsoft-power-apps-dataverse-web-contact-collection-example
- key_count: 68
  name: Microsoft Power Apps Dataverse Web Contact Example
  slug: microsoft-power-apps-dataverse-web-contact-example
- key_count: 4
  name: Microsoft Power Apps Dataverse Web Entity Collection Example
  slug: microsoft-power-apps-dataverse-web-entity-collection-example
- key_count: 22
  name: Microsoft Power Apps Dataverse Web Entity Example
  slug: microsoft-power-apps-dataverse-web-entity-example
- key_count: 1
  name: Microsoft Power Apps Dataverse Web O Data Error Example
  slug: microsoft-power-apps-dataverse-web-o-data-error-example
features:
- description: Visual drag-and-drop app building with Power Fx formulas and pre-built templates.
  name: Low-Code Development
- description: Built-in data platform with security, business logic, and integration capabilities.
  name: Microsoft Dataverse
- description: Connect to any external API through standard and custom connector definitions.
  name: Custom Connectors
- description: Automatically generated UIs based on data model and business logic configuration.
  name: Model-Driven Apps
- description: Professional code components using TypeScript for custom controls in canvas and model-driven apps.
  name: Component Framework
finops:
- has_sources: true
  method: derived
  name: Microsoft Power Apps Finops
  primary_unit: user
  service_category: ''
  slug: microsoft-power-apps-finops
  template: false
image: https://powerplatform.microsoft.com/images/power-apps-logo.png
integrations:
- description: Native integration with Teams, SharePoint, Outlook, and Excel for productivity workflows.
  name: Microsoft 365
- description: Shared Dataverse platform with Dynamics 365 CRM and ERP modules for unified data.
  name: Dynamics 365
- description: Trigger automated flows from Power Apps for cross-system process automation.
  name: Power Automate
json_schemas:
- name: Account
  property_count: 69
  slug: microsoft-power-apps-account
- name: AccountCollection
  property_count: 4
  slug: microsoft-power-apps-accountcollection
- name: Contact
  property_count: 68
  slug: microsoft-power-apps-contact
- name: ContactCollection
  property_count: 4
  slug: microsoft-power-apps-contactcollection
- name: AccountCollection
  property_count: 4
  slug: microsoft-power-apps-dataverse-web-account-collection
- name: Account
  property_count: 69
  slug: microsoft-power-apps-dataverse-web-account
- name: ContactCollection
  property_count: 4
  slug: microsoft-power-apps-dataverse-web-contact-collection
- name: Contact
  property_count: 68
  slug: microsoft-power-apps-dataverse-web-contact
- name: EntityCollection
  property_count: 4
  slug: microsoft-power-apps-dataverse-web-entity-collection
- name: Entity
  property_count: 22
  slug: microsoft-power-apps-dataverse-web-entity
- name: ODataError
  property_count: 1
  slug: microsoft-power-apps-dataverse-web-o-data-error
- name: Microsoft Power Apps Dataverse Entity Schema
  property_count: 0
  slug: microsoft-power-apps-entity
- name: EntityCollection
  property_count: 4
  slug: microsoft-power-apps-entitycollection
- name: ODataError
  property_count: 1
  slug: microsoft-power-apps-odataerror
json_structures:
- name: Microsoft Power Apps Dataverse Web Account Collection Structure
  property_count: 4
  slug: microsoft-power-apps-dataverse-web-account-collection-structure
- name: Microsoft Power Apps Dataverse Web Account Structure
  property_count: 69
  slug: microsoft-power-apps-dataverse-web-account-structure
- name: Microsoft Power Apps Dataverse Web Contact Collection Structure
  property_count: 4
  slug: microsoft-power-apps-dataverse-web-contact-collection-structure
- name: Microsoft Power Apps Dataverse Web Contact Structure
  property_count: 68
  slug: microsoft-power-apps-dataverse-web-contact-structure
- name: Microsoft Power Apps Dataverse Web Entity Collection Structure
  property_count: 4
  slug: microsoft-power-apps-dataverse-web-entity-collection-structure
- name: Microsoft Power Apps Dataverse Web Entity Structure
  property_count: 22
  slug: microsoft-power-apps-dataverse-web-entity-structure
- name: Microsoft Power Apps Dataverse Web O Data Error Structure
  property_count: 1
  slug: microsoft-power-apps-dataverse-web-o-data-error-structure
- name: Microsoft Power Apps Structure
  property_count: 0
  slug: microsoft-power-apps-structure
jsonld:
- class_count: 0
  name: Microsoft Power Apps Context
  property_count: 5
  slug: microsoft-power-apps-context
- class_count: 0
  name: Microsoft Power Apps Dataverse Web Context
  property_count: 0
  slug: microsoft-power-apps-dataverse-web-context
layout: provider
mcp_servers:
- description: ''
  name: Microsoft Power Apps MCP Server
  slug: powerbi-modeling-mcp
modified: '2026-05-19'
name: Microsoft Power Apps
nav: Providers
network: true
overview: 'Microsoft Power Apps publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Accounts API, Contacts API, Entities API, and 12 more. Tagged areas include Business Applications, Cloud, Enterprise, Low-Code, and Microsoft.


  The Microsoft Power Apps catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Microsoft Power Apps'' developer surface includes CLI, developer portal, getting-started guide, changelog, authentication, engineering blog, pricing, and 49 more developer resources.'
plans:
- name: Microsoft Power Apps Plans Pricing
  plan_count: 5
  slug: microsoft-power-apps-plans-pricing
- name: Microsoft Power Apps Price Estimates
  plan_count: 0
  slug: microsoft-power-apps-price-estimates
random_paper: 25
rate_limits:
- limit_count: 9
  name: Microsoft Power Apps Rate Limits
  slug: microsoft-power-apps-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Microsoft Power Apps — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: microsoft-power-apps-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 116
  extends:
  - spectral:oas
  name: Microsoft Power Apps API Rules
  rule_count: 75
  severity_counts:
    error: 73
    hint: 0
    info: 1
    warn: 1
  slug: microsoft-power-apps-rules
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Microsoft Power Apps API Rules
  rule_count: 16
  severity_counts:
    error: 8
    hint: 0
    info: 0
    warn: 8
  slug: microsoft-power-apps-spectral-rules
scopes:
- name: Microsoft Power Apps Scopes
  scope_count: 2
  slug: microsoft-power-apps-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: strong
  composite: 64.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 13.2
      score: 34.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.7
  coverage:
    artifact_dirs: 39
    catalog_earned: 78.4
    catalog_earned_first_party: 24.0
    catalog_gap: 36.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 31.8
    contract_quality: 74.3
    developer_ergonomics: 72.7
    discoverability: 61.7
    operational_transparency: 71.4
  previous_composite: 64.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 34.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/microsoft-power-apps/microsoft-power-apps-2026-06-20T185522.png
security:
- kind: authentication
  name: Microsoft Power Apps Authentication
  slug: microsoft-power-apps-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Microsoft Power Apps Domain Security
  slug: microsoft-power-apps-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Microsoft Power Apps Vulnerability Disclosure
  slug: microsoft-power-apps-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: microsoft-power-apps-manage-accounts
  slug: microsoft-power-apps-manage-accounts
  url: https://artifacts.apis.io/microsoft-power-apps/skills/microsoft-power-apps-manage-accounts.md
- name: microsoft-power-apps-manage-contacts
  slug: microsoft-power-apps-manage-contacts
  url: https://artifacts.apis.io/microsoft-power-apps/skills/microsoft-power-apps-manage-contacts.md
slug: microsoft-power-apps
tags:
- Business Applications
- Cloud
- Enterprise
- Low-Code
- Microsoft
- No-Code
- Power Platform
- Software-as-a-Service
use_cases:
- description: Digitize paper-based processes and manual workflows with custom business applications.
  name: Business Process Automation
- description: Build external-facing portals using Power Pages with Dataverse Web API integration.
  name: Customer Portal
- description: Create mobile applications for field workers with offline capabilities and data sync.
  name: Field Service Apps
- description: Build CRUD applications on Dataverse for managing business data with role-based security.
  name: Data Management
website: https://www.microsoft.com/
---
