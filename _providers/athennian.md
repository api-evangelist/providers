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
    error_semantics: documented
    event_surface_described: verified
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
  score: 45.4
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: 'The primary Athennian API: GraphQL queries and mutations over entities, people, addresses, affiliations (directors and officers), share classes, shareholdings and transactions, loans, deals, fund stru'
  name: Athennian GraphQL API
  slug: athennian-graphql-api
- description: 'The REST portion of the Athennian API for files: download a document by attachment id, and upload one or more files (up to 20, 50 MB each) to a person or entity record, its documents folder or its min'
  name: Athennian Documents API (REST)
  slug: athennian-documents-api
- description: 'A read-only remote Model Context Protocol server that connects AI tools such as Claude, ChatGPT, Cursor, Copilot and Gemini to Athennian entity data. Each Athennian environment has its own MCP server '
  name: Athennian Read MCP
  slug: athennian-read-mcp
- description: 'SCIM 2.0 user and group provisioning for identity providers such as Okta, Microsoft Entra ID and OneLogin: create, update, deactivate and search users, and create, update and archive user groups and t'
  name: Athennian SCIM 2.0 Provisioning API
  slug: athennian-scim-api
artifact_total: 18
asyncapis:
- description: ''
  name: Athennian Webhooks
  slug: athennian-webhooks
common:
- group: other
  title: ''
  type: Leadership
  url: https://www.athennian.com/team
- group: agent
  href: https://artifacts.apis.io/athennian/mcp/athennian-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/athennian-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/athennian/plans/athennian-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/athennian-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/athennian/rules/athennian-rules.yml
  title: ''
  type: Spectral
  url: rules/athennian-rules.yml
- group: design
  href: https://artifacts.apis.io/athennian/json-ld/athennian-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/athennian-context.jsonld
- group: design
  href: https://artifacts.apis.io/athennian/vocabulary/athennian-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/athennian-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/athennian/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/athennian/asyncapi/athennian-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/athennian-webhooks.yml
- group: design
  href: https://artifacts.apis.io/athennian/data-model/athennian-data-model.yml
  title: ''
  type: DataModel
  url: data-model/athennian-data-model.yml
- group: operate
  href: https://artifacts.apis.io/athennian/changelog/athennian-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/athennian-changelog.yml
- group: design
  href: https://artifacts.apis.io/athennian/conventions/athennian-conventions.yml
  title: ''
  type: Conventions
  url: conventions/athennian-conventions.yml
- group: start
  href: https://artifacts.apis.io/athennian/sandbox/athennian-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/athennian-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.athennian.com/technology-and-security
- group: auth
  href: https://artifacts.apis.io/athennian/authentication/athennian-authentication.yml
  title: ''
  type: Authentication
  url: authentication/athennian-authentication.yml
- group: auth
  href: https://artifacts.apis.io/athennian/scopes/athennian-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/athennian-scopes.yml
- group: design
  href: https://artifacts.apis.io/athennian/lifecycle/athennian-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/athennian-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/athennian/errors/athennian-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/athennian-error-codes.yml
- group: design
  href: https://artifacts.apis.io/athennian/conformance/athennian-conformance.yml
  title: ''
  type: Conformance
  url: conformance/athennian-conformance.yml
- group: other
  href: https://artifacts.apis.io/athennian/overlays/athennian-documents-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/athennian-documents-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/athennian/well-known/athennian-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/athennian-well-known.yml
- group: other
  href: https://artifacts.apis.io/athennian/hosts/athennian-hosts.yml
  title: ''
  type: Hosts
  url: hosts/athennian-hosts.yml
- group: build
  href: https://artifacts.apis.io/athennian/integrations/athennian-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/athennian-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/athennian/vendors/athennian-vendors.yml
  title: ''
  type: Vendors
  url: vendors/athennian-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.athennian.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.athennian.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.athennian.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.athennian.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.athennian.com/hc/en-us/articles/22402769584667-API-Setup
- group: operate
  title: ''
  type: Support
  url: https://help.athennian.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.athennian.com/resources?03ab8446_category_equal=Blog+Post
- group: commercial
  title: ''
  type: Pricing
  url: https://www.athennian.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.athennian.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.athennian.com/legal-terms-portal/developer-terms-and-conditions
- group: operate
  title: ''
  type: StatusPage
  url: https://status.athennian.com/
- group: company
  title: ''
  type: Partners
  url: https://www.athennian.com/partners-hub
- group: company
  title: ''
  type: Newsroom
  url: https://www.athennian.com/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.athennian.com/hc/en-us/articles/59260365944219-November-27-2026-What-s-New-in-Athennian
- group: auth
  href: https://artifacts.apis.io/athennian/security/athennian-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/athennian-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/athennian/security/athennian-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/athennian-domain-security.yml
created: '2026-12-09'
description: Athennian is a Calgary-founded entity management and corporate governance platform used by legal, finance, tax and compliance teams to keep entity, people, ownership, equity and debt, registration, minute book and document records in one system of record. Its developer surface is a primarily GraphQL API with a small REST Documents API for file upload and download, served from regional production and sandbox environments (Canada, US, Middle East, EU) and authenticated with an x-api-key header, alongside a read-only remote MCP server (Read MCP) that AI tools connect to over OAuth, SCIM 2.0 provisioning for identity providers, task webhooks and a Power Automate connector. API access is sold as an add-on tier with the platform.
image: https://cdn.prod.website-files.com/60ccf10f9ef34060de9640db/6915234d143ca940ab5ff1b9_Meta%20Image%20-%20Homepage.png
json_schemas:
- name: GetDownloadDocumentAttachmentidResponse
  property_count: 1
  slug: athennian-get-download-document-attachmentid-response
- name: PostUploadDocumentsRequest
  property_count: 5
  slug: athennian-post-upload-documents-request
- name: PostUploadDocumentsResponse
  property_count: 3
  slug: athennian-post-upload-documents-response
jsonld:
- class_count: 3
  name: Athennian Context
  property_count: 8
  slug: athennian-context
layout: provider
mcp_servers:
- description: Read MCP is a read-only remote MCP server that connects AI tools (Claude, Cursor, Copilot in VS Code, ChatGPT, Gemini CLI / Code Assist) to Athennian entity data over OAuth. Each Athennian environment
  name: Athennian Read MCP
  slug: athennian-read-mcp
modified: '2026-12-09'
name: Athennian
nav: Providers
network: true
overview: 'Athennian is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Documents API (REST), and 3 more. Tagged areas include Company, Entity Management, Corporate Governance, Legal Tech, and GraphQL.


  The Athennian catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Athennian''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, support, and 32 more developer resources.'
plans:
- name: Athennian Plans Pricing
  plan_count: 3
  slug: athennian-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Athennian Rate Limits
  slug: athennian-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Athennian API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: athennian-rules
scopes:
- name: Athennian Scopes
  scope_count: 2
  slug: athennian-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 51.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.95
      facet: regulatory
      mean: 15.1
      score: 34.8
      weight: 0.15
    base: 48.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.46
  coverage:
    artifact_dirs: 31
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 28.4
    developer_ergonomics: 64.5
    discoverability: 68.3
    operational_transparency: 35.7
  previous_composite: 51.5
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Athennian Authentication
  slug: athennian-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Athennian Domain Security
  slug: athennian-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Athennian Trust Center
  slug: athennian-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 1
skills:
- name: athennian-upload-and-retrieve-documents
  slug: athennian-upload-and-retrieve-documents
  url: https://artifacts.apis.io/athennian/skills/athennian-upload-and-retrieve-documents.md
slug: athennian
tags:
- Company
- Entity Management
- Corporate Governance
- Legal Tech
- GraphQL
- MCP
- SCIM
- Compliance
- Cap Table
website: https://www.athennian.com
---
