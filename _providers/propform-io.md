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
  - rate-limits
  - security
  trial: false
  try_now: true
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://propform.io/api/v1
  baseurl_source: declared
  description: REST API for managing propform forms, fields, rules, submissions, statistics, webhooks, folders, groups, PDF templates, letterheads, staff members and account settings from external tools and automati
  name: propform REST API
  slug: propform-rest-api
- description: Remote Model Context Protocol server (Streamable HTTP) that lets AI assistants such as Claude, ChatGPT, Cursor, Langdock and Mistral look up the agency onOffice field configuration and create, edit an
  name: propform MCP Server
  slug: propform-mcp-server
artifact_total: 19
asyncapis:
- description: ''
  name: Propform Io Webhooks
  slug: propform-io-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/propform-io/rate-limits/propform-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/propform-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/propform-io/plans/propform-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/propform-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/propform-io/rules/propform-io-rules.yml
  title: ''
  type: Spectral
  url: rules/propform-io-rules.yml
- group: design
  href: https://artifacts.apis.io/propform-io/json-ld/propform-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/propform-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/propform-io/vocabulary/propform-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/propform-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/propform-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/propform-io/asyncapi/propform-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/propform-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/propform-io/data-model/propform-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/propform-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/propform-io/changelog/propform-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/propform-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/propform-io/conventions/propform-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/propform-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/propform-io/authentication/propform-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/propform-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/propform-io/scopes/propform-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/propform-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/propform-io/lifecycle/propform-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/propform-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/propform-io/errors/propform-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/propform-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/propform-io/conformance/propform-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/propform-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/propform-io/llms/propform-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/propform-io-llms.txt
- group: build
  href: https://artifacts.apis.io/propform-io/mcp/propform-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/propform-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/propform-io/mcp/propform-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/propform-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/propform-io/well-known/propform-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/propform-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/propform-io/hosts/propform-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/propform-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/propform-io/integrations/propform-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/propform-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/propform-io/security/propform-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/propform-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://propform.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://propform.io/en/funktionen/entwickler
- group: docs
  title: ''
  type: Documentation
  url: https://propform.io/en/docs
- group: docs
  title: ''
  type: APIReference
  url: https://propform.io/en/docs/referenz/api
- group: start
  title: ''
  type: GettingStarted
  url: https://propform.io/en/docs/erste-schritte
- group: operate
  title: ''
  type: Support
  url: https://propform.io/en/docs/hilfe-beratung
- group: company
  title: ''
  type: Blog
  url: https://propform.io/en/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://propform.io/en/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://propform.io/en/docs/changelog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://propform.io/en/p/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://propform.io/en/p/privacypolicy
- group: other
  title: ''
  type: Subprocessors
  url: https://propform.io/en/p/data-processing
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://propform.io/en/p/privacypolicy
- group: other
  title: ''
  type: DataResidency
  url: https://propform.io/en/p/data-processing
created: '2026-12-25'
description: propform (propform.io) is a German web form builder for real estate agencies that use the onOffice enterprise CRM. Forms read from and write directly to onOffice contacts, properties, search profiles, activities, tasks, appointments, relations and files, and its PDF generator produces documents that visitors sign directly in the document before they are filed in onOffice. propform publishes a REST API (API-key bearer auth) for forms, fields, rules, submissions, PDF templates, letterheads, staff and account settings, HMAC-signed webhooks, and a remote MCP server at propform.io/mcp with OAuth 2.1, PKCE and dynamic client registration, listed in the official MCP Registry as io.propform/propform. Hosted in Germany by IONOS.
image: https://propform.io/assets/images/marketing/onoffice-marketplace-partner.png
json_schemas:
- name: PatchAccountOnofficeRequest
  property_count: 5
  slug: propform-io-patch-account-onoffice-request
- name: PatchApiV1OnofficeRelationsRequest
  property_count: 4
  slug: propform-io-patch-api-v1-onoffice-relations-request
- name: PostFormsIdFieldsRequest
  property_count: 4
  slug: propform-io-post-forms-id-fields-request
- name: PostOnofficeAddressesAddressSearchProfilesRequest
  property_count: 8
  slug: propform-io-post-onoffice-addresses-address-search-profiles-request
- name: PostOnofficeModuleRecordFilesRequest
  property_count: 11
  slug: propform-io-post-onoffice-module-record-files-request
- name: PostWebhooksRequest
  property_count: 4
  slug: propform-io-post-webhooks-request
jsonld:
- class_count: 89
  name: Propform Io Context
  property_count: 85
  slug: propform-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at propform.io over streamable HTTP requiring OAuth; 53 tools listed.
  name: propform MCP Server
  slug: io-propform-propform
modified: '2026-12-25'
name: propform
nav: Providers
network: true
overview: 'propform is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including REST API, and 1 more. Tagged areas include Company, Forms, Real Estate, On Office, and CRM.


  The propform catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  propform''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 29 more developer resources.'
plans:
- name: propform Plans Pricing
  plan_count: 8
  slug: propform-io-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 2
  name: propform Rate Limits
  slug: propform-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: propform API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 2
  slug: propform-io-rules
scopes:
- name: propform Scopes
  scope_count: 5
  slug: propform-io-scopes
  summary_line: 5 scopes
score:
  band: developing
  composite: 51.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    base: 47.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.91
  coverage:
    artifact_dirs: 26
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 36.8
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 40.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: propform Authentication
  slug: propform-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: propform Domain Security
  slug: propform-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: build-onoffice-form
  slug: propform-io-build-onoffice-form
  url: https://artifacts.apis.io/propform-io/skills/propform-io-build-onoffice-form.md
- name: receive-submissions
  slug: propform-io-receive-submissions
  url: https://artifacts.apis.io/propform-io/skills/propform-io-receive-submissions.md
slug: propform-io
tags:
- Company
- Forms
- Real Estate
- On Office
- CRM
- PDF
- E-Signature
- MCP
- Webhook
- Germany
website: https://propform.io/
---
