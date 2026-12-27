---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Whaly Agentic Access
  operation_count: 37
  slug: whaly-agentic-access
  summary_line: 37 operations · 13 acting
api_count: 2
apis:
- description: 'Embed a Whaly report or the Whaly calendar in your own app through a signed URL: your server signs a short-lived HS256 JWT with the organization Client Secret and the page loads it in an iframe.'
  name: Whaly Embed API
  slug: whaly-embed-api
- description: Remote MCP server, advertised in the developer portal llms.txt, that lets agents search and read the Whaly developer documentation (searchDocumentation, getPage, sendFeedback). It serves documentation
  name: Whaly Developer Portal MCP Server
  slug: whaly-docs-mcp
- baseURL: https://{orgSlug}.my.whaly.io
  baseurl_source: declared
  description: The CDN API from Whaly, for cdn.
  name: Whaly CDN API
  slug: whaly-cdn-api
- baseURL: https://{orgSlug}.my.whaly.io
  baseurl_source: declared
  description: The Documents API from Whaly, for documents.
  name: Whaly Documents API
  slug: whaly-documents-api
- baseURL: https://{orgSlug}.my.whaly.io
  baseurl_source: declared
  description: The Exports API from Whaly, for exports.
  name: Whaly Exports API
  slug: whaly-exports-api
- baseURL: https://{orgSlug}.my.whaly.io
  baseurl_source: declared
  description: The Object Events API from Whaly, for object events.
  name: Whaly Object Events API
  slug: whaly-object-events-api
- baseURL: https://{orgSlug}.my.whaly.io
  baseurl_source: declared
  description: The Object Storage API from Whaly, for object storage.
  name: Whaly Object Storage API
  slug: whaly-object-storage-api
- baseURL: https://{orgSlug}.my.whaly.io
  baseurl_source: declared
  description: The Objects API from Whaly, for objects.
  name: Whaly Objects API
  slug: whaly-objects-api
- baseURL: https://{orgSlug}.my.whaly.io
  baseurl_source: declared
  description: The Partner Portals API from Whaly, for partner portals.
  name: Whaly Partner Portals API
  slug: whaly-partner-portals-api
- baseURL: https://{orgSlug}.my.whaly.io
  baseurl_source: declared
  description: The Roles API from Whaly, for roles.
  name: Whaly Roles API
  slug: whaly-roles-api
- baseURL: https://{orgSlug}.my.whaly.io
  baseurl_source: declared
  description: The User Attributes API from Whaly, for user attributes.
  name: Whaly User Attributes API
  slug: whaly-user-attributes-api
- baseURL: https://{orgSlug}.my.whaly.io
  baseurl_source: declared
  description: The Warehouses API from Whaly, for warehouses.
  name: Whaly Warehouses API
  slug: whaly-warehouses-api
artifact_total: 32
common:
- group: agent
  href: https://artifacts.apis.io/whaly/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/whaly/integrations/whaly-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/whaly-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/whaly/agentic-access/whaly-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/whaly-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/whaly/rate-limits/whaly-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/whaly-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/whaly/rules/whaly-rules.yml
  title: ''
  type: Spectral
  url: rules/whaly-rules.yml
- group: design
  href: https://artifacts.apis.io/whaly/json-ld/whaly-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/whaly-context.jsonld
- group: design
  href: https://artifacts.apis.io/whaly/vocabulary/whaly-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/whaly-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/whaly/data-model/whaly-data-model.yml
  title: ''
  type: DataModel
  url: data-model/whaly-data-model.yml
- group: design
  href: https://artifacts.apis.io/whaly/components/whaly-components.yml
  title: ''
  type: Components
  url: components/whaly-components.yml
- group: design
  href: https://artifacts.apis.io/whaly/conventions/whaly-conventions.yml
  title: ''
  type: Conventions
  url: conventions/whaly-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://whaly.io/en-us/security
- group: design
  href: https://artifacts.apis.io/whaly/errors/whaly-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/whaly-error-codes.yml
- group: design
  href: https://artifacts.apis.io/whaly/errors/whaly-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/whaly-problem-types.yml
- group: design
  href: https://artifacts.apis.io/whaly/conformance/whaly-conformance.yml
  title: ''
  type: Conformance
  url: conformance/whaly-conformance.yml
- group: agent
  href: https://artifacts.apis.io/whaly/llms/whaly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/whaly-llms.txt
- group: build
  href: https://artifacts.apis.io/whaly/mcp/whaly-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/whaly-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/whaly/well-known/whaly-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/whaly-well-known.yml
- group: other
  href: https://artifacts.apis.io/whaly/hosts/whaly-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/whaly-hosts.yml
- group: other
  href: https://artifacts.apis.io/whaly/vendors/whaly-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/whaly-vendors.yml
- group: auth
  href: https://artifacts.apis.io/whaly/authentication/whaly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/whaly-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://whaly.io/en-us
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.whaly.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.whaly.io
- group: docs
  title: ''
  type: APIReference
  url: https://developers.whaly.io/rest-api/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://help.whaly.io/core-concepts/getting-started
- group: operate
  title: ''
  type: Support
  url: https://help.whaly.io/
- group: company
  title: ''
  type: Blog
  url: https://whaly.io/en-us/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://whaly.io/en-us/blog/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://whaly.io/en-us/pricing
- group: start
  title: ''
  type: Login
  url: https://app.whaly.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://policies.whaly.io/policies/customer-terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.whaly.io/policies/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://whaly.io/en-us/security
- group: agent
  title: ''
  type: LLMsTxt
  url: https://developers.whaly.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/whaly/security/whaly-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/whaly-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/whaly/security/whaly-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/whaly-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/whaly/security/whaly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whaly-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://policies.whaly.io/policies/privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://compliance.whaly.io/subprocessors
created: '2026-12-24'
description: Whaly is a Y Combinator-backed AI sales copilot and revenue intelligence platform for field sales and CPG/retail commercial execution. It connects CRM, store and warehouse data, lets teams model and explore it with self-service BI, build custom apps and copilots on top of it, and embed reports and calendars into their own products. Developers integrate through a per-organization REST API authenticated with Service Account secret keys, and an Embed API that signs JWT URLs for iframes.
image: https://whaly.cdn.prismic.io/whaly/afxT2sBOoF08xtdJ_MetaContact-1-.svg
json_schemas:
- name: CreateDocumentDto
  property_count: 14
  slug: whaly-create-document-dto
- name: CreateObjectEventDto
  property_count: 16
  slug: whaly-create-object-event-dto
- name: DocumentDto
  property_count: 15
  slug: whaly-document-dto
- name: ExportRunDto
  property_count: 15
  slug: whaly-export-run-dto
- name: ObjectEventDto
  property_count: 25
  slug: whaly-object-event-dto
- name: UpdateObjectEventDto
  property_count: 15
  slug: whaly-update-object-event-dto
jsonld:
- class_count: 30
  name: Whaly Context
  property_count: 98
  slug: whaly-context
layout: provider
mcp_servers:
- description: Remote MCP server advertised in the Whaly developer portal llms.txt ("Agents can also search and read this documentation through its MCP server"). It is the GitBook-hosted documentation MCP for develo
  name: Whaly Developer Portal MCP Server
  slug: whaly-developer-portal-mcp-server
modified: '2026-12-24'
name: Whaly
nav: Providers
network: true
overview: 'Whaly publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including CDN API, Documents API, Exports API, and 9 more. Tagged areas include Company, Analytics, Business Intelligence, Sales, and Revenue Intelligence.


  The Whaly catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Whaly''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, changelog, and 32 more developer resources.'
plans:
- name: Whaly Plans Pricing
  plan_count: 0
  slug: whaly-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 1
  name: Whaly Rate Limits
  slug: whaly-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Whaly API Rules
  rule_count: 47
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 2
  slug: whaly-rules
score:
  band: strong
  composite: 58.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.52
      facet: regulatory
      mean: 15.1
      score: 45.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.53
  coverage:
    artifact_dirs: 24
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 70.8
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Whaly Authentication
  slug: whaly-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Whaly Domain Security
  slug: whaly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Whaly Vulnerability Disclosure
  slug: whaly-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Whaly Trust Center
  slug: whaly-trust-center
  summary_line: SOC 2, GDPR
skill_count: 4
skills:
- name: whaly-manage-object-events
  slug: whaly-manage-object-events
  url: https://artifacts.apis.io/whaly/skills/whaly-manage-object-events.md
- name: whaly-manage-partner-portal-users
  slug: whaly-manage-partner-portal-users
  url: https://artifacts.apis.io/whaly/skills/whaly-manage-partner-portal-users.md
- name: whaly-object-storage-download
  slug: whaly-object-storage-download
  url: https://artifacts.apis.io/whaly/skills/whaly-object-storage-download.md
- name: whaly-run-export
  slug: whaly-run-export
  url: https://artifacts.apis.io/whaly/skills/whaly-run-export.md
slug: whaly
tags:
- Company
- Analytics
- Business Intelligence
- Sales
- Revenue Intelligence
- Retail
- Data Warehouse
- Embedded Analytics
website: https://whaly.io/en-us
---
