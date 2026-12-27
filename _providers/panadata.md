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
  - sandbox
  trial: false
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 64.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Panadata Agentic Access
  operation_count: 49
  slug: panadata-agentic-access
  summary_line: 49 operations · 11 acting
api_count: 3
apis:
- description: Remote streamable-HTTP MCP server exposing the Panadata API as tools for Claude, ChatGPT, Cursor, Gemini and other MCP clients. A no-key public endpoint answers the level-0 free tier; the account endp
  name: Panadata MCP Server
  slug: panadata-mcp
- baseURL: https://api.panadata.net
  baseurl_source: declared
  description: The Catalog API from Panadata, for catalog.
  name: Panadata Catalog API
  slug: panadata-catalog-api
- baseURL: https://api.panadata.net
  baseurl_source: declared
  description: The Context API from Panadata, for context.
  name: Panadata Context API
  slug: panadata-context-api
- baseURL: https://api.panadata.net
  baseurl_source: declared
  description: The Documents API from Panadata, for documents.
  name: Panadata Documents API
  slug: panadata-documents-api
- baseURL: https://api.panadata.net
  baseurl_source: declared
  description: The Downloads API from Panadata, for downloads.
  name: Panadata Downloads API
  slug: panadata-downloads-api
- baseURL: https://api.panadata.net
  baseurl_source: declared
  description: The Entities API from Panadata, for entities.
  name: Panadata Entities API
  slug: panadata-entities-api
- baseURL: https://api.panadata.net
  baseurl_source: declared
  description: The Estimates API from Panadata, for estimates.
  name: Panadata Estimates API
  slug: panadata-estimates-api
- baseURL: https://api.panadata.net
  baseurl_source: declared
  description: The Gov Entities API from Panadata, for gov entities.
  name: Panadata Gov Entities API
  slug: panadata-gov-entities-api
- baseURL: https://api.panadata.net
  baseurl_source: declared
  description: The Missing Records API from Panadata, for missing records.
  name: Panadata Missing Records API
  slug: panadata-missing-records-api
- baseURL: https://api.panadata.net
  baseurl_source: declared
  description: The Resolve API from Panadata, for resolve.
  name: Panadata Resolve API
  slug: panadata-resolve-api
- baseURL: https://api.panadata.net
  baseurl_source: declared
  description: The Search API from Panadata, for search.
  name: Panadata Search API
  slug: panadata-search-api
- baseURL: https://api.panadata.net
  baseurl_source: declared
  description: The Update Requests API from Panadata, for update requests.
  name: Panadata Update Requests API
  slug: panadata-update-requests-api
artifact_total: 31
asyncapis:
- description: ''
  name: Panadata Webhooks Catalog
  slug: panadata-webhooks-catalog
common:
- group: agent
  href: https://artifacts.apis.io/panadata/agentic-access/panadata-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/panadata-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/panadata/rate-limits/panadata-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/panadata-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/panadata/plans/panadata-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/panadata-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/panadata/plans/panadata-mcp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/panadata-mcp-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/panadata/rules/panadata-rules.yml
  title: ''
  type: Spectral
  url: rules/panadata-rules.yml
- group: design
  href: https://artifacts.apis.io/panadata/json-ld/panadata-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/panadata-context.jsonld
- group: design
  href: https://artifacts.apis.io/panadata/vocabulary/panadata-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/panadata-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/panadata/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/panadata/asyncapi/panadata-webhooks-catalog.yml
  title: ''
  type: Webhooks
  url: asyncapi/panadata-webhooks-catalog.yml
- group: design
  href: https://artifacts.apis.io/panadata/data-model/panadata-data-model.yml
  title: ''
  type: DataModel
  url: data-model/panadata-data-model.yml
- group: operate
  href: https://artifacts.apis.io/panadata/changelog/panadata-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/panadata-changelog.yml
- group: design
  href: https://artifacts.apis.io/panadata/conventions/panadata-conventions.yml
  title: ''
  type: Conventions
  url: conventions/panadata-conventions.yml
- group: start
  href: https://artifacts.apis.io/panadata/sandbox/panadata-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/panadata-sandbox.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://platform.panadata.net/docs/notas
- group: design
  href: https://artifacts.apis.io/panadata/lifecycle/panadata-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/panadata-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/panadata/errors/panadata-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/panadata-error-codes.yml
- group: design
  href: https://artifacts.apis.io/panadata/errors/panadata-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/panadata-problem-types.yml
- group: design
  href: https://artifacts.apis.io/panadata/conformance/panadata-conformance.yml
  title: ''
  type: Conformance
  url: conformance/panadata-conformance.yml
- group: other
  href: https://artifacts.apis.io/panadata/overlays/panadata-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/panadata-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/panadata/llms/panadata-website-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/panadata-website-llms.txt
- group: agent
  href: https://artifacts.apis.io/panadata/llms/panadata-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/panadata-llms.txt
- group: build
  href: https://artifacts.apis.io/panadata/mcp/panadata-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/panadata-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/panadata/mcp/panadata-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/panadata-mcp.yml
- group: agent
  href: https://artifacts.apis.io/panadata/well-known/panadata-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/panadata-well-known.yml
- group: other
  href: https://artifacts.apis.io/panadata/hosts/panadata-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/panadata-hosts.yml
- group: build
  href: https://artifacts.apis.io/panadata/integrations/panadata-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/panadata-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/panadata/vendors/panadata-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/panadata-vendors.yml
- group: auth
  href: https://artifacts.apis.io/panadata/authentication/panadata-authentication.yml
  title: ''
  type: Authentication
  url: authentication/panadata-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.panadata.net
- group: auth
  href: https://artifacts.apis.io/panadata/security/panadata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/panadata-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://platform.panadata.net
- group: docs
  title: ''
  type: Documentation
  url: https://platform.panadata.net/docs
- group: docs
  title: ''
  type: APIReference
  url: https://platform.panadata.net/docs/referencia
- group: start
  title: ''
  type: GettingStarted
  url: https://platform.panadata.net/docs/empezar
- group: commercial
  title: ''
  type: Pricing
  url: https://platform.panadata.net/docs/precios
- group: start
  title: ''
  type: SignUp
  url: https://platform.panadata.net/users/sign_up
- group: start
  title: ''
  type: Login
  url: https://www.panadata.net/es/users/sign_in
- group: operate
  title: ''
  type: HelpCenter
  url: https://helpcenter.panadata.net/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://helpcenter.panadata.net/articulos/terminos-y-condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://helpcenter.panadata.net/articulos/terminos-y-condiciones
- group: operate
  title: ''
  type: ChangeLog
  url: https://platform.panadata.net/docs/notas
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/panadata
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@panadatalatam
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://helpcenter.panadata.net/articulos/terminos-y-condiciones
created: '2026-12-23'
description: Panadata is a public-records data intelligence platform for Panama, with Ecuador in beta, operated by Crowbar, Inc. (Panama). It consolidates the Public Registry, Gaceta Oficial, court dockets, real estate, vehicles and vessels, foreign trade, public procurement, government payroll, local and international sanctions/PEP screening and press into one REST API (v5, typed opaque ids such as pa_own_<n>) and a remote MCP server, used for KYC, KYB, AML and due diligence. Access is Bearer pk_ keys with a free DAT-FREE tier, prepaid token packs and MCP subscriptions.
image: https://platform.panadata.net/og-card.png
json_schemas:
- name: CssMorosoMencion
  property_count: 15
  slug: panadata-css-moroso-mencion
- name: DatFree
  property_count: 19
  slug: panadata-dat-free
- name: InlineMeta
  property_count: 8
  slug: panadata-inline-meta
- name: Pagination
  property_count: 7
  slug: panadata-pagination
- name: Presencia
  property_count: 5
  slug: panadata-presencia
- name: ResolveBatchItem
  property_count: 8
  slug: panadata-resolve-batch-item
jsonld:
- class_count: 38
  name: Panadata Context
  property_count: 197
  slug: panadata-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.panadata.net over streamable HTTP requiring OAuth; 28 tools listed.
  name: Panadata MCP Server
  slug: panadata-api
modified: '2026-12-23'
name: Panadata
nav: Providers
network: true
overview: 'Panadata publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Catalog API, Context API, Documents API, and 9 more. Tagged areas include Company, Public Records, KYC, KYB, and AML.


  The Panadata catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Panadata''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, pricing, and 37 more developer resources.'
plans:
- name: Panadata Mcp Plans Pricing
  plan_count: 3
  slug: panadata-mcp-plans-pricing
- name: Panadata Plans Pricing
  plan_count: 6
  slug: panadata-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 8
  name: Panadata Rate Limits
  slug: panadata-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Panadata API Rules
  rule_count: 49
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 8
  slug: panadata-rules
score:
  band: strong
  composite: 63.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 61.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.46
  coverage:
    artifact_dirs: 30
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 72.0
    developer_ergonomics: 62.2
    discoverability: 80.0
    operational_transparency: 61.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Panadata Authentication
  slug: panadata-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Panadata Domain Security
  slug: panadata-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: panadata-entity-full-profile
  slug: panadata-entity-full-profile
  url: https://artifacts.apis.io/panadata/skills/panadata-entity-full-profile.md
- name: panadata-kyb-quick-check
  slug: panadata-kyb-quick-check
  url: https://artifacts.apis.io/panadata/skills/panadata-kyb-quick-check.md
- name: panadata-resolve-gov-entities
  slug: panadata-resolve-gov-entities
  url: https://artifacts.apis.io/panadata/skills/panadata-resolve-gov-entities.md
slug: panadata
tags:
- Company
- Public Records
- KYC
- KYB
- AML
- Due Diligence
- Compliance
- Sanctions Screening
- Corporate Registry
- Panama
- MCP
website: https://www.panadata.net
---
