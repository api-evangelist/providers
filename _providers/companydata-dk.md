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
    agent_card: flavored
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: companydata.dk Agentic Access
  operation_count: 99
  slug: companydata-dk-agentic-access
  summary_line: 99 operations · 21 acting
api_count: 2
apis:
- baseURL: https://api.companydata.dk
  baseurl_source: declared
  description: The Account API from companydata.dk — 2 operation(s) for account.
  name: companydata.dk Account API
  slug: companydata-dk-account-api
- baseURL: https://api.companydata.dk
  baseurl_source: declared
  description: The Auditors API from companydata.dk — 2 operation(s) for auditors.
  name: companydata.dk Auditors API
  slug: companydata-dk-auditors-api
- baseURL: https://api.companydata.dk
  baseurl_source: declared
  description: The Companies API from companydata.dk — 30 operation(s) for companies.
  name: companydata.dk Companies API
  slug: companydata-dk-companies-api
- baseURL: https://api.companydata.dk
  baseurl_source: declared
  description: 'A drop-in replacement for the cvrapi.dk API (version 6): same parameters, same response format, same error bodies. Replace `cvrapi.dk` with `api.companydata.dk/cvrapi` in your base URL. Everyone gets '
  name: companydata.dk cvrapi.dk compatibility API
  slug: companydata-dk-cvrapi-dk-compatibility-api
- baseURL: https://api.companydata.dk
  baseurl_source: declared
  description: 'EAN (GLN) numbers and Peppol endpoints of Danish companies and public institutions: who receives invoices on an EAN, and in which formats (OIOUBL, Peppol BIS Billing 3.0). Refreshed daily from the Pep'
  name: companydata.dk E Invoicing API
  slug: companydata-dk-e-invoicing-api
- baseURL: https://api.companydata.dk
  baseurl_source: declared
  description: Statstidende notices about companies (bankruptcy, reconstruction, forced auctions, liquidation, general meetings, capital changes, mergers) with history since March 2026, filters and a polling cursor.
  name: companydata.dk Legal notices API
  slug: companydata-dk-legal-notices-api
- baseURL: https://api.companydata.dk
  baseurl_source: declared
  description: The Participants API from companydata.dk — 8 operation(s) for participants.
  name: companydata.dk Participants API
  slug: companydata-dk-participants-api
- baseURL: https://api.companydata.dk
  baseurl_source: declared
  description: The Production Units API from companydata.dk — 4 operation(s) for production units.
  name: companydata.dk Production Units API
  slug: companydata-dk-production-units-api
- baseURL: https://api.companydata.dk
  baseurl_source: declared
  description: The Properties API from companydata.dk — 7 operation(s) for properties.
  name: companydata.dk Properties API
  slug: companydata-dk-properties-api
- baseURL: https://api.companydata.dk
  baseurl_source: declared
  description: The Reference Data API from companydata.dk — 8 operation(s) for reference data.
  name: companydata.dk Reference Data API
  slug: companydata-dk-reference-data-api
- baseURL: https://api.companydata.dk
  baseurl_source: declared
  description: The Screening API from companydata.dk — 8 operation(s) for screening.
  name: companydata.dk Screening API
  slug: companydata-dk-screening-api
- baseURL: https://api.companydata.dk
  baseurl_source: declared
  description: Webhooks let your application receive real-time notifications when company data changes in the CVR registry. Useful for monitoring a portfolio of clients, prospects, suppliers, or any list of CVRs you
  name: companydata.dk Webhooks API
  slug: companydata-dk-webhooks-api
- baseURL: https://api.companydata.dk
  baseurl_source: declared
  description: The Working Lists API from companydata.dk — 6 operation(s) for working lists.
  name: companydata.dk Working Lists API
  slug: companydata-dk-working-lists-api
artifact_total: 58
common:
- group: other
  href: https://artifacts.apis.io/companydata-dk/capabilities/companydata-dk-capability-edges.yml
  title: companydata.dk Business Capability Map
  type: CapabilityMap
  url: capabilities/companydata-dk-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/companydata-dk/agentic-access/companydata-dk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/companydata-dk-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/companydata-dk/rate-limits/companydata-dk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/companydata-dk-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/companydata-dk/plans/companydata-dk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/companydata-dk-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/companydata-dk/rules/companydata-dk-rules.yml
  title: ''
  type: Spectral
  url: rules/companydata-dk-rules.yml
- group: design
  href: https://artifacts.apis.io/companydata-dk/json-ld/companydata-dk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/companydata-dk-context.jsonld
- group: design
  href: https://artifacts.apis.io/companydata-dk/vocabulary/companydata-dk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/companydata-dk-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/companydata-dk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/companydata-dk/data-model/companydata-dk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/companydata-dk-data-model.yml
- group: design
  href: https://artifacts.apis.io/companydata-dk/components/companydata-dk-components.yml
  title: ''
  type: Components
  url: components/companydata-dk-components.yml
- group: design
  href: https://artifacts.apis.io/companydata-dk/conventions/companydata-dk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/companydata-dk-conventions.yml
- group: start
  href: https://artifacts.apis.io/companydata-dk/sandbox/companydata-dk-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/companydata-dk-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/companydata-dk/lifecycle/companydata-dk-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/companydata-dk-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/companydata-dk/lifecycle/companydata-dk-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/companydata-dk-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/companydata-dk/errors/companydata-dk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/companydata-dk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/companydata-dk/conformance/companydata-dk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/companydata-dk-conformance.yml
- group: other
  href: https://artifacts.apis.io/companydata-dk/overlays/companydata-dk-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/companydata-dk-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/companydata-dk/llms/companydata-dk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/companydata-dk-llms.txt
- group: other
  href: https://artifacts.apis.io/companydata-dk/a2a/companydata-dk-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/companydata-dk-a2a.yml
- group: build
  href: https://artifacts.apis.io/companydata-dk/mcp/companydata-dk-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/companydata-dk-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/companydata-dk/well-known/companydata-dk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/companydata-dk-well-known.yml
- group: other
  href: https://artifacts.apis.io/companydata-dk/hosts/companydata-dk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/companydata-dk-hosts.yml
- group: build
  href: https://artifacts.apis.io/companydata-dk/integrations/companydata-dk-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/companydata-dk-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/companydata-dk/vendors/companydata-dk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/companydata-dk-vendors.yml
- group: build
  href: https://artifacts.apis.io/companydata-dk/packages/companydata-dk-packages.yml
  title: ''
  type: SDKs
  url: packages/companydata-dk-packages.yml
- group: build
  href: https://artifacts.apis.io/companydata-dk/packages/companydata-dk-packages.yml
  title: ''
  type: Packages
  url: packages/companydata-dk-packages.yml
- group: auth
  href: https://artifacts.apis.io/companydata-dk/authentication/companydata-dk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/companydata-dk-authentication.yml
- group: auth
  href: https://artifacts.apis.io/companydata-dk/security/companydata-dk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/companydata-dk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://companydata.dk/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://companydata.dk/da/api
- group: docs
  title: ''
  type: APIReference
  url: https://api.companydata.dk/v1/docs
- group: docs
  title: ''
  type: Documentation
  url: https://docs.companydata.dk/
- group: commercial
  title: ''
  type: Pricing
  url: https://companydata.dk/da/priser
- group: operate
  title: ''
  type: Support
  url: https://companydata.dk/da/contact
- group: start
  title: ''
  type: SignUp
  url: https://companydata.dk/da/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://companydata.dk/da/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://companydata.dk/da/privacy
- group: docs
  title: ''
  type: Guides
  url: https://companydata.dk/da/guider
- group: agent
  title: ''
  type: MCPServer
  url: https://companydata.dk/da/integrationer/mcp
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/companydata-dk
- group: other
  title: ''
  type: X
  url: https://x.com/companydata_dk
- group: commercial
  href: https://artifacts.apis.io/companydata-dk/terms/companydata-dk-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/companydata-dk-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/companydata-dk/privacy/companydata-dk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/companydata-dk-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/companydata-dk/eligibility/companydata-dk-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/companydata-dk-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/companydata-dk/ai-preferences/companydata-dk-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/companydata-dk-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/companydata-dk/data-license/companydata-dk-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/companydata-dk-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://companydata.dk/.well-known/agent-skills/index.json
created: '2026-11-04'
description: companydata.dk is a Danish company-data service operated by Uneven Bits ApS (CVR 30487842, Copenhagen). It offers free CVR lookups with annual accounts back to 2012, ownership and management, properties, Statstidende notices and court cases for more than 860,000 active Danish companies, updated several times a day from public registers. It adds credit scoring with recommended credit limits, lead-list building, company monitoring, and a REST API (api.companydata.dk) with webhooks, Zapier and an MCP server for AI assistants; Basic includes 1,000 API calls per month and Pro 300,000.
image: https://companydata.dk/favicon.ico
json_schemas:
- name: AccountResponse
  property_count: 2
  slug: companydata-dk-account-response
- name: UsageResponse
  property_count: 2
  slug: companydata-dk-app-routers-account-usage-response
- name: IndustryListResponse
  property_count: 2
  slug: companydata-dk-app-routers-reference-industry-list-response
- name: MunicipalityListResponse
  property_count: 2
  slug: companydata-dk-app-routers-reference-municipality-list-response
- name: PostalCodeListResponse
  property_count: 2
  slug: companydata-dk-app-routers-reference-postal-code-list-response
- name: AuditorProfile
  property_count: 8
  slug: companydata-dk-auditor-profile
- name: BulkCreateRequest
  property_count: 2
  slug: companydata-dk-bulk-create-request
- name: BulkCreateResult
  property_count: 4
  slug: companydata-dk-bulk-create-result
- name: CDSSummary
  property_count: 8
  slug: companydata-dk-cdssummary
- name: CreateActivityRequest
  property_count: 4
  slug: companydata-dk-create-activity-request
- name: CreateRecordRequest
  property_count: 2
  slug: companydata-dk-create-record-request
- name: EanLookupResponse
  property_count: 3
  slug: companydata-dk-ean-lookup-response
- name: EanSearchResponse
  property_count: 4
  slug: companydata-dk-ean-search-response
- name: FeedNotice
  property_count: 22
  slug: companydata-dk-feed-notice
- name: IndustryTranslationsResponse
  property_count: 2
  slug: companydata-dk-industry-translations-response
- name: Municipality
  property_count: 4
  slug: companydata-dk-municipality
- name: ParticipantPortfolioResponse
  property_count: 2
  slug: companydata-dk-participant-portfolio-response
- name: ParticipantResponse
  property_count: 2
  slug: companydata-dk-participant-response
- name: ParticipantSearchResponse
  property_count: 3
  slug: companydata-dk-participant-search-response
- name: PostalCode
  property_count: 4
  slug: companydata-dk-postal-code
- name: ProductionUnitResponse
  property_count: 3
  slug: companydata-dk-production-unit-response
- name: ProductionUnitSearchResponse
  property_count: 3
  slug: companydata-dk-production-unit-search-response
- name: PropertyDetailResponse
  property_count: 20
  slug: companydata-dk-property-detail-response
- name: RecordsResponse
  property_count: 2
  slug: companydata-dk-records-response
- name: SavedScreenCreate
  property_count: 3
  slug: companydata-dk-saved-screen-create
- name: SavedScreenResponse
  property_count: 9
  slug: companydata-dk-saved-screen-response
- name: SavedScreenUpdate
  property_count: 5
  slug: companydata-dk-saved-screen-update
- name: ScreenExportRequest
  property_count: 5
  slug: companydata-dk-screen-export-request
- name: ScreenExportStatusResponse
  property_count: 9
  slug: companydata-dk-screen-export-status-response
- name: ScreenRequest
  property_count: 4
  slug: companydata-dk-screen-request
- name: UpdateRecordRequest
  property_count: 2
  slug: companydata-dk-update-record-request
- name: WebhookResponse
  property_count: 11
  slug: companydata-dk-webhook-response
- name: WebhookWithSecret
  property_count: 12
  slug: companydata-dk-webhook-with-secret
jsonld:
- class_count: 120
  name: Companydata Dk Context
  property_count: 409
  slug: companydata-dk-context
layout: provider
mcp_servers:
- description: ''
  name: companydata.dk MCP Server
  slug: mcp
- description: Danish company registry (CVR). Search companies, fetch profiles, annual financial statements, ownership, production units, and build sales-prospecting lead lists.
  name: companydata.dk MCP server
  slug: companydata
modified: '2026-11-04'
name: companydata.dk
nav: Providers
network: true
overview: 'companydata.dk publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Auditors API, Companies API, and 10 more. Tagged areas include Company Data, Business Registry, CVR, Denmark, and Credit Scoring.


  The companydata.dk catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  companydata.dk''s developer surface includes sandbox, authentication, API reference, documentation, pricing, support, signup flow, and 40 more developer resources.'
plans:
- name: companydata.dk Plans Pricing
  plan_count: 3
  slug: companydata-dk-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 6
  name: companydata.dk Rate Limits
  slug: companydata-dk-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: companydata.dk API Rules
  rule_count: 56
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 10
  slug: companydata-dk-rules
score:
  band: strong
  composite: 63.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.15
  coverage:
    artifact_dirs: 36
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 35.6
    contract_quality: 75.6
    developer_ergonomics: 57.6
    discoverability: 85.0
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - denmark
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 63.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: companydata.dk Authentication
  slug: companydata-dk-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: companydata.dk Domain Security
  slug: companydata-dk-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: build-a-lead-list
  slug: companydata-dk-build-a-lead-list
  url: https://artifacts.apis.io/companydata-dk/skills/companydata-dk-build-a-lead-list.md
- name: company-due-diligence
  slug: companydata-dk-company-due-diligence
  url: https://artifacts.apis.io/companydata-dk/skills/companydata-dk-company-due-diligence.md
- name: monitor-companies-with-webhooks
  slug: companydata-dk-monitor-companies-with-webhooks
  url: https://artifacts.apis.io/companydata-dk/skills/companydata-dk-monitor-companies-with-webhooks.md
slug: companydata-dk
tags:
- Company Data
- Business Registry
- CVR
- Denmark
- Credit Scoring
- Financial Statements
- Lead Generation
- MCP
- REST API
website: https://companydata.dk/
---
