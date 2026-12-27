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
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 33.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Unravel Carbon Agentic Access
  operation_count: 13
  slug: unravel-carbon-agentic-access
  summary_line: 13 operations · 3 acting
api_count: 2
apis:
- baseURL: https://api.unravelcarbon.com/api/v1
  baseurl_source: declared
  description: Company administration exports for IT access reviews (active users, role assignments, permissions, and privileged account activity)
  name: Unravel Carbon Admin API
  slug: unravel-carbon-admin-api
- baseURL: https://api.unravelcarbon.com/api/v1
  baseurl_source: declared
  description: Raw emissions data retrieval, aggregated data, analytics, and bulk export capabilities
  name: Unravel Carbon Analytics & Reporting API
  slug: unravel-carbon-analytics-reporting-api
- baseURL: https://api.unravelcarbon.com/api/v1
  baseurl_source: declared
  description: Submit and ingest emissions data directly via API
  name: Unravel Carbon Data Ingestion API
  slug: unravel-carbon-data-ingestion-api
- baseURL: https://api.unravelcarbon.com/api/v1
  baseurl_source: declared
  description: Facilities, categories, and system configuration data
  name: Unravel Carbon Reference & Metadata API
  slug: unravel-carbon-reference-metadata-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/unravel-carbon/agentic-access/unravel-carbon-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/unravel-carbon-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/unravel-carbon/rate-limits/unravel-carbon-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/unravel-carbon-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/unravel-carbon/plans/unravel-carbon-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unravel-carbon-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/unravel-carbon/rules/unravel-carbon-rules.yml
  title: ''
  type: Spectral
  url: rules/unravel-carbon-rules.yml
- group: design
  href: https://artifacts.apis.io/unravel-carbon/json-ld/unravel-carbon-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/unravel-carbon-context.jsonld
- group: design
  href: https://artifacts.apis.io/unravel-carbon/vocabulary/unravel-carbon-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/unravel-carbon-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/unravel-carbon/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/unravel-carbon/data-model/unravel-carbon-data-model.yml
  title: ''
  type: DataModel
  url: data-model/unravel-carbon-data-model.yml
- group: design
  href: https://artifacts.apis.io/unravel-carbon/conventions/unravel-carbon-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/unravel-carbon-conventions.yml
- group: design
  href: https://artifacts.apis.io/unravel-carbon/conventions/unravel-carbon-conventions.yml
  title: ''
  type: Conventions
  url: conventions/unravel-carbon-conventions.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.unravelcarbon.com/
- group: design
  href: https://artifacts.apis.io/unravel-carbon/lifecycle/unravel-carbon-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/unravel-carbon-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/unravel-carbon/errors/unravel-carbon-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/unravel-carbon-problem-types.yml
- group: design
  href: https://artifacts.apis.io/unravel-carbon/conformance/unravel-carbon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unravel-carbon-conformance.yml
- group: other
  href: https://artifacts.apis.io/unravel-carbon/overlays/unravel-carbon-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/unravel-carbon-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/unravel-carbon/hosts/unravel-carbon-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/unravel-carbon-hosts.yml
- group: build
  href: https://artifacts.apis.io/unravel-carbon/integrations/unravel-carbon-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/unravel-carbon-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/unravel-carbon/vendors/unravel-carbon-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/unravel-carbon-vendors.yml
- group: auth
  href: https://artifacts.apis.io/unravel-carbon/authentication/unravel-carbon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unravel-carbon-authentication.yml
- group: auth
  href: https://artifacts.apis.io/unravel-carbon/security/unravel-carbon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unravel-carbon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.unravelcarbon.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.unravelcarbon.com/api/redoc
- group: docs
  title: ''
  type: Documentation
  url: https://docs.unravelcarbon.com/api/redoc
- group: company
  title: ''
  type: Blog
  url: https://www.unravelcarbon.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.unravelcarbon.com/press
- group: commercial
  title: ''
  type: Pricing
  url: https://www.unravelcarbon.com/plans
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.unravelcarbon.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.unravelcarbon.com/terms-of-use
- group: start
  title: ''
  type: Login
  url: https://app.unravelcarbon.com/login
- group: operate
  title: ''
  type: Support
  url: https://www.unravelcarbon.com/contact
- group: company
  title: ''
  type: Partners
  url: https://www.unravelcarbon.com/partners
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/UnravelCarbon
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/unravelcarbon
- group: other
  title: ''
  type: Subprocessors
  url: https://www.unravelcarbon.com/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.unravelcarbon.com/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://www.unravelcarbon.com/privacy
created: '2026-12-24'
description: Unravel Carbon is a Singapore-headquartered, Y Combinator-backed AI platform for business sustainability and carbon accounting. It measures organizational Scope 1, 2 and 3 emissions across the GHG Protocol categories, product carbon footprints, and ESG and ISSB disclosures, with AI agents for data collection, transformation, gap analysis and emissions review. Its Public API gives enterprise customers Bearer-key access to raw and aggregated emissions data, update tracking, facility and category metadata, CSV/JSON exports, direct ingestion of electricity, fuel and purchased-goods data, and admin exports for IT access reviews.
image: https://cdn.prod.website-files.com/6533d795f73c37686196a031/659e1cb2e1ed300c1cca760c_Webflow%20Thumbnail.webp
json_schemas:
- name: CSVExportResponse
  property_count: 4
  slug: unravel-carbon-csvexport-response
- name: DataAggregationRequest
  property_count: 15
  slug: unravel-carbon-data-aggregation-request
- name: DataAggregationResponse
  property_count: 5
  slug: unravel-carbon-data-aggregation-response
- name: ElectricityIngestResponse
  property_count: 3
  slug: unravel-carbon-electricity-ingest-response
- name: PurchaseGoodsAndServicesIngestResponse
  property_count: 3
  slug: unravel-carbon-purchase-goods-and-services-ingest-response
- name: Scope1FuelIngestResponse
  property_count: 3
  slug: unravel-carbon-scope1-fuel-ingest-response
jsonld:
- class_count: 35
  name: Unravel Carbon Context
  property_count: 123
  slug: unravel-carbon-context
layout: provider
modified: '2026-12-24'
name: Unravel Carbon
nav: Providers
network: true
overview: 'Unravel Carbon publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Admin API, Analytics & Reporting API, Data Ingestion API, and 1 more. Tagged areas include Company, Carbon Accounting, Sustainability, ESG, and Emissions.


  The Unravel Carbon catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Unravel Carbon''s developer surface includes authentication, API reference, documentation, engineering blog, pricing, support, and 30 more developer resources.'
plans:
- name: Unravel Carbon Plans Pricing
  plan_count: 3
  slug: unravel-carbon-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 2
  name: Unravel Carbon Rate Limits
  slug: unravel-carbon-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Unravel Carbon API Rules
  rule_count: 57
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 5
  slug: unravel-carbon-rules
score:
  band: developing
  composite: 53.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.29
  coverage:
    artifact_dirs: 26
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 77.8
    developer_ergonomics: 36.6
    discoverability: 67.9
    operational_transparency: 38.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Unravel Carbon Authentication
  slug: unravel-carbon-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Unravel Carbon Domain Security
  slug: unravel-carbon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: unravel-carbon-access-review-export
  slug: unravel-carbon-access-review-export
  url: https://artifacts.apis.io/unravel-carbon/skills/unravel-carbon-access-review-export.md
- name: unravel-carbon-export-aggregated-emissions
  slug: unravel-carbon-export-aggregated-emissions
  url: https://artifacts.apis.io/unravel-carbon/skills/unravel-carbon-export-aggregated-emissions.md
- name: unravel-carbon-ingest-consumption-data
  slug: unravel-carbon-ingest-consumption-data
  url: https://artifacts.apis.io/unravel-carbon/skills/unravel-carbon-ingest-consumption-data.md
- name: unravel-carbon-sync-emissions-data
  slug: unravel-carbon-sync-emissions-data
  url: https://artifacts.apis.io/unravel-carbon/skills/unravel-carbon-sync-emissions-data.md
slug: unravel-carbon
tags:
- Company
- Carbon Accounting
- Sustainability
- ESG
- Emissions
- Climate
- Analytics
- Artificial Intelligence
website: https://www.unravelcarbon.com/
---
