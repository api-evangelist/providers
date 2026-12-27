---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Emitwise Agentic Access
  operation_count: 7
  slug: emitwise-agentic-access
  summary_line: 7 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.emitwise.com/v1
  baseurl_source: spec
  description: Physical or virtual locations whose emissions are tracked.
  name: Emitwise Facilities API
  slug: emitwise-facilities-api
- baseURL: https://api.emitwise.com/v1
  baseurl_source: spec
  description: Activity-data file uploads used to calculate emissions.
  name: Emitwise Files API
  slug: emitwise-files-api
- baseURL: https://api.emitwise.com/v1
  baseurl_source: spec
  description: Sustainability initiatives that group emissions data.
  name: Emitwise Projects API
  slug: emitwise-projects-api
- baseURL: https://api.emitwise.com/v1
  baseurl_source: spec
  description: Activity data schema definitions.
  name: Emitwise Schema API
  slug: emitwise-schema-api
- baseURL: https://api.emitwise.com/v1
  baseurl_source: spec
  description: Aggregated Scope 3 supplier emissions data.
  name: Emitwise Suppliers API
  slug: emitwise-suppliers-api
artifact_total: 18
collections:
- collection_type: open
  name: Emitwise API
  slug: open-emitwise-api
- collection_type: open
  name: Emitwise Facilities API
  slug: open-emitwise-facilities-api
- collection_type: open
  name: Emitwise Facilities Files API
  slug: open-emitwise-files-api
- collection_type: open
  name: Emitwise Facilities Projects API
  slug: open-emitwise-projects-api
- collection_type: open
  name: Emitwise Facilities Schema API
  slug: open-emitwise-schema-api
- collection_type: open
  name: Emitwise Facilities Suppliers API
  slug: open-emitwise-suppliers-api
common:
- group: agent
  href: https://artifacts.apis.io/emitwise/agentic-access/emitwise-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/emitwise-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/emitwise/security/emitwise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emitwise-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/emitwise/authentication/emitwise-authentication.yml
  title: ''
  type: Authentication
  url: authentication/emitwise-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://emitwise.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.emitwise.com/
- group: start
  title: ''
  type: APIPortal
  url: https://docs.emitwise.com/
- group: other
  title: ''
  type: Dashboard
  url: https://dash.emitwise.com/
- group: other
  title: ''
  type: PCFCalculator
  url: https://emitwise.com/pcf-calculator/
- group: other
  title: ''
  type: Solutions
  url: https://emitwise.com/solutions/procurewise-supply-chain-emissions/
- group: commercial
  title: ''
  type: Privacy
  url: https://emitwise.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://emitwise.com/terms/
- group: other
  title: ''
  type: CookiePolicy
  url: https://emitwise.com/cookie-policy/
- group: company
  title: ''
  type: Blog
  url: https://emitwise.com/home/feed/
- group: other
  title: ''
  type: ParentCompany
  url: https://www.greenprojecttech.com/
- group: operate
  title: ''
  type: Contact
  url: https://www.greenprojecttech.com/contact/get-in-touch
- group: build
  title: ''
  type: GitHub
  url: https://github.com/emitwise
- group: commercial
  href: https://artifacts.apis.io/emitwise/terms/emitwise-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/emitwise-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/emitwise/privacy/emitwise-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/emitwise-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/emitwise/eligibility/emitwise-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/emitwise-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/emitwise/data-license/emitwise-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/emitwise-data-license.yml
created: '2026-05-25'
description: Emitwise is a London-based carbon accounting and Scope 3 reporting platform that uses AI to help large enterprises measure, manage, and reduce their product carbon footprint (PCF) and supply-chain greenhouse-gas emissions. The platform ingests spend data, activity data, and supplier information, auto-classifies suppliers, and produces audit-ready emissions reporting aligned with the GHG Protocol (Scope 1, 2, and 3) and frameworks such as CDP and CSRD. The Emitwise developer API at api.emitwise.com exposes facilities, projects, activity-data files, schema metadata, and aggregated supplier emissions data so customers can integrate carbon accounting into procurement, ERP, and sustainability reporting systems. Access is granted per-customer through Emitwise CSMs; API keys are generated from the Company settings area of the dashboard. In July 2025, Emitwise was acquired by Green Project Technologies; the Emitwise platform and team are now part of Green Project's end-to-end decarbonization
  solutions, while the existing Emitwise developer portal and API endpoints remain live for customers.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/emitwise.png
json_schemas:
- name: Emitwise Facility
  property_count: 5
  slug: emitwise-facility
- name: Emitwise Supplier
  property_count: 6
  slug: emitwise-supplier
jsonld:
- class_count: 17
  name: Emitwise Context
  property_count: 1
  slug: emitwise-context
layout: provider
modified: '2026-05-25'
name: Emitwise
nav: Providers
network: true
overview: 'Emitwise publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Facilities API, Files API, Projects API, and 2 more. Tagged areas include Carbon Accounting, Greenhouse Gas, Scope 3, Supply Chain Emissions, and Product Carbon Footprint.


  The Emitwise catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Emitwise''s developer surface includes authentication, documentation, privacy policy, engineering blog, GitHub presence, and 15 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Emitwise — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: emitwise-jsonschema-spectral-rules
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.26
      facet: regulatory
      mean: 13.2
      score: 14.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.89
  coverage:
    artifact_dirs: 18
    catalog_earned: 52.3
    catalog_earned_first_party: 0.0
    catalog_gap: 62.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 9.8
    contract_quality: 65.1
    developer_ergonomics: 17.4
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 34.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 14.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/emitwise/emitwise-2026-06-20T180633.png
security:
- kind: authentication
  name: Emitwise Authentication
  slug: emitwise-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Emitwise Domain Security
  slug: emitwise-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: emitwise
tags:
- Carbon Accounting
- Greenhouse Gas
- Scope 3
- Supply Chain Emissions
- Product Carbon Footprint
- Sustainability
- ESG
- CDP
- CSRD
- GHG Protocol
- Climate
- Procurement
- Artificial Intelligence
website: https://emitwise.com/
---
