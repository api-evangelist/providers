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
  - sandbox
  trial: false
  try_now: true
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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 68.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 88
  human_in_the_loop: 3
  name: Tarifflo Agentic Access
  operation_count: 151
  slug: tarifflo-inc-agentic-access
  summary_line: 151 operations · 88 acting · 3 human-in-the-loop
api_count: 2
apis:
- description: Hosted Tarifflo MCP connector that lets Claude and other MCP clients turn commercial documents into a draft customs entry for review and filing; the documented endpoint is https://app.tarifflo.com/mcp
  name: Tarifflo MCP Connector
  slug: tarifflo-mcp-connector
- baseURL: https://api.tarifflo.com/api/v2
  baseurl_source: declared
  description: The Audit API from Tarifflo, for audit.
  name: Tarifflo Audit API
  slug: tarifflo-inc-audit-api
- baseURL: https://api.tarifflo.com/api/v2
  baseurl_source: declared
  description: The Billing API from Tarifflo, for billing.
  name: Tarifflo Billing API
  slug: tarifflo-inc-billing-api
- baseURL: https://api.tarifflo.com/api/v2
  baseurl_source: declared
  description: The CBP documents API from Tarifflo, for cbp documents.
  name: Tarifflo CBP documents API
  slug: tarifflo-inc-cbp-documents-api
- baseURL: https://api.tarifflo.com/api/v2
  baseurl_source: declared
  description: The CBP queries API from Tarifflo, for cbp queries.
  name: Tarifflo CBP queries API
  slug: tarifflo-inc-cbp-queries-api
- baseURL: https://api.tarifflo.com/api/v2
  baseurl_source: declared
  description: The Chapter 99 API from Tarifflo, for chapter 99.
  name: Tarifflo Chapter 99 API
  slug: tarifflo-inc-chapter-99-api
- baseURL: https://api.tarifflo.com/api/v2
  baseurl_source: declared
  description: The Classification API from Tarifflo, for classification.
  name: Tarifflo Classification API
  slug: tarifflo-inc-classification-api
- baseURL: https://api.tarifflo.com/api/v2
  baseurl_source: declared
  description: The Client API from Tarifflo, for client.
  name: Tarifflo Client API
  slug: tarifflo-inc-client-api
- baseURL: https://api.tarifflo.com/api/v2
  baseurl_source: declared
  description: The Client keys API from Tarifflo, for client keys.
  name: Tarifflo Client keys API
  slug: tarifflo-inc-client-keys-api
- baseURL: https://api.tarifflo.com/api/v2
  baseurl_source: declared
  description: The Client requests API from Tarifflo, for client requests.
  name: Tarifflo Client requests API
  slug: tarifflo-inc-client-requests-api
- baseURL: https://api.tarifflo.com/api/v2
  baseurl_source: declared
  description: The Configuration API from Tarifflo, for configuration.
  name: Tarifflo Configuration API
  slug: tarifflo-inc-configuration-api
- baseURL: https://api.tarifflo.com/api/v2
  baseurl_source: declared
  description: The Entries API from Tarifflo, for entries.
  name: Tarifflo Entries API
  slug: tarifflo-inc-entries-api
- baseURL: https://api.tarifflo.com/api/v2
  baseurl_source: declared
  description: The Export control API from Tarifflo, for export control.
  name: Tarifflo Export control API
  slug: tarifflo-inc-export-control-api
- baseURL: https://api.tarifflo.com/api/v2
  baseurl_source: declared
  description: The Filing agent API from Tarifflo, for filing agent.
  name: Tarifflo Filing agent API
  slug: tarifflo-inc-filing-agent-api
- baseURL: https://api.tarifflo.com/api/v2
  baseurl_source: declared
  description: The Forms API from Tarifflo, for forms.
  name: Tarifflo Forms API
  slug: tarifflo-inc-forms-api
- baseURL: https://api.tarifflo.com/api/v2
  baseurl_source: declared
  description: The Jobs API from Tarifflo, for jobs.
  name: Tarifflo Jobs API
  slug: tarifflo-inc-jobs-api
- baseURL: https://api.tarifflo.com/api/v2
  baseurl_source: declared
  description: The Lists API from Tarifflo, for lists.
  name: Tarifflo Lists API
  slug: tarifflo-inc-lists-api
- baseURL: https://api.tarifflo.com/api/v2
  baseurl_source: declared
  description: The Origin API from Tarifflo, for origin.
  name: Tarifflo Origin API
  slug: tarifflo-inc-origin-api
- baseURL: https://api.tarifflo.com/api/v2
  baseurl_source: declared
  description: The Parties API from Tarifflo, for parties.
  name: Tarifflo Parties API
  slug: tarifflo-inc-parties-api
- baseURL: https://api.tarifflo.com/api/v2
  baseurl_source: declared
  description: The PGA API from Tarifflo, for pga.
  name: Tarifflo PGA API
  slug: tarifflo-inc-pga-api
- baseURL: https://api.tarifflo.com/api/v2
  baseurl_source: declared
  description: The Product catalogue API from Tarifflo, for product catalogue.
  name: Tarifflo Product catalogue API
  slug: tarifflo-inc-product-catalogue-api
- baseURL: https://api.tarifflo.com/api/v2
  baseurl_source: declared
  description: The Rate report API from Tarifflo, for rate report.
  name: Tarifflo Rate report API
  slug: tarifflo-inc-rate-report-api
- baseURL: https://api.tarifflo.com/api/v2
  baseurl_source: declared
  description: The Shipment tracking API from Tarifflo, for shipment tracking.
  name: Tarifflo Shipment tracking API
  slug: tarifflo-inc-shipment-tracking-api
- baseURL: https://api.tarifflo.com/api/v2
  baseurl_source: declared
  description: The Sorting API from Tarifflo, for sorting.
  name: Tarifflo Sorting API
  slug: tarifflo-inc-sorting-api
- baseURL: https://api.tarifflo.com/api/v2
  baseurl_source: declared
  description: The Supplier risk API from Tarifflo, for supplier risk.
  name: Tarifflo Supplier risk API
  slug: tarifflo-inc-supplier-risk-api
- baseURL: https://api.tarifflo.com/api/v2
  baseurl_source: declared
  description: The Supply chain API from Tarifflo, for supply chain.
  name: Tarifflo Supply chain API
  slug: tarifflo-inc-supply-chain-api
- baseURL: https://api.tarifflo.com/api/v2
  baseurl_source: declared
  description: The Tariff rates API from Tarifflo, for tariff rates.
  name: Tarifflo Tariff rates API
  slug: tarifflo-inc-tariff-rates-api
- baseURL: https://api.tarifflo.com/api/v2
  baseurl_source: declared
  description: The Uploads API from Tarifflo, for uploads.
  name: Tarifflo Uploads API
  slug: tarifflo-inc-uploads-api
- baseURL: https://api.tarifflo.com/api/v2
  baseurl_source: declared
  description: The Ecommerce API from Tarifflo, for ecommerce.
  name: Tarifflo Ecommerce API
  slug: tarifflo-inc-ecommerce-api
artifact_total: 51
asyncapis:
- description: ''
  name: Tarifflo Inc Webhooks
  slug: tarifflo-inc-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/tarifflo-inc/agentic-access/tarifflo-inc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tarifflo-inc-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/tarifflo-inc/rate-limits/tarifflo-inc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tarifflo-inc-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tarifflo-inc/plans/tarifflo-inc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tarifflo-inc-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tarifflo-inc/rules/tarifflo-inc-rules.yml
  title: ''
  type: Spectral
  url: rules/tarifflo-inc-rules.yml
- group: design
  href: https://artifacts.apis.io/tarifflo-inc/json-ld/tarifflo-inc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tarifflo-inc-context.jsonld
- group: design
  href: https://artifacts.apis.io/tarifflo-inc/vocabulary/tarifflo-inc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tarifflo-inc-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tarifflo-inc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tarifflo-inc/asyncapi/tarifflo-inc-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tarifflo-inc-webhooks.yml
- group: design
  href: https://artifacts.apis.io/tarifflo-inc/data-model/tarifflo-inc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tarifflo-inc-data-model.yml
- group: design
  href: https://artifacts.apis.io/tarifflo-inc/conventions/tarifflo-inc-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tarifflo-inc-conventions.yml
- group: design
  href: https://artifacts.apis.io/tarifflo-inc/conventions/tarifflo-inc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tarifflo-inc-conventions.yml
- group: start
  href: https://artifacts.apis.io/tarifflo-inc/sandbox/tarifflo-inc-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tarifflo-inc-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/tarifflo-inc/security/tarifflo-inc-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/tarifflo-inc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tarifflo-inc/scopes/tarifflo-inc-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tarifflo-inc-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.tarifflo.com/docs/v1
- group: design
  href: https://artifacts.apis.io/tarifflo-inc/lifecycle/tarifflo-inc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tarifflo-inc-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tarifflo-inc/errors/tarifflo-inc-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/tarifflo-inc-error-codes.yml
- group: design
  href: https://artifacts.apis.io/tarifflo-inc/errors/tarifflo-inc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tarifflo-inc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tarifflo-inc/conformance/tarifflo-inc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tarifflo-inc-conformance.yml
- group: other
  href: https://artifacts.apis.io/tarifflo-inc/overlays/tarifflo-inc-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tarifflo-inc-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/tarifflo-inc/mcp/tarifflo-inc-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/tarifflo-inc-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tarifflo-inc/mcp/tarifflo-inc-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tarifflo-inc-mcp.yml
- group: auth
  href: https://artifacts.apis.io/tarifflo-inc/well-known/tarifflo-inc-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tarifflo-inc-security.txt
- group: agent
  href: https://artifacts.apis.io/tarifflo-inc/well-known/tarifflo-inc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tarifflo-inc-well-known.yml
- group: other
  href: https://artifacts.apis.io/tarifflo-inc/hosts/tarifflo-inc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tarifflo-inc-hosts.yml
- group: build
  href: https://artifacts.apis.io/tarifflo-inc/integrations/tarifflo-inc-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tarifflo-inc-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tarifflo-inc/vendors/tarifflo-inc-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tarifflo-inc-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tarifflo-inc/authentication/tarifflo-inc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tarifflo-inc-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tarifflo-inc/security/tarifflo-inc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tarifflo-inc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tarifflo-inc/security/tarifflo-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tarifflo-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tarifflo.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.tarifflo.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.tarifflo.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.tarifflo.com/docs/v2
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tarifflo.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.tarifflo.com/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://www.tarifflo.com/auth/sign-up
- group: start
  title: ''
  type: Login
  url: https://www.tarifflo.com/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tarifflo.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tarifflo.com/privacy-policy
created: '2026-12-24'
description: 'Tarifflo (Tarifflo, Inc., backed by Y Combinator) is a US customs platform that audits import entries for overpaid duty and recovers refunds, classifies products under HTS, and prepares and transmits customs entries directly to CBP over native ABI under the importer''s own filer code. It offers "customs, as an API": a v2 REST API served from api.tarifflo.com authenticated with an X-API-Key header, signed webhooks for asynchronous jobs, e-mail document intake, and a hosted MCP connector that lets Claude and other MCP clients turn commercial documents into a full draft entry for review and filing.'
image: https://www.tarifflo.com/og-image.png
json_schemas:
- name: EntryInput
  property_count: 4
  slug: tarifflo-inc-entry-input
- name: __schema0
  property_count: 0
  slug: tarifflo-inc-schema0
- name: __schema1
  property_count: 0
  slug: tarifflo-inc-schema1
- name: __schema2
  property_count: 0
  slug: tarifflo-inc-schema2
- name: __schema3
  property_count: 0
  slug: tarifflo-inc-schema3
- name: TradeParty
  property_count: 34
  slug: tarifflo-inc-trade-party
jsonld:
- class_count: 73
  name: Tarifflo Inc Context
  property_count: 707
  slug: tarifflo-inc-context
layout: provider
mcp_servers:
- description: 'Tarifflo''s hosted remote MCP connector (MCP over Streamable HTTP) bringing HTS classification, landed duty rates with Chapter 99, PGA flags, supplier screening, CBP queries and entry preparation into '
  name: Tarifflo MCP Connector
  slug: tarifflo-mcp-connector
modified: '2026-12-24'
name: Tarifflo
nav: Providers
network: true
overview: 'Tarifflo publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Audit API, Billing API, CBP documents API, and 26 more. Tagged areas include Company, Customs, Tariffs, HTS Classification, and ABI Filing.


  The Tarifflo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Tarifflo''s developer surface includes sandbox, authentication, documentation, getting-started guide, API reference, pricing, support, and 33 more developer resources.'
plans:
- name: Tarifflo Plans Pricing
  plan_count: 4
  slug: tarifflo-inc-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 6
  name: Tarifflo Rate Limits
  slug: tarifflo-inc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Tarifflo API Rules
  rule_count: 50
  severity_counts:
    error: 36
    hint: 0
    info: 2
    warn: 12
  slug: tarifflo-inc-rules
scopes:
- name: Tarifflo Scopes
  scope_count: 11
  slug: tarifflo-inc-scopes
  summary_line: 11 scopes
score:
  band: exemplar
  composite: 68.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: 5.96
      facet: upsert
      mean: 7.06
      score: 66.7
      weight: 0.1
    base: 59.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.95
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 75.4
    developer_ergonomics: 52.9
    discoverability: 78.3
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 28
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 66.7
security:
- kind: authentication
  name: Tarifflo Authentication
  slug: tarifflo-inc-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Tarifflo Domain Security
  slug: tarifflo-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tarifflo Vulnerability Disclosure
  slug: tarifflo-inc-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: classify-product
  slug: tarifflo-inc-classify-product
  url: https://artifacts.apis.io/tarifflo-inc/skills/tarifflo-inc-classify-product.md
- name: duty-refund-audit
  slug: tarifflo-inc-duty-refund-audit
  url: https://artifacts.apis.io/tarifflo-inc/skills/tarifflo-inc-duty-refund-audit.md
- name: landed-duty-rate
  slug: tarifflo-inc-landed-duty-rate
  url: https://artifacts.apis.io/tarifflo-inc/skills/tarifflo-inc-landed-duty-rate.md
- name: prepare-customs-entry
  slug: tarifflo-inc-prepare-customs-entry
  url: https://artifacts.apis.io/tarifflo-inc/skills/tarifflo-inc-prepare-customs-entry.md
- name: screen-suppliers
  slug: tarifflo-inc-screen-suppliers
  url: https://artifacts.apis.io/tarifflo-inc/skills/tarifflo-inc-screen-suppliers.md
slug: tarifflo-inc
tags:
- Company
- Customs
- Tariffs
- HTS Classification
- ABI Filing
- Trade Compliance
- Logistics
- MCP
website: https://www.tarifflo.com
---
