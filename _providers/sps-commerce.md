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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: SPS Commerce Agentic Access
  operation_count: 6
  slug: sps-commerce-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 2
apis:
- baseURL: https://api.spscommerce.com/submissions
  baseurl_source: declared
  description: 'The Trading Partner Submission API allows Community Buying Organizations to automate the submission of new vendors to their Community program with SPS Commerce (create trading-partner leads, list and '
  name: SPS Commerce Trading Partner Submission API
  phrasing_intents:
  - id: create_lead_v1_trading_partners_post
    intent: Submit a supplier for onboarding
    question: How do I submit a new supplier to SPS Commerce for onboarding?
  - id: get_forms_v1_forms_get
    intent: List available supplier submission forms
    question: Which supplier submission forms are available to my organization?
  - id: get_form_v1_forms__id__get
    intent: Get one supplier submission form
    question: What does a specific supplier submission form contain?
  phrasing_ops: 3
  slug: sps-commerce-trading-partner-submission-api
- baseURL: https://api.spscommerce.com
  baseurl_source: declared
  description: Inventory API for listing and reading items by SPS item ID and creating inventory imports. Its OpenAPI is published on the SPS Dev Center CDN, but the Dev Center service catalog marks the service inac
  name: SPS Commerce Inventory API
  phrasing_intents:
  - id: v1-items-get
    intent: List inventory items across partners
    question: What inventory items do my supplier partners share?
  - id: v1-items-get-by-id
    intent: Get an inventory item by SPS item ID
    question: How do I look up one item's inventory by its SPS item ID?
  phrasing_ops: 2
  slug: sps-commerce-inventory-api
- description: Transaction API (v5) for creating, filtering, getting and deleting EDI/XML transaction files and viewing interaction history across the SPS retail network. Documented in Dev Center; no machine-readabl
  name: SPS Commerce Transaction API
  slug: sps-commerce-transaction-api
- description: Shipping Doc API for retrieving shipping label and packing slip schemas and samples, and rendering labels (PDF/ZPL) and packing slips individually or in batches. Documented in Dev Center; no machine-r
  name: SPS Commerce Shipping Doc API
  slug: sps-commerce-shipping-doc-api
- baseURL: https://integration.api.spscommerce.com
  baseurl_source: contract
  description: The Import API from SPS Commerce — 1 operation(s) for import.
  name: SPS Commerce Import API
  phrasing_intents:
  - id: v1-imports-create
    intent: Import inventory from ItemRegistry
    question: How do I import inventory items from ItemRegistry documents?
  phrasing_ops: 1
  slug: sps-commerce-import-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/sps-commerce/mcp/sps-commerce-mcp-server.yml
  title: SPS Commerce MCP Server
  type: MCPServer
  url: mcp/sps-commerce-mcp-server.yml
- group: other
  href: https://artifacts.apis.io/sps-commerce/a2a/sps-commerce-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sps-commerce-a2a.yml
- group: auth
  href: https://artifacts.apis.io/sps-commerce/well-known/sps-commerce-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sps-commerce-status-security.txt
- group: build
  href: https://artifacts.apis.io/sps-commerce/integrations/sps-commerce-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/sps-commerce-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sps-commerce/capabilities/sps-commerce-capability-edges.yml
  title: SPS Commerce Business Capability Map
  type: CapabilityMap
  url: capabilities/sps-commerce-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sps-commerce/agentic-access/sps-commerce-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sps-commerce-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/sps-commerce/rate-limits/sps-commerce-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sps-commerce-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/sps-commerce/rules/sps-commerce-rules.yml
  title: ''
  type: Spectral
  url: rules/sps-commerce-rules.yml
- group: design
  href: https://artifacts.apis.io/sps-commerce/json-ld/sps-commerce-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sps-commerce-context.jsonld
- group: design
  href: https://artifacts.apis.io/sps-commerce/vocabulary/sps-commerce-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sps-commerce-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sps-commerce/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sps-commerce/data-model/sps-commerce-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sps-commerce-data-model.yml
- group: design
  href: https://artifacts.apis.io/sps-commerce/conventions/sps-commerce-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sps-commerce-conventions.yml
- group: start
  href: https://artifacts.apis.io/sps-commerce/sandbox/sps-commerce-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sps-commerce-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.spscommerce.com/
- group: operate
  href: https://artifacts.apis.io/sps-commerce/lifecycle/sps-commerce-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/sps-commerce-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sps-commerce/lifecycle/sps-commerce-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sps-commerce-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sps-commerce/errors/sps-commerce-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sps-commerce-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sps-commerce/conformance/sps-commerce-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sps-commerce-conformance.yml
- group: other
  href: https://artifacts.apis.io/sps-commerce/overlays/sps-commerce-inventory-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sps-commerce-inventory-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sps-commerce/llms/sps-commerce-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sps-commerce-llms.txt
- group: agent
  href: https://artifacts.apis.io/sps-commerce/well-known/sps-commerce-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sps-commerce-well-known.yml
- group: other
  href: https://artifacts.apis.io/sps-commerce/hosts/sps-commerce-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sps-commerce-hosts.yml
- group: other
  href: https://artifacts.apis.io/sps-commerce/vendors/sps-commerce-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sps-commerce-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.spscommerce.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.spscommerce.com/press/
- group: auth
  href: https://artifacts.apis.io/sps-commerce/authentication/sps-commerce-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sps-commerce-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sps-commerce/security/sps-commerce-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sps-commerce-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sps-commerce/security/sps-commerce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sps-commerce-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.spscommerce.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developercenter.spscommerce.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developercenter.spscommerce.com/#/docs/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://www.spscommerce.com/partners/developers/dev-center/
- group: start
  title: ''
  type: SignUp
  url: https://developercenter.spscommerce.com/#/signup
- group: start
  title: ''
  type: Login
  url: https://www.spscommerce.com/login/
- group: operate
  title: ''
  type: Support
  url: https://www.spscommerce.com/customer-support/support/
- group: company
  title: ''
  type: Blog
  url: https://www.spscommerce.com/community/articles/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SPSCommerce
- group: docs
  title: ''
  type: APIStyleGuide
  url: https://spscommerce.github.io/sps-api-standards/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.spscommerce.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spscommerce.com/about/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spscommerce.com/about/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sps-commerce/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/SPSCommerce
- group: commercial
  href: https://artifacts.apis.io/sps-commerce/terms/sps-commerce-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sps-commerce-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sps-commerce/privacy/sps-commerce-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sps-commerce-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sps-commerce/eligibility/sps-commerce-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sps-commerce-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sps-commerce/ai-preferences/sps-commerce-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sps-commerce-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sps-commerce/data-license/sps-commerce-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sps-commerce-data-license.yml
created: '2026-10-09'
description: SPS Commerce (Minneapolis, MN) is a retail supply-chain network and cloud services company offering EDI, sales and item data solutions that connect suppliers, retailers, distributors, 3PLs and logistics providers across 300,000+ trading relationships. Its Dev Center (developercenter.spscommerce.com) exposes OAuth-secured API services such as the Transaction API, Shipping Doc API and Trading Partner Submission API, plus MCP documentation, and the company publishes its open SPS API Standards and Spectral ruleset on GitHub.
image: https://www.spscommerce.com/wp-content/uploads/2019/03/sps_logo_only.png
json_schemas:
- name: inline_response_200
  property_count: 2
  slug: sps-commerce-inline-response-200
- name: InventoryImportRequest
  property_count: 2
  slug: sps-commerce-inventory-import-request
- name: SubmissionFormOutput
  property_count: 29
  slug: sps-commerce-submission-form-output
- name: SubmissionFormsResponse
  property_count: 2
  slug: sps-commerce-submission-forms-response
- name: TradingPartnerInput
  property_count: 34
  slug: sps-commerce-trading-partner-input
- name: TradingPartnerResponse
  property_count: 2
  slug: sps-commerce-trading-partner-response
jsonld:
- class_count: 25
  name: Sps Commerce Context
  property_count: 172
  slug: sps-commerce-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.spscommerce.com over HTTP.
  name: SPS Commerce MCP Server
  slug: sps-commerce-mcp-server
modified: '2026-10-09'
name: SPS Commerce
nav: Providers
network: true
overview: 'SPS Commerce publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Trading Partner Submission API, Inventory API, Import API, and 2 more. Tagged areas include Company, EDI, Retail, Supply Chain, and Commerce.


  The SPS Commerce catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SPS Commerce''s developer surface includes sandbox, authentication, getting-started guide, documentation, signup flow, support, engineering blog, and 42 more developer resources.'
plans:
- name: SPS Commerce Plans Pricing
  plan_count: 0
  slug: sps-commerce-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 1
  name: SPS Commerce Rate Limits
  slug: sps-commerce-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: SPS Commerce API Rules
  rule_count: 55
  severity_counts:
    error: 51
    hint: 0
    info: 3
    warn: 1
  slug: sps-commerce-rules
score:
  band: strong
  composite: 57.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.96
  coverage:
    artifact_dirs: 43
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 44.7
    contract_governance: 35.6
    contract_quality: 76.4
    developer_ergonomics: 36.6
    discoverability: 86.7
    operational_transparency: 54.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 33.3
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sps-commerce/sps-commerce-2026-10-11T130252.png
security:
- kind: authentication
  name: SPS Commerce Authentication
  slug: sps-commerce-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: SPS Commerce Domain Security
  slug: sps-commerce-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: trust-center
  name: SPS Commerce Trust Center
  slug: sps-commerce-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018
skill_count: 2
skills:
- name: sps-commerce-community-vendor-submission
  slug: sps-commerce-community-vendor-submission
  url: https://artifacts.apis.io/sps-commerce/skills/sps-commerce-community-vendor-submission.md
- name: sps-commerce-inventory-lookup
  slug: sps-commerce-inventory-lookup
  url: https://artifacts.apis.io/sps-commerce/skills/sps-commerce-inventory-lookup.md
slug: sps-commerce
tags:
- Company
- EDI
- Retail
- Supply Chain
- Commerce
- Trading Partners
- API Standards
website: https://www.spscommerce.com/
---
