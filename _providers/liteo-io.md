---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 64.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 62
  human_in_the_loop: 0
  name: Liteo Agentic Access
  operation_count: 95
  slug: liteo-io-agentic-access
  summary_line: 95 operations · 62 acting
api_count: 2
apis:
- description: Remote MCP server (Streamable HTTP) that lets AI clients search, read and update a Liteo workspace through named tools grouped into toolsets (crm, operations, catalog, commerce, automations, forms, wo
  name: Liteo MCP Server
  slug: liteo-mcp-server
- baseURL: https://elated-rat-401.convex.site/v1
  baseurl_source: declared
  description: The Businesses API from Liteo, for businesses.
  name: Liteo Businesses API
  slug: liteo-io-businesses-api
- baseURL: https://elated-rat-401.convex.site/v1
  baseurl_source: declared
  description: The Contacts API from Liteo, for contacts.
  name: Liteo Contacts API
  slug: liteo-io-contacts-api
- baseURL: https://elated-rat-401.convex.site/v1
  baseurl_source: declared
  description: The Custom Fields API from Liteo, for custom fields.
  name: Liteo Custom Fields API
  slug: liteo-io-custom-fields-api
- baseURL: https://elated-rat-401.convex.site/v1
  baseurl_source: declared
  description: The Deals API from Liteo, for deals.
  name: Liteo Deals API
  slug: liteo-io-deals-api
- baseURL: https://elated-rat-401.convex.site/v1
  baseurl_source: declared
  description: The Due API from Liteo, for due.
  name: Liteo Due API
  slug: liteo-io-due-api
- baseURL: https://elated-rat-401.convex.site/v1
  baseurl_source: declared
  description: The Events API from Liteo, for events.
  name: Liteo Events API
  slug: liteo-io-events-api
- baseURL: https://elated-rat-401.convex.site/v1
  baseurl_source: declared
  description: The File Uploads API from Liteo, for file uploads.
  name: Liteo File Uploads API
  slug: liteo-io-file-uploads-api
- baseURL: https://elated-rat-401.convex.site/v1
  baseurl_source: declared
  description: The Files API from Liteo, for files.
  name: Liteo Files API
  slug: liteo-io-files-api
- baseURL: https://elated-rat-401.convex.site/v1
  baseurl_source: declared
  description: The Imports API from Liteo, for imports.
  name: Liteo Imports API
  slug: liteo-io-imports-api
- baseURL: https://elated-rat-401.convex.site/v1
  baseurl_source: declared
  description: The Inbound API from Liteo, for inbound.
  name: Liteo Inbound API
  slug: liteo-io-inbound-api
- baseURL: https://elated-rat-401.convex.site/v1
  baseurl_source: declared
  description: The Invoices API from Liteo, for invoices.
  name: Liteo Invoices API
  slug: liteo-io-invoices-api
- baseURL: https://elated-rat-401.convex.site/v1
  baseurl_source: declared
  description: The Me API from Liteo, for me.
  name: Liteo Me API
  slug: liteo-io-me-api
- baseURL: https://elated-rat-401.convex.site/v1
  baseurl_source: declared
  description: The Members API from Liteo, for members.
  name: Liteo Members API
  slug: liteo-io-members-api
- baseURL: https://elated-rat-401.convex.site/v1
  baseurl_source: declared
  description: The Notes API from Liteo, for notes.
  name: Liteo Notes API
  slug: liteo-io-notes-api
- baseURL: https://elated-rat-401.convex.site/v1
  baseurl_source: declared
  description: The Openapi.json API from Liteo, for openapi.json.
  name: Liteo Openapi.json API
  slug: liteo-io-openapi-json-api
- baseURL: https://elated-rat-401.convex.site/v1
  baseurl_source: declared
  description: The Pabbly API from Liteo, for pabbly.
  name: Liteo Pabbly API
  slug: liteo-io-pabbly-api
- baseURL: https://elated-rat-401.convex.site/v1
  baseurl_source: declared
  description: The Pipelines API from Liteo, for pipelines.
  name: Liteo Pipelines API
  slug: liteo-io-pipelines-api
- baseURL: https://elated-rat-401.convex.site/v1
  baseurl_source: declared
  description: The Products API from Liteo, for products.
  name: Liteo Products API
  slug: liteo-io-products-api
- baseURL: https://elated-rat-401.convex.site/v1
  baseurl_source: declared
  description: The Projects API from Liteo, for projects.
  name: Liteo Projects API
  slug: liteo-io-projects-api
- baseURL: https://elated-rat-401.convex.site/v1
  baseurl_source: declared
  description: The Quotes API from Liteo, for quotes.
  name: Liteo Quotes API
  slug: liteo-io-quotes-api
- baseURL: https://elated-rat-401.convex.site/v1
  baseurl_source: declared
  description: The Sites API from Liteo, for sites.
  name: Liteo Sites API
  slug: liteo-io-sites-api
- baseURL: https://elated-rat-401.convex.site/v1
  baseurl_source: declared
  description: The Tags API from Liteo, for tags.
  name: Liteo Tags API
  slug: liteo-io-tags-api
- baseURL: https://elated-rat-401.convex.site/v1
  baseurl_source: declared
  description: The Tasks API from Liteo, for tasks.
  name: Liteo Tasks API
  slug: liteo-io-tasks-api
- baseURL: https://elated-rat-401.convex.site/v1
  baseurl_source: declared
  description: The Time Entries API from Liteo, for time entries.
  name: Liteo Time Entries API
  slug: liteo-io-time-entries-api
- baseURL: https://elated-rat-401.convex.site/v1
  baseurl_source: declared
  description: The Trash API from Liteo, for trash.
  name: Liteo Trash API
  slug: liteo-io-trash-api
artifact_total: 45
asyncapis:
- description: ''
  name: Liteo Io Webhooks
  slug: liteo-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/liteo-io/agentic-access/liteo-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/liteo-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/liteo-io/rate-limits/liteo-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/liteo-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/liteo-io/plans/liteo-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/liteo-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/liteo-io/rules/liteo-io-rules.yml
  title: ''
  type: Spectral
  url: rules/liteo-io-rules.yml
- group: design
  href: https://artifacts.apis.io/liteo-io/json-ld/liteo-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/liteo-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/liteo-io/vocabulary/liteo-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/liteo-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/liteo-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/liteo-io/asyncapi/liteo-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/liteo-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/liteo-io/data-model/liteo-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/liteo-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/liteo-io/conventions/liteo-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/liteo-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/liteo-io/conventions/liteo-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/liteo-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/liteo-io/scopes/liteo-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/liteo-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/liteo-io/lifecycle/liteo-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/liteo-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/liteo-io/errors/liteo-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/liteo-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/liteo-io/conformance/liteo-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/liteo-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/liteo-io/llms/liteo-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liteo-io-llms.txt
- group: build
  href: https://artifacts.apis.io/liteo-io/mcp/liteo-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/liteo-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/liteo-io/mcp/liteo-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/liteo-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/liteo-io/well-known/liteo-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/liteo-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/liteo-io/hosts/liteo-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/liteo-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/liteo-io/integrations/liteo-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/liteo-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/liteo-io/vendors/liteo-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/liteo-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/liteo-io/packages/liteo-io-packages.yml
  title: ''
  type: SDKs
  url: packages/liteo-io-packages.yml
- group: build
  href: https://artifacts.apis.io/liteo-io/packages/liteo-io-packages.yml
  title: ''
  type: Packages
  url: packages/liteo-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/liteo-io/authentication/liteo-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/liteo-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/liteo-io/security/liteo-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liteo-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://liteo.io/
- group: docs
  title: ''
  type: Documentation
  url: https://liteo.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://liteo.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://liteo.io/docs/getting-started/start-with-liteo
- group: operate
  title: ''
  type: Support
  url: https://liteo.io/support
- group: company
  title: ''
  type: Blog
  url: https://liteo.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://liteo.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.liteo.io/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.liteo.io/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://liteo.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://liteo.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://liteo.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://liteo.io/privacy
created: '2026-12-25'
description: Liteo is a simple CRM for small teams that sell products, services, or both and stay involved after the sale. It covers contacts and businesses, deals across pipelines, a product and service catalog, PDF quotes, invoices, installed equipment per customer site, service reminders, tasks, lead forms and automations. Liteo publishes a REST API with a public OpenAPI 3.1 document for Pabbly, Zapier, n8n and custom integrations, and a remote MCP server so AI clients such as Claude, ChatGPT and Cursor can work in a workspace.
image: https://liteo.io/opengraph-image-12o0cb?756db7303daccbfb
json_schemas:
- name: BusinessMatch
  property_count: 28
  slug: liteo-io-business-match
- name: Business
  property_count: 27
  slug: liteo-io-business
- name: Contact
  property_count: 27
  slug: liteo-io-contact
- name: DealLineResult
  property_count: 7
  slug: liteo-io-deal-line-result
- name: DealLines
  property_count: 5
  slug: liteo-io-deal-lines
- name: DueRecord
  property_count: 0
  slug: liteo-io-due-record
jsonld:
- class_count: 36
  name: Liteo Io Context
  property_count: 147
  slug: liteo-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.liteo.io over streamable HTTP requiring OAuth; 25 tools listed.
  name: Liteo MCP server
  slug: liteo-mcp-server
modified: '2026-12-25'
name: Liteo
nav: Providers
network: true
overview: 'Liteo publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Businesses API, Contacts API, Custom Fields API, and 23 more. Tagged areas include Company, CRM, Sales Pipeline, Quotes, and Invoicing.


  The Liteo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Liteo''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 32 more developer resources.'
plans:
- name: Liteo Plans Pricing
  plan_count: 4
  slug: liteo-io-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 6
  name: Liteo Rate Limits
  slug: liteo-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Liteo API Rules
  rule_count: 58
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 13
  slug: liteo-io-rules
scopes:
- name: Liteo Scopes
  scope_count: 66
  slug: liteo-io-scopes
  summary_line: 66 scopes
score:
  band: strong
  composite: 66.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.38
      facet: regulatory
      mean: 15.1
      score: 37.6
      weight: 0.15
    - against: peer mean
      contribution: 5.96
      facet: upsert
      mean: 7.06
      score: 66.7
      weight: 0.1
    base: 56.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.2
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 74.8
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 35.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 25
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 66.7
security:
- kind: authentication
  name: Liteo Authentication
  slug: liteo-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Liteo Domain Security
  slug: liteo-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: capture-lead
  slug: liteo-io-capture-lead
  url: https://artifacts.apis.io/liteo-io/skills/liteo-io-capture-lead.md
- name: log-project-time
  slug: liteo-io-log-project-time
  url: https://artifacts.apis.io/liteo-io/skills/liteo-io-log-project-time.md
- name: restore-trashed-record
  slug: liteo-io-restore-trashed-record
  url: https://artifacts.apis.io/liteo-io/skills/liteo-io-restore-trashed-record.md
slug: liteo-io
tags:
- Company
- CRM
- Sales Pipeline
- Quotes
- Invoicing
- Field Service Management
- MCP
- Small Business
website: https://liteo.io/
---
