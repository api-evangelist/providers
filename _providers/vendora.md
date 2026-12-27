---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://external-api.vendora.io
  baseurl_source: declared
  description: Exports the complete data behind any table on a Vendora portal reporting dashboard for a chosen date range and filter set, returned as JSON, CSV or Excel. Requests are authenticated with a personal AP
  name: Vendora Reporting API
  slug: reporting-api
artifact_total: 10
common:
- group: auth
  href: https://artifacts.apis.io/vendora/well-known/vendora-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vendora-help-security.txt
- group: operate
  href: https://artifacts.apis.io/vendora/rate-limits/vendora-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vendora-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/vendora/rules/vendora-rules.yml
  title: ''
  type: Spectral
  url: rules/vendora-rules.yml
- group: design
  href: https://artifacts.apis.io/vendora/json-ld/vendora-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vendora-context.jsonld
- group: design
  href: https://artifacts.apis.io/vendora/vocabulary/vendora-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vendora-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vendora/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vendora/data-model/vendora-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vendora-data-model.yml
- group: design
  href: https://artifacts.apis.io/vendora/conventions/vendora-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vendora-conventions.yml
- group: auth
  href: https://artifacts.apis.io/vendora/authentication/vendora-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vendora-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.vendora.io/
- group: design
  href: https://artifacts.apis.io/vendora/lifecycle/vendora-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vendora-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vendora/errors/vendora-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/vendora-error-codes.yml
- group: design
  href: https://artifacts.apis.io/vendora/conformance/vendora-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vendora-conformance.yml
- group: other
  href: https://artifacts.apis.io/vendora/overlays/vendora-reporting-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/vendora-reporting-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/vendora/well-known/vendora-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vendora-app-security.txt
- group: agent
  href: https://artifacts.apis.io/vendora/well-known/vendora-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vendora-well-known.yml
- group: other
  href: https://artifacts.apis.io/vendora/hosts/vendora-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vendora-hosts.yml
- group: build
  href: https://artifacts.apis.io/vendora/integrations/vendora-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/vendora-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/vendora/vendors/vendora-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vendora-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.vendora.io/
- group: company
  title: ''
  type: Website
  url: https://www.vendora.io/
- group: start
  title: ''
  type: Portal
  url: https://portal.vendora.io/
- group: start
  title: ''
  type: Login
  url: https://portal.vendora.io/auth/sign-in
- group: start
  title: ''
  type: SignUp
  url: https://portal.vendora.io/auth/sign-up
- group: operate
  title: ''
  type: Support
  url: https://help.vendora.io/en/
- group: operate
  title: ''
  type: Contact
  url: https://www.vendora.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vendora.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vendora.io/privacy-policy
- group: commercial
  title: ''
  type: DataProcessingAgreement
  url: https://www.vendora.io/dpa
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getvendora
- group: other
  title: ''
  type: X
  url: https://x.com/getvendora
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCCQV88JowdNhLeQrc6bn2uw
- group: auth
  href: https://artifacts.apis.io/vendora/security/vendora-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vendora-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.vendora.io/privacy-policy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.vendora.io/dpa
created: '2026-12-24'
description: 'Vendora is all-in-one software for independent grocery stores and supermarkets: a point of sale with integrated payments, an online storefront and branded app, delivery app management that syncs prices and inventory across marketplaces, loyalty and CRM, inventory management, a kitchen display system, and reporting and analytics. Merchants run it from a web portal and mobile app, and can export complete reporting tables through a token-authenticated Reporting API. Backed by Y Combinator.'
image: https://framerusercontent.com/assets/kkJ5ppCn4pWHkdkfo9veY9UMhR4.jpg
json_schemas:
- name: PostV1ReportingDashboardsDashboardidTablesTableidRequest
  property_count: 1
  slug: vendora-post-v1-reporting-dashboards-dashboardid-tables-tableid-request
- name: PostV1ReportingDashboardsDashboardidTablesTableidResponse
  property_count: 2
  slug: vendora-post-v1-reporting-dashboards-dashboardid-tables-tableid-response
jsonld:
- class_count: 2
  name: Vendora Context
  property_count: 3
  slug: vendora-context
layout: provider
modified: '2026-12-24'
name: Vendora
nav: Providers
network: true
overview: 'Vendora is listed with 1 API on the [APIs.io](https://apis.io/) network: Reporting API. Tagged areas include Company, Point-of-Sale, Grocery, Retail, and E-Commerce.


  The Vendora catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vendora''s developer surface includes authentication, documentation, developer portal, signup flow, support, YouTube channel, and 29 more developer resources.'
plans:
- name: Vendora Plans Pricing
  plan_count: 0
  slug: vendora-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 1
  name: Vendora Rate Limits
  slug: vendora-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Vendora API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: vendora-rules
score:
  band: thin
  composite: 37.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.99
      facet: regulatory
      mean: 15.1
      score: 35.0
      weight: 0.15
    base: 34.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.72
  coverage:
    artifact_dirs: 25
    catalog_earned: 64.8
    catalog_earned_first_party: 8.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 36.6
    discoverability: 76.8
    operational_transparency: 42.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Vendora Authentication
  slug: vendora-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Vendora Domain Security
  slug: vendora-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: vendora-export-reporting-table
  slug: vendora-export-reporting-table
  url: https://artifacts.apis.io/vendora/skills/vendora-export-reporting-table.md
slug: vendora
tags:
- Company
- Point-of-Sale
- Grocery
- Retail
- E-Commerce
- Inventory
- Loyalty
- Reporting
website: https://www.vendora.io/
---
