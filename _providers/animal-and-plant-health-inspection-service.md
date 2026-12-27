---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: The APHIS Public Search Tool provides public access to search APHIS program data, permits, and regulatory information related to animal and plant health programs.
  name: APHIS Public Search Tool
  slug: aphis-public-search-api
- description: APHIS eFile is the web-based permitting system for submitting animal and plant health import/export permit applications, tracking application status, applying for renewals and amendments, and receivin
  name: APHIS eFile Permitting System
  slug: aphis-efile-api
- description: The Agricultural Commodity Import Requirements (ACIR) system provides searchable access to APHIS import requirements for agricultural commodities, including plants, plant products, animals, and animal
  name: Agricultural Commodity Import Requirements (ACIR)
  slug: aphis-acir-api
- description: The APHIS and AMS Geospatial Hub is the public geospatial surface of USDA Marketing and Regulatory Programs (MRP), the umbrella covering APHIS and AMS. Behind the landing page sits a genuinely machine
  name: APHIS and AMS Geospatial Hub
  slug: aphis-geospatial-hub
artifact_total: 10
common:
- group: auth
  href: https://artifacts.apis.io/animal-and-plant-health-inspection-service/security/animal-and-plant-health-inspection-service-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/animal-and-plant-health-inspection-service-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/usda-aphis
- group: company
  title: APHIS Website
  type: Website
  url: https://www.aphis.usda.gov/
- group: start
  title: APHIS eFile Permitting Portal
  type: Portal
  url: https://www.aphis.usda.gov/efile
- group: start
  title: APHIS eFile Application
  type: Portal
  url: https://efile.aphis.usda.gov/s/
- group: start
  title: Agricultural Commodity Import Requirements
  type: Portal
  url: https://acir.aphis.usda.gov/s/
- group: start
  title: APHIS Public Search Tool
  type: Portal
  url: https://aphis.my.site.com/PublicSearchTool/s/
- group: start
  title: APHIS Geospatial Hub
  type: GISPortal
  url: https://www.aphis.usda.gov/aphis-ams-geospatial-hub
- group: other
  title: APHIS Data Visualization Tools
  type: DataVisualization
  url: https://www.aphis.usda.gov/data-visualization-tools
- group: other
  title: APHIS Wildlife Services Program Data Reports
  type: Reports
  url: https://www.aphis.usda.gov/wildlife-services/publications/pdr
- group: other
  title: FOIA Requests
  type: FOIA
  url: https://www.aphis.usda.gov/freedom-information-act
- group: commercial
  title: USDA Privacy Policy
  type: PrivacyPolicy
  url: https://www.usda.gov/privacy-policy
- group: other
  title: USDA Datasets on Data.gov
  type: OpenData
  url: https://catalog.data.gov/organization/usda
- group: operate
  title: Contact APHIS
  type: Support
  url: https://www.aphis.usda.gov/contact-us
- group: operate
  title: APHIS Help Portal
  type: HelpCenter
  url: https://help.aphis.usda.gov
- group: docs
  title: APHIS eFile Documentation
  type: Documentation
  url: https://www.aphis.usda.gov/efile
- group: start
  title: APHIS eFile Training and First-Time User Guides
  type: GettingStarted
  url: https://www.aphis.usda.gov/efile/training
- group: start
  title: USDA eAuthentication Registration
  type: SignUp
  url: https://www.eauth.usda.gov/eauth/b/usda/registration
- group: start
  title: USDA eAuthentication
  type: Login
  url: https://www.eauth.usda.gov/home
- group: commercial
  title: MRP Map and Data Disclaimer
  type: TermsOfService
  url: https://www.aphis.usda.gov/map-data-disclaimer
- group: agent
  href: https://artifacts.apis.io/animal-and-plant-health-inspection-service/well-known/animal-and-plant-health-inspection-service-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/animal-and-plant-health-inspection-service-well-known.yml
- group: auth
  href: https://artifacts.apis.io/animal-and-plant-health-inspection-service/authentication/animal-and-plant-health-inspection-service-authentication.yml
  title: ''
  type: Authentication
  url: authentication/animal-and-plant-health-inspection-service-authentication.yml
- group: auth
  href: https://artifacts.apis.io/animal-and-plant-health-inspection-service/scopes/animal-and-plant-health-inspection-service-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/animal-and-plant-health-inspection-service-scopes.yml
- group: design
  href: https://artifacts.apis.io/animal-and-plant-health-inspection-service/conformance/animal-and-plant-health-inspection-service-conformance.yml
  title: ''
  type: Conformance
  url: conformance/animal-and-plant-health-inspection-service-conformance.yml
- group: design
  href: https://artifacts.apis.io/animal-and-plant-health-inspection-service/lifecycle/animal-and-plant-health-inspection-service-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/animal-and-plant-health-inspection-service-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/animal-and-plant-health-inspection-service/conventions/animal-and-plant-health-inspection-service-conventions.yml
  title: ''
  type: Conventions
  url: conventions/animal-and-plant-health-inspection-service-conventions.yml
- group: design
  href: https://artifacts.apis.io/animal-and-plant-health-inspection-service/data-model/animal-and-plant-health-inspection-service-data-model.yml
  title: ''
  type: DataModel
  url: data-model/animal-and-plant-health-inspection-service-data-model.yml
- group: build
  href: https://artifacts.apis.io/animal-and-plant-health-inspection-service/packages/animal-and-plant-health-inspection-service-packages.yml
  title: ''
  type: Packages
  url: packages/animal-and-plant-health-inspection-service-packages.yml
- group: agent
  href: https://artifacts.apis.io/animal-and-plant-health-inspection-service/llms/animal-and-plant-health-inspection-service-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/animal-and-plant-health-inspection-service-llms.txt
- group: commercial
  href: https://artifacts.apis.io/animal-and-plant-health-inspection-service/plans/animal-and-plant-health-inspection-service-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/animal-and-plant-health-inspection-service-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/animal-and-plant-health-inspection-service/rate-limits/animal-and-plant-health-inspection-service-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/animal-and-plant-health-inspection-service-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/animal-and-plant-health-inspection-service/finops/animal-and-plant-health-inspection-service-finops.yml
  title: ''
  type: FinOps
  url: finops/animal-and-plant-health-inspection-service-finops.yml
- group: commercial
  href: https://artifacts.apis.io/animal-and-plant-health-inspection-service/terms/animal-and-plant-health-inspection-service-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/animal-and-plant-health-inspection-service-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/animal-and-plant-health-inspection-service/eligibility/animal-and-plant-health-inspection-service-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/animal-and-plant-health-inspection-service-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/animal-and-plant-health-inspection-service/data-license/animal-and-plant-health-inspection-service-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/animal-and-plant-health-inspection-service-data-license.yml
created: '2024-11-21'
description: USDA's Animal and Plant Health Inspection Service (APHIS) protects the health and value of U.S. agriculture and natural resources by safeguarding against agricultural pests and diseases, ensuring the welfare of animals, and supporting sustainable agricultural practices. APHIS provides digital services including the eFile permitting system for import/export permits, the Agricultural Commodity Import Requirements (ACIR) portal, a geospatial hub for spatial analysis, data visualization tools, and open datasets via data.gov.
finops:
- has_sources: false
  method: generated
  name: Animal and Plant Health Inspection Service Finops
  primary_unit: request
  service_category: API
  slug: animal-and-plant-health-inspection-service-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/animal-and-plant-health-inspection-service.png
layout: provider
modified: '2026-09-02'
name: Animal and Plant Health Inspection Service
nav: Providers
network: true
overview: 'Animal and Plant Health Inspection Service is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Agriculture, Animal Health, Animal Welfare, Biotechnology, and Federal Government.


  Animal and Plant Health Inspection Service''s developer surface includes developer portal, support, documentation, getting-started guide, signup flow, authentication, and 29 more developer resources.'
plans:
- name: Animal and Plant Health Inspection Service Plans Pricing
  plan_count: 0
  slug: animal-and-plant-health-inspection-service-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 3
  name: Animal and Plant Health Inspection Service Rate Limits
  slug: animal-and-plant-health-inspection-service-rate-limits
scopes:
- name: Animal and Plant Health Inspection Service Scopes
  scope_count: 36
  slug: animal-and-plant-health-inspection-service-scopes
  summary_line: 36 scopes
score:
  band: thin
  composite: 32.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 13.3
      score: 31.3
      weight: 0.15
    base: 29.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.26
  coverage:
    artifact_dirs: 20
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 78.6
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 32.3
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 31.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/animal-and-plant-health-inspection-service/animal-and-plant-health-inspection-service-2026-06-20T172003.png
security:
- kind: authentication
  name: Animal and Plant Health Inspection Service Authentication
  slug: animal-and-plant-health-inspection-service-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Animal and Plant Health Inspection Service Domain Security
  slug: animal-and-plant-health-inspection-service-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: animal-and-plant-health-inspection-service
tags:
- Agriculture
- Animal Health
- Animal Welfare
- Biotechnology
- Federal Government
- Import Export
- Permits
- Pest Control
- Plant Health
- Regulatory
- USDA
- Wildlife
website: https://www.aphis.usda.gov/
---
