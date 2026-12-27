---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: quarter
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Moody's Agentic Access
  operation_count: 23
  slug: moodys-corporation-agentic-access
  summary_line: 23 operations · 7 acting
api_count: 2
apis:
- description: Programmatic access to the Scenario Studio macroeconomic scenario platform, enabling automatic retrieval of custom scenarios generated against the Moody's Analytics Global Macroeconomic Model. Support
  name: Moody's Analytics Scenario Studio API
  slug: scenario-studio-api
- description: Retrieves forecasts of vehicle prices from AutoCycle models, integrating Moody's Analytics economic data and scenarios for automotive residual value forecasting.
  name: Moody's AutoCycle API
  slug: autocycle-api
- description: Retrieves expected consumer credit loss forecasts under baseline and stress scenarios. Combines customer data, economic data from Moody's Analytics, and consumer credit data for credit risk modeling a
  name: Moody's Expected Consumer Credit Loss (ECCL) API
  slug: eccl-api
- description: Programmatic interface to ImpairmentStudio for CECL impairment estimation. Supports importing input datasets, triggering analyses, polling job status, and downloading analysis outputs via the apic Pyt
  name: Moody's ImpairmentStudio API
  slug: impairmentstudio-api
- description: 'Access to Orbis, the Bureau van Dijk company information database covering hundreds of millions of public and private companies worldwide with ownership, financials, officers, beneficial owners, ESG, '
  name: Moody's Orbis (Bureau van Dijk) API
  slug: orbis-api
- description: Verifies businesses against authoritative primary-source government registers in real time, returning legal entity records, ultimate beneficial owners, registered documents, and AML / sanctions screen
  name: Moody's KYC API (Kompany / Maxsight Entity Verification)
  slug: kyc-api
- description: Customer lifecycle and KYC orchestration platform enabling onboarding, perpetual KYC, customer due diligence, and supplier risk workflows. Exposes a Custom Check Framework so integrators can plug addi
  name: Moody's Passfort Lifecycle API
  slug: passfort-api
- description: APIs for the RMS Intelligent Risk Platform covering catastrophe modeling, exposure management, and event response across natural perils (hurricane, earthquake, flood, severe convective storm, wildfire
  name: Moody's RMS Intelligent Risk Platform (IRP) API
  slug: rms-irp-api
- baseURL: https://ratings.moodys.com/
  baseurl_source: declared
  description: OAuth2 client-credentials token issuance and HMAC signing helpers
  name: Moody's Corporation Authentication API
  slug: moodys-corporation-authentication-api
- baseURL: https://ratings.moodys.com/
  baseurl_source: declared
  description: Operations for creating and managing collections of series requests
  name: Moody's Corporation Baskets API
  slug: moodys-corporation-baskets-api
- baseURL: https://ratings.moodys.com/
  baseurl_source: declared
  description: Discovery of available products, datasets, and entitlements
  name: Moody's Corporation Catalog API
  slug: moodys-corporation-catalog-api
- baseURL: https://ratings.moodys.com/
  baseurl_source: declared
  conformant_ops: 1
  description: Platform availability and version metadata
  name: Moody's Corporation Health API
  slug: moodys-corporation-health-api
- baseURL: https://ratings.moodys.com/
  baseurl_source: declared
  description: Asynchronous analysis-job submission, polling, and output retrieval
  name: Moody's Corporation Jobs API
  slug: moodys-corporation-jobs-api
- baseURL: https://ratings.moodys.com/
  baseurl_source: declared
  description: Operations for managing data generation orders from baskets
  name: Moody's Corporation Orders API
  slug: moodys-corporation-orders-api
- baseURL: https://ratings.moodys.com/
  baseurl_source: declared
  description: Operations for retrieving frequency, vintage, and file type metadata
  name: Moody's Corporation Reference API
  slug: moodys-corporation-reference-api
- baseURL: https://ratings.moodys.com/
  baseurl_source: declared
  description: Operations for searching available datasets and series
  name: Moody's Corporation Search API
  slug: moodys-corporation-search-api
- baseURL: https://ratings.moodys.com/
  baseurl_source: declared
  description: Operations for retrieving individual and multi-series time series data
  name: Moody's Corporation Series API
  slug: moodys-corporation-series-api
artifact_total: 50
collections:
- collection_type: open
  name: Moody's Analytics Developer Platform API
  slug: open-moodys-analytics-developer
- collection_type: open
  name: Moody's Analytics Developer Platform Authentication API
  slug: open-moodys-corporation-authentication-api
- collection_type: open
  name: Moody's Analytics Developer Platform Authentication Baskets API
  slug: open-moodys-corporation-baskets-api
- collection_type: open
  name: Moody's Analytics Developer Platform Authentication Catalog API
  slug: open-moodys-corporation-catalog-api
- collection_type: open
  name: Moody's Analytics Developer Platform Authentication Health API
  slug: open-moodys-corporation-health-api
- collection_type: open
  name: Moody's Analytics Developer Platform Authentication Jobs API
  slug: open-moodys-corporation-jobs-api
- collection_type: open
  name: Moody's Analytics Developer Platform Authentication Orders API
  slug: open-moodys-corporation-orders-api
- collection_type: open
  name: Moody's Analytics Developer Platform Authentication Reference API
  slug: open-moodys-corporation-reference-api
- collection_type: open
  name: Moody's Analytics Developer Platform Authentication Search API
  slug: open-moodys-corporation-search-api
- collection_type: open
  name: Moody's Analytics Developer Platform Authentication Series API
  slug: open-moodys-corporation-series-api
- collection_type: open
  name: Moody's Data Buffet API
  slug: open-moodys-data-buffet-api
common:
- group: other
  href: https://artifacts.apis.io/moodys-corporation/capabilities/moodys-corporation-capability-edges.yml
  title: Moody's Business Capability Map
  type: CapabilityMap
  url: capabilities/moodys-corporation-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/moodys-corporation/plans/moodys-corporation-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/moodys-corporation-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/moodys-corporation/rate-limits/moodys-corporation-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/moodys-corporation-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/moodys-corporation/finops/moodys-corporation-finops.yml
  title: ''
  type: FinOps
  url: finops/moodys-corporation-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.moodys.com/
- group: agent
  href: https://artifacts.apis.io/moodys-corporation/agentic-access/moodys-corporation-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/moodys-corporation-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/moodys-corporation/security/moodys-corporation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moodys-corporation-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/moodys-corporation/authentication/moodys-corporation-authentication.yml
  title: ''
  type: Authentication
  url: authentication/moodys-corporation-authentication.yml
- group: auth
  href: https://artifacts.apis.io/moodys-corporation/scopes/moodys-corporation-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/moodys-corporation-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://www.moodys.com/
- group: company
  title: ''
  type: Blog
  url: https://www.moodys.com/web/en/us/insights.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.moodys.com/web/en/us/about/legal/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.moodys.com/web/en/us/about/legal/privacy-policy.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/moodysanalytics
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.moodys.com/
- group: operate
  title: ''
  type: Contact
  url: https://www.moodys.com/web/en/us/about/contact.html
- group: other
  title: ''
  type: Insights
  url: https://www.moodys.com/web/en/us/insights/all.html
- group: company
  title: ''
  type: Investors
  url: https://ratings.moodys.com/
description: 'Moody''s Corporation (NYSE: MCO) is a global integrated risk-assessment firm operating through two segments: Moody''s Ratings (Moody''s Investors Service), which publishes credit ratings and assessment services on debt obligations, and Moody''s Analytics, which provides data, software, research, and APIs spanning economic data, credit risk, KYC/AML, ESG, climate, and catastrophe modeling. Moody''s Analytics products are exposed through multiple developer APIs and a portal at developer.moodys.com, with deeper API surfaces published at api.economy.com (Data Buffet, Scenario Studio, AutoCycle, ECCL) and through subsidiary brands including Bureau van Dijk (Orbis), RMS (catastrophe risk), Kompany / Passfort (KYC), and Four Twenty Seven (climate).'
examples:
- key_count: 8
  name: Moody's Cat Event Example
  slug: moodys-corporation-cat-event-example
- key_count: 12
  name: Moody's Credit Rating Example
  slug: moodys-corporation-credit-rating-example
- key_count: 13
  name: Moody's Entity Example
  slug: moodys-corporation-entity-example
- key_count: 9
  name: Moody's Time Series Example
  slug: moodys-corporation-time-series-example
- key_count: 2
  name: Moody's Token Example
  slug: moodys-corporation-token-example
finops:
- has_sources: false
  method: generated
  name: Moody's Finops
  primary_unit: ''
  service_category: ''
  slug: moodys-corporation-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/moodys-corporation.png
json_schemas:
- name: Moody's RMS Catastrophe Event
  property_count: 8
  slug: moodys-corporation-cat-event
- name: Moody's Credit Rating
  property_count: 15
  slug: moodys-corporation-credit-rating
- name: Moody's Orbis / KYC Entity
  property_count: 16
  slug: moodys-corporation-entity
- name: Moody's Analytics Time Series
  property_count: 11
  slug: moodys-corporation-time-series
json_structures:
- name: Moody's Credit Rating Structure
  property_count: 0
  slug: moodys-corporation-credit-rating-structure
- name: Moody's Entity Structure
  property_count: 0
  slug: moodys-corporation-entity-structure
- name: Moody's Time Series Structure
  property_count: 0
  slug: moodys-corporation-time-series-structure
jsonld:
- class_count: 34
  name: Moodys Corporation Context
  property_count: 0
  slug: moodys-corporation-context
layout: provider
modified: '2026-07-25'
name: Moody's
nav: Providers
network: true
overview: 'Moody''s publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Corporation Authentication API, Corporation Baskets API, Corporation Catalog API, and 14 more. Tagged areas include Analytics, Catastrophe Risk, Climate Risk, Compliance, and Credit Ratings.


  The Moody''s catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Moody''s'' developer surface includes authentication, developer portal, engineering blog, and 15 more developer resources.'
plans:
- name: Moody's Plans Pricing
  plan_count: 2
  slug: moodys-corporation-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Moody's Rate Limits
  slug: moodys-corporation-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Moody's — moodys analytics developer rules
  rule_count: 6
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 4
  slug: moodys-analytics-developer-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Moody's — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: moodys-corporation-jsonschema-spectral-rules
scopes:
- name: Moody's Scopes
  scope_count: 2
  slug: moodys-corporation-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: developing
  composite: 40.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.87
  coverage:
    artifact_dirs: 25
    catalog_earned: 51.5
    catalog_earned_first_party: 0.0
    catalog_gap: 63.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 13.6
    contract_quality: 65.7
    developer_ergonomics: 48.8
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 40.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/moodys-corporation/moodys-corporation-2026-08-17T081109.png
security:
- kind: authentication
  name: Moody's Authentication
  slug: moodys-corporation-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Moody's Domain Security
  slug: moodys-corporation-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: moodys-corporation
tags:
- Analytics
- Catastrophe Risk
- Climate Risk
- Compliance
- Credit Ratings
- Economic Data
- ESG
- Financial Data
- KYC
- Risk Management
- Fortune 1000
website: https://www.moodys.com/
---
