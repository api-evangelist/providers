---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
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
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: false
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 78
  human_in_the_loop: 0
  name: API Acre Agentic Access
  operation_count: 86
  slug: apiacre-com-agentic-access
  summary_line: 86 operations · 78 acting
api_count: 1
apis:
- baseURL: https://apiacre.com
  baseurl_source: declared
  description: The advertising API from API Acre — operations for advertising, served from apiacre.com.
  name: API Acre Advertising API
  slug: apiacre-com-advertising-api
- baseURL: https://apiacre.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Catalog API from API Acre — operations for catalog, served from apiacre.com.
  name: API Acre Catalog API
  slug: apiacre-com-catalog-api
- baseURL: https://apiacre.com
  baseurl_source: declared
  description: The commerce API from API Acre — operations for commerce, served from apiacre.com.
  name: API Acre Commerce API
  slug: apiacre-com-commerce-api
- baseURL: https://apiacre.com
  baseurl_source: declared
  description: The crypto API from API Acre — operations for crypto, served from apiacre.com.
  name: API Acre Crypto API
  slug: apiacre-com-crypto-api
- baseURL: https://apiacre.com
  baseurl_source: declared
  description: The data API from API Acre — operations for data, served from apiacre.com.
  name: API Acre Data API
  slug: apiacre-com-data-api
- baseURL: https://apiacre.com
  baseurl_source: declared
  description: The developer API from API Acre — operations for developer, served from apiacre.com.
  name: API Acre Developer API
  slug: apiacre-com-developer-api
- baseURL: https://apiacre.com
  baseurl_source: declared
  conformant_ops: 0
  description: The discovery API from API Acre — operations for discovery, served from apiacre.com.
  name: API Acre Discovery API
  slug: apiacre-com-discovery-api
- baseURL: https://apiacre.com
  baseurl_source: declared
  description: The document API from API Acre — operations for document, served from apiacre.com.
  name: API Acre Document API
  slug: apiacre-com-document-api
- baseURL: https://apiacre.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Health API from API Acre — operations for health, served from apiacre.com.
  name: API Acre Health API
  slug: apiacre-com-health-api
- baseURL: https://apiacre.com
  baseurl_source: declared
  description: The Llms.txt API from API Acre — operations for llms.txt, served from apiacre.com.
  name: API Acre Llms.txt API
  slug: apiacre-com-llms-txt-api
- baseURL: https://apiacre.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Pixel Acre API from API Acre — operations for pixel acre, served from apiacre.com.
  name: API Acre Pixel Acre API
  slug: apiacre-com-pixel-acre-api
- baseURL: https://apiacre.com
  baseurl_source: declared
  description: The research API from API Acre — operations for research, served from apiacre.com.
  name: API Acre Research API
  slug: apiacre-com-research-api
- baseURL: https://apiacre.com
  baseurl_source: declared
  description: The web API from API Acre — operations for web, served from apiacre.com.
  name: API Acre Web API
  slug: apiacre-com-web-api
- baseURL: https://apiacre.com
  baseurl_source: declared
  conformant_ops: 0
  description: The .well Known API from API Acre — operations for .well known, served from apiacre.com.
  name: API Acre .well Known API
  slug: apiacre-com-well-known-api
artifact_total: 48
common:
- group: other
  href: https://artifacts.apis.io/apiacre-com/capabilities/apiacre-com-capability-edges.yml
  title: API Acre Business Capability Map
  type: CapabilityMap
  url: capabilities/apiacre-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/apiacre-com/plans/apiacre-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apiacre-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/apiacre-com/conventions/apiacre-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/apiacre-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/apiacre-com/conventions/apiacre-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/apiacre-com-conventions.yml
- group: build
  href: https://artifacts.apis.io/apiacre-com/mcp/apiacre-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/apiacre-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/apiacre-com/mcp/apiacre-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/apiacre-com-mcp.yml
- group: build
  href: https://artifacts.apis.io/apiacre-com/integrations/apiacre-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/apiacre-com-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/apiacre-com/agentic-access/apiacre-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apiacre-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/apiacre-com/rules/apiacre-com-rules.yml
  title: ''
  type: Spectral
  url: rules/apiacre-com-rules.yml
- group: design
  href: https://artifacts.apis.io/apiacre-com/json-ld/apiacre-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apiacre-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/apiacre-com/vocabulary/apiacre-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/apiacre-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/apiacre-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/apiacre-com/data-model/apiacre-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apiacre-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/apiacre-com/errors/apiacre-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/apiacre-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/apiacre-com/conformance/apiacre-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apiacre-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/apiacre-com/llms/apiacre-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apiacre-com-llms.txt
- group: other
  href: https://artifacts.apis.io/apiacre-com/a2a/apiacre-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/apiacre-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/apiacre-com/well-known/apiacre-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apiacre-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/apiacre-com/hosts/apiacre-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apiacre-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/apiacre-com/vendors/apiacre-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apiacre-com-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://apiacre.com/docs
- group: auth
  href: https://artifacts.apis.io/apiacre-com/security/apiacre-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apiacre-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://apiacre.com/
- group: docs
  title: ''
  type: Documentation
  url: https://apiacre.com/buyers
- group: commercial
  title: ''
  type: Pricing
  url: https://apiacre.com/pricing
- group: commercial
  title: ''
  type: Pricing
  url: https://apiacre.com/catalog
- group: start
  title: ''
  type: GettingStarted
  url: https://apiacre.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/APIAcre/apiacre
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/apiacre/apiacre
coverage:
  checked: '2026-12-02'
  detail: Provider offers only pay-per-call services without a traditional software API.
  evidence:
  - status: 200
    url: https://apiacre.com/
  reason: not-a-software-company
  state: none
created: '2026-10-30'
description: API Acre provides an account‑free marketplace of pay‑per‑call HTTP APIs designed for agents. It offers a wide range of services including document extraction, structured data conversion, web research, and public‑source evidence. All APIs are publicly documented via OpenAPI and APIs.json, and usage is billed per successful request in USDC through the x402 protocol, with a remote MCP server handling the catalog and payments.
image: https://apiacre.com/static/base/app-icon.png
json_schemas:
- name: BaseEventLogsInput
  property_count: 5
  slug: apiacre-com-base-event-logs-input
- name: BusinessDueDiligenceInput
  property_count: 3
  slug: apiacre-com-business-due-diligence-input
- name: CodeChangeReviewInput
  property_count: 4
  slug: apiacre-com-code-change-review-input
- name: DependencyAuditInput
  property_count: 2
  slug: apiacre-com-dependency-audit-input
- name: DiffInput
  property_count: 3
  slug: apiacre-com-diff-input
- name: DocumentInput
  property_count: 2
  slug: apiacre-com-document-input
- name: EcbFxReferenceInput
  property_count: 4
  slug: apiacre-com-ecb-fx-reference-input
- name: EmailAuthInput
  property_count: 2
  slug: apiacre-com-email-auth-input
- name: ExtractInput
  property_count: 2
  slug: apiacre-com-extract-input
- name: FederalRegisterSearchInput
  property_count: 6
  slug: apiacre-com-federal-register-search-input
- name: LinksInput
  property_count: 5
  slug: apiacre-com-links-input
- name: OpenApiTestGenerateInput
  property_count: 8
  slug: apiacre-com-open-api-test-generate-input
- name: PixelClaimInput
  property_count: 3
  slug: apiacre-com-pixel-claim-input
- name: PixelReservationRequest
  property_count: 3
  slug: apiacre-com-pixel-reservation-request
- name: PixelStatusInput
  property_count: 1
  slug: apiacre-com-pixel-status-input
- name: ProductPriceInput
  property_count: 3
  slug: apiacre-com-product-price-input
- name: RecommendationRequest
  property_count: 5
  slug: apiacre-com-recommendation-request
- name: RedactInput
  property_count: 2
  slug: apiacre-com-redact-input
- name: SecCompanyEvidenceInput
  property_count: 10
  slug: apiacre-com-sec-company-evidence-input
- name: ServiceResponse
  property_count: 5
  slug: apiacre-com-service-response
- name: SqlChangeReviewInput
  property_count: 2
  slug: apiacre-com-sql-change-review-input
- name: UrlInput
  property_count: 1
  slug: apiacre-com-url-input
- name: UsContractSearchInput
  property_count: 6
  slug: apiacre-com-us-contract-search-input
- name: UsWeatherForecastInput
  property_count: 10
  slug: apiacre-com-us-weather-forecast-input
- name: X402PreflightInput
  property_count: 5
  slug: apiacre-com-x402-preflight-input
jsonld:
- class_count: 77
  name: Apiacre Com Context
  property_count: 184
  slug: apiacre-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at apiacre.com; 75 tools listed.
  name: API Acre MCP server
  slug: api-acre-mcp-server
modified: '2026-12-02'
name: API Acre
nav: Providers
network: true
overview: 'API Acre publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Advertising API, Catalog API, Commerce API, and 11 more. Tagged areas include Company, Payments, Blockchain, Web3, and API Marketplace.


  The API Acre catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  API Acre''s developer surface includes API reference, documentation, pricing, getting-started guide, and 25 more developer resources.'
plans:
- name: API Acre Plans Pricing
  plan_count: 11
  slug: apiacre-com-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: API Acre Rate Limits
  slug: apiacre-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: API Acre API Rules
  rule_count: 61
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 11
  slug: apiacre-com-rules
score:
  band: developing
  composite: 42.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.83
      facet: regulatory
      mean: 19.5
      score: 7.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.21
  coverage:
    artifact_dirs: 35
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 74.7
    developer_ergonomics: 34.2
    discoverability: 91.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apiacre-com/apiacre-com-2026-11-03T120933.png
security:
- kind: authentication
  name: API Acre Authentication
  slug: apiacre-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: API Acre Domain Security
  slug: apiacre-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: api-acre
  slug: apiacre-com-api-acre
  url: https://artifacts.apis.io/apiacre-com/skills/apiacre-com-api-acre.md
slug: apiacre-com
tags:
- Company
- Payments
- Blockchain
- Web3
- API Marketplace
- USDC
website: https://apiacre.com/
---
