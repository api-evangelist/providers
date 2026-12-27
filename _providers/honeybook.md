---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 0
  name: HoneyBook Agentic Access
  operation_count: 39
  slug: honeybook-agentic-access
  summary_line: 39 operations · 26 acting
api_count: 2
apis:
- baseURL: https://api.honeybook.com/v1
  baseurl_source: declared
  description: The visual project pipeline - bookings and pipeline stage.
  name: HoneyBook Projects API
  slug: honeybook-projects-api
- baseURL: https://api.honeybook.com/v1
  baseurl_source: declared
  description: Operations about Contacts
  name: HoneyBook Contacts API
  slug: honeybook-contacts-api
- baseURL: https://api.honeybook.com/v1
  baseurl_source: declared
  description: Operations about Pipelines
  name: HoneyBook Pipeline API
  slug: honeybook-pipeline-api
- baseURL: https://api.honeybook.com/v1
  baseurl_source: declared
  description: Operations about Workspaces
  name: HoneyBook Workspaces API
  slug: honeybook-workspaces-api
- baseURL: https://api.honeybook.com/api/v3
  baseurl_source: declared
  description: Operations about Companies
  name: HoneyBook Companies API
  slug: honeybook-companies-api
- baseURL: https://api.honeybook.com/api/v3
  baseurl_source: declared
  description: Each entry below is an event HoneyBook sends to your endpoint, with its trigger, required scope, headers, body schema and example. The envelope every event shares, and the rules that apply to all of t
  name: HoneyBook Event types API
  slug: honeybook-event-types-api
- baseURL: https://api.honeybook.com/api/v3
  baseurl_source: declared
  description: Operations about Inquiries
  name: HoneyBook Inquiries API
  slug: honeybook-inquiries-api
- baseURL: https://api.honeybook.com/api/v3
  baseurl_source: declared
  description: Operations about ProjectTypes
  name: HoneyBook Project Types API
  slug: honeybook-projecttypes-api
- baseURL: https://api.honeybook.com/api/v3
  baseurl_source: declared
  description: 'Webhooks: subscribe an endpoint to HoneyBook events. Served by the HoneyBook webhooks service.'
  name: HoneyBook Webhooks API
  slug: honeybook-webhooks-api
- baseURL: https://api.honeybook.com/api/v3
  baseurl_source: declared
  description: Operations about CustomFields
  name: HoneyBook Custom Fields API
  slug: honeybook-custom-fields-api
- baseURL: https://api.honeybook.com/api/v3
  baseurl_source: declared
  description: Operations about LeadSources
  name: HoneyBook Lead Sources API
  slug: honeybook-lead-sources-api
artifact_total: 66
asyncapis:
- description: ''
  name: Honeybook Webhooks
  slug: honeybook-webhooks
collections:
- collection_type: open
  name: HoneyBook API (Modeled) Clients API
  slug: open-honeybook-clients-api
- collection_type: open
  name: HoneyBook API (Modeled) Clients Contracts API
  slug: open-honeybook-contracts-api
- collection_type: open
  name: HoneyBook API (Modeled) Clients Invoices API
  slug: open-honeybook-invoices-api
- collection_type: open
  name: HoneyBook API (Modeled) Clients Payments API
  slug: open-honeybook-payments-api
- collection_type: open
  name: HoneyBook API (Modeled) Clients Projects API
  slug: open-honeybook-projects-api
- collection_type: open
  name: HoneyBook API (Modeled) Clients Proposals API
  slug: open-honeybook-proposals-api
- collection_type: open
  name: HoneyBook API (Modeled) Clients Scheduler API
  slug: open-honeybook-scheduler-api
- collection_type: open
  name: HoneyBook API (Modeled) Clients Webhooks API
  slug: open-honeybook-webhooks-api
- collection_type: open
  name: HoneyBook API (Modeled)
  slug: open-honeybook
common:
- group: design
  href: https://artifacts.apis.io/honeybook/asyncapi/honeybook-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/honeybook-webhooks.yml
- group: build
  href: https://artifacts.apis.io/honeybook/packages/honeybook-packages.yml
  title: ''
  type: SDKs
  url: packages/honeybook-packages.yml
- group: build
  href: https://artifacts.apis.io/honeybook/packages/honeybook-packages.yml
  title: ''
  type: Packages
  url: packages/honeybook-packages.yml
- group: design
  href: https://artifacts.apis.io/honeybook/rules/honeybook-rules.yml
  title: ''
  type: Spectral
  url: rules/honeybook-rules.yml
- group: design
  href: https://artifacts.apis.io/honeybook/json-ld/honeybook-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/honeybook-context.jsonld
- group: design
  href: https://artifacts.apis.io/honeybook/vocabulary/honeybook-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/honeybook-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/honeybook/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/honeybook/data-model/honeybook-data-model.yml
  title: ''
  type: DataModel
  url: data-model/honeybook-data-model.yml
- group: operate
  href: https://artifacts.apis.io/honeybook/changelog/honeybook-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/honeybook-changelog.yml
- group: design
  href: https://artifacts.apis.io/honeybook/conventions/honeybook-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/honeybook-conventions.yml
- group: design
  href: https://artifacts.apis.io/honeybook/conventions/honeybook-conventions.yml
  title: ''
  type: Conventions
  url: conventions/honeybook-conventions.yml
- group: operate
  href: https://artifacts.apis.io/honeybook/lifecycle/honeybook-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/honeybook-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/honeybook/lifecycle/honeybook-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/honeybook-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/honeybook/errors/honeybook-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/honeybook-problem-types.yml
- group: design
  href: https://artifacts.apis.io/honeybook/conformance/honeybook-conformance.yml
  title: ''
  type: Conformance
  url: conformance/honeybook-conformance.yml
- group: agent
  href: https://artifacts.apis.io/honeybook/llms/honeybook-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/honeybook-llms.txt
- group: agent
  href: https://artifacts.apis.io/honeybook/mcp/honeybook-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/honeybook-mcp.yml
- group: agent
  href: https://artifacts.apis.io/honeybook/well-known/honeybook-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/honeybook-well-known.yml
- group: other
  href: https://artifacts.apis.io/honeybook/hosts/honeybook-hosts.yml
  title: ''
  type: Hosts
  url: hosts/honeybook-hosts.yml
- group: build
  href: https://artifacts.apis.io/honeybook/integrations/honeybook-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/honeybook-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/honeybook/vendors/honeybook-vendors.yml
  title: ''
  type: Vendors
  url: vendors/honeybook-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.honeybook.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://community.honeybook.com/site/terms
- group: operate
  title: ''
  type: Support
  url: https://help.honeybook.com/
- group: operate
  title: ''
  type: Roadmap
  url: https://community.honeybook.com/p/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.honeybook.com/legal/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.honeybook.com/company/press
- group: start
  title: ''
  type: GettingStarted
  url: https://help.honeybook.com/en/articles/2209105-bank-business-details-setup-and-verification
- group: docs
  title: ''
  type: APIReference
  url: https://developers.honeybook.com/
- group: other
  href: https://artifacts.apis.io/honeybook/capabilities/honeybook-capability-edges.yml
  title: HoneyBook Business Capability Map
  type: CapabilityMap
  url: capabilities/honeybook-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/honeybook/agentic-access/honeybook-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/honeybook-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/honeybook/security/honeybook-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/honeybook-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/honeybook/authentication/honeybook-authentication.yml
  title: ''
  type: Authentication
  url: authentication/honeybook-authentication.yml
- group: auth
  href: https://artifacts.apis.io/honeybook/scopes/honeybook-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/honeybook-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/honeybook
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/honeybook
- group: company
  title: ''
  type: Website
  url: https://www.honeybook.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.honeybook.com/en/collections/68941-integrations-and-partnerships
- group: commercial
  href: https://artifacts.apis.io/honeybook/plans/honeybook-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/honeybook-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/honeybook/rate-limits/honeybook-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/honeybook-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/honeybook/finops/honeybook-finops.yml
  title: ''
  type: FinOps
  url: finops/honeybook-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.honeybook.com/blog
coverage:
  checked: '2026-12-10'
  detail: Developer documentation is served as a custom JavaScript site without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://developers.honeybook.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-04'
description: HoneyBook is an all-in-one clientflow management platform for independent, service-based businesses - photographers, event planners, designers, consultants, coaches, and similar creative entrepreneurs. It combines CRM/lead capture, proposals, contracts and e-signature, invoicing and payments, scheduling, automations, and client communication in one product. HoneyBook does not publish a self-serve public developer API or a developer portal; third-party connectivity is offered through a limited set of native integrations (QuickBooks Online, Zoom, Calendly, Flodesk, Canva, Meta Leads, Slack, Asana, monday.com) and, most broadly, through Zapier. An internal API host (api.honeybook.com) is live and clearly powers the Zapier integration and native connectors, but HoneyBook has never published a self-serve technical reference, OAuth client registration flow, or endpoint documentation for outside developers, and community requests for direct API access date back to at least January
  2024 with no roadmap commitment as of this review.
finops:
- has_sources: true
  method: generated
  name: HoneyBook Finops
  primary_unit: ''
  service_category: Business Applications - Clientflow / CRM
  slug: honeybook-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/honeybook.png
json_schemas:
- name: addContactTag
  property_count: 5
  slug: honeybook-add-contact-tag
- name: Api_V3_Entities_CompanySummary_Page
  property_count: 2
  slug: honeybook-api-v3-entities-company-summary-page
- name: Api_V3_Entities_Contact
  property_count: 35
  slug: honeybook-api-v3-entities-contact
- name: Api_V3_Entities_CustomField_Page
  property_count: 2
  slug: honeybook-api-v3-entities-custom-field-page
- name: Api_V3_Entities_CustomField
  property_count: 11
  slug: honeybook-api-v3-entities-custom-field
- name: Api_V3_Entities_CustomFieldValue_Page
  property_count: 2
  slug: honeybook-api-v3-entities-custom-field-value-page
- name: Api_V3_Entities_CustomFieldValue
  property_count: 0
  slug: honeybook-api-v3-entities-custom-field-value
- name: Api_V3_Entities_LeadSource_Page
  property_count: 2
  slug: honeybook-api-v3-entities-lead-source-page
- name: Api_V3_Entities_LeadSource
  property_count: 4
  slug: honeybook-api-v3-entities-lead-source
- name: Api_V3_Entities_PipelineCounts
  property_count: 5
  slug: honeybook-api-v3-entities-pipeline-counts
- name: Api_V3_Entities_PipelineEntry_Page
  property_count: 2
  slug: honeybook-api-v3-entities-pipeline-entry-page
- name: Api_V3_Entities_ProjectConflicts
  property_count: 5
  slug: honeybook-api-v3-entities-project-conflicts
- name: Api_V3_Entities_ProjectDate
  property_count: 9
  slug: honeybook-api-v3-entities-project-date
- name: Api_V3_Entities_Project
  property_count: 30
  slug: honeybook-api-v3-entities-project
- name: Api_V3_Entities_ProjectType_Page
  property_count: 2
  slug: honeybook-api-v3-entities-project-type-page
- name: Api_V3_Entities_ProjectWorkspace
  property_count: 6
  slug: honeybook-api-v3-entities-project-workspace
- name: Api_V3_Entities_WorkspaceCounts
  property_count: 3
  slug: honeybook-api-v3-entities-workspace-counts
- name: Api_V3_Entities_WorkspaceDeletable
  property_count: 2
  slug: honeybook-api-v3-entities-workspace-deletable
- name: Api_V3_Entities_WorkspaceMember
  property_count: 9
  slug: honeybook-api-v3-entities-workspace-member
- name: Api_V3_Entities_Workspace
  property_count: 19
  slug: honeybook-api-v3-entities-workspace
- name: bookWorkspace
  property_count: 3
  slug: honeybook-book-workspace
- name: createContact
  property_count: 20
  slug: honeybook-create-contact
- name: createCustomField
  property_count: 6
  slug: honeybook-create-custom-field
- name: createLeadSource
  property_count: 1
  slug: honeybook-create-lead-source
- name: createProject
  property_count: 17
  slug: honeybook-create-project
- name: deleteContact
  property_count: 1
  slug: honeybook-delete-contact
- name: updateContactInteraction
  property_count: 8
  slug: honeybook-update-contact-interaction
- name: updateContact
  property_count: 19
  slug: honeybook-update-contact
- name: updateCustomField
  property_count: 4
  slug: honeybook-update-custom-field
- name: updateLeadSource
  property_count: 1
  slug: honeybook-update-lead-source
- name: updateProject
  property_count: 18
  slug: honeybook-update-project
jsonld:
- class_count: 120
  name: Honeybook Context
  property_count: 409
  slug: honeybook-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.api.honeybook.com over HTTP.
  name: HoneyBook MCP Server
  slug: honeybook
modified: '2026-07-04'
name: HoneyBook
nav: Providers
network: true
overview: 'HoneyBook publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Projects API, Contacts API, Pipeline API, and 8 more. Tagged areas include CRM, Clientflow, Proposals, Contracts, and Invoicing.


  The HoneyBook catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  HoneyBook''s developer surface includes changelog, support, getting-started guide, API reference, authentication, documentation, engineering blog, and 35 more developer resources.'
plans:
- name: HoneyBook Plans Pricing
  plan_count: 4
  slug: honeybook-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 5
  name: HoneyBook Rate Limits
  slug: honeybook-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: HoneyBook API Rules
  rule_count: 67
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 6
  slug: honeybook-rules
scopes:
- name: HoneyBook Scopes
  scope_count: 14
  slug: honeybook-scopes
  summary_line: 14 scopes · authorizationCode
score:
  band: developing
  composite: 54.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.01
      facet: regulatory
      mean: 19.5
      score: 32.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.04
  coverage:
    artifact_dirs: 37
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 78.2
    developer_ergonomics: 55.2
    discoverability: 76.7
    operational_transparency: 45.2
  previous_composite: 54.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 90.9
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 32.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/honeybook/honeybook-2026-07-25T221358.png
security:
- kind: authentication
  name: HoneyBook Authentication
  slug: honeybook-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: HoneyBook Domain Security
  slug: honeybook-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: honeybook-create-project-with-date
  slug: honeybook-create-project-with-date
  url: https://artifacts.apis.io/honeybook/skills/honeybook-create-project-with-date.md
- name: honeybook-inquiries-workflow
  slug: honeybook-inquiries-workflow
  url: https://artifacts.apis.io/honeybook/skills/honeybook-inquiries-workflow.md
- name: honeybook-list-and-get-workspace
  slug: honeybook-list-and-get-workspace
  url: https://artifacts.apis.io/honeybook/skills/honeybook-list-and-get-workspace.md
- name: honeybook-manage-webhooks
  slug: honeybook-manage-webhooks
  url: https://artifacts.apis.io/honeybook/skills/honeybook-manage-webhooks.md
slug: honeybook
tags:
- CRM
- Clientflow
- Proposals
- Contracts
- Invoicing
- Payments
- Scheduling
- Creative Entrepreneurs
- Small Business
website: https://www.honeybook.com
---
