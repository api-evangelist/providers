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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.8
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 33
  human_in_the_loop: 0
  name: Ribbon Health Agentic Access
  operation_count: 80
  slug: ribbon-health-agentic-access
  summary_line: 80 operations · 33 acting
api_count: 1
apis:
- baseURL: https://api.ribbonhealth.com/v1
  baseurl_source: declared
  description: The Cost Estimates API from Ribbon Health — 4 operation(s) for cost estimates.
  name: Ribbon Health Cost Estimates API
  slug: ribbon-health-cost-estimates-api
- baseURL: https://api.ribbonhealth.com/v1
  baseurl_source: declared
  description: The Filters API from Ribbon Health — 4 operation(s) for filters.
  name: Ribbon Health Filters API
  slug: ribbon-health-filters-api
- baseURL: https://api.ribbonhealth.com/v1
  baseurl_source: declared
  description: The Focus Area Endpoints API from Ribbon Health — 6 operation(s) for focus area endpoints.
  name: Ribbon Health Focus Area Endpoints API
  slug: ribbon-health-focus-area-endpoints-api
- baseURL: https://api.ribbonhealth.com/v1
  baseurl_source: declared
  description: The Locations API from Ribbon Health — 5 operation(s) for locations.
  name: Ribbon Health Locations API
  slug: ribbon-health-locations-api
- baseURL: https://api.ribbonhealth.com/v1
  baseurl_source: declared
  description: The Networks API from Ribbon Health — 1 operation(s) for networks.
  name: Ribbon Health Networks API
  slug: ribbon-health-networks-api
- baseURL: https://api.ribbonhealth.com/v1
  baseurl_source: declared
  description: The Organizations API from Ribbon Health — 2 operation(s) for organizations.
  name: Ribbon Health Organizations API
  slug: ribbon-health-organizations-api
- baseURL: https://api.ribbonhealth.com/v1
  baseurl_source: declared
  description: The Price Transparency API from Ribbon Health — 8 operation(s) for price transparency.
  name: Ribbon Health Price Transparency API
  slug: ribbon-health-price-transparency-api
- baseURL: https://api.ribbonhealth.com/v1
  baseurl_source: declared
  description: The Providers API from Ribbon Health — 10 operation(s) for providers.
  name: Ribbon Health Providers API
  slug: ribbon-health-providers-api
- baseURL: https://api.ribbonhealth.com/v1
  baseurl_source: declared
  description: The Reference Endpoints API from Ribbon Health — 13 operation(s) for reference endpoints.
  name: Ribbon Health Reference Endpoints API
  slug: ribbon-health-reference-endpoints-api
- baseURL: https://api.ribbonhealth.com/v1
  baseurl_source: declared
  description: The TINs API from Ribbon Health — 2 operation(s) for tins.
  name: Ribbon Health TINs API
  slug: ribbon-health-tins-api
- baseURL: https://api.ribbonhealth.com/v2
  baseurl_source: declared
  description: The Price Transparency v2 API from H1 (Ribbon Health) — 7 location-first operations for negotiated-rate shopping. Prices are scoped to a facility rather than to a provider, carriers use string busines
  name: Ribbon Health Price Transparency v2 API
  slug: ribbon-health-price-transparency-v2-api
arazzos:
- description: Find a practice location by address and name, read its detail record, then list the insurances accepted in that state.
  name: Ribbon Health Location and Insurance Lookup
  slug: ribbon-health-location-insurance-workflow
- description: Upsert a custom provider record, set its locations and specialties, then confirm the maintained directory entry.
  name: Ribbon Health Provider Directory Management
  slug: ribbon-health-provider-directory-management-workflow
- description: Resolve an insurance carrier, find in-network providers by specialty and location, then read the matched provider's detail record.
  name: Ribbon Health Provider Directory Search
  slug: ribbon-health-provider-search-workflow
artifact_total: 99
collections:
- collection_type: open
  name: ribbon-health Cost Estimates API
  slug: open-ribbon-health-cost-estimates-api
- collection_type: open
  name: ribbon-health Cost Estimates Filters API
  slug: open-ribbon-health-filters-api
- collection_type: open
  name: ribbon-health Cost Estimates Focus Area Endpoints API
  slug: open-ribbon-health-focus-area-endpoints-api
- collection_type: open
  name: ribbon-health Cost Estimates Locations API
  slug: open-ribbon-health-locations-api
- collection_type: open
  name: ribbon-health Cost Estimates Networks API
  slug: open-ribbon-health-networks-api
- collection_type: open
  name: ribbon-health Cost Estimates Organizations API
  slug: open-ribbon-health-organizations-api
- collection_type: open
  name: ribbon-health Cost Estimates Price Transparency API
  slug: open-ribbon-health-price-transparency-api
- collection_type: open
  name: ribbon-health Cost Estimates Providers API
  slug: open-ribbon-health-providers-api
- collection_type: open
  name: ribbon-health Cost Estimates Reference Endpoints API
  slug: open-ribbon-health-reference-endpoints-api
- collection_type: open
  name: ribbon-health Cost Estimates TINs API
  slug: open-ribbon-health-tins-api
common:
- group: other
  href: https://artifacts.apis.io/ribbon-health/capabilities/ribbon-health-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/ribbon-health-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ribbon-health/agentic-access/ribbon-health-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ribbon-health-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ribbon-health/security/ribbon-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ribbon-health-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ribbon-health/authentication/ribbon-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ribbon-health-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://h1.com
- group: docs
  title: ''
  type: Documentation
  url: https://ribbon.readme.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/h1insights
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ribbonhealth
- group: company
  title: ''
  type: Blog
  url: https://h1.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://h1.com/request-demo/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ribbonhealth.com/
- group: other
  title: ''
  type: X
  url: https://twitter.com/RibbonHealth
- group: commercial
  href: https://artifacts.apis.io/ribbon-health/plans/ribbon-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ribbon-health-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ribbon-health/rate-limits/ribbon-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ribbon-health-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ribbon-health/finops/ribbon-health-finops.yml
  title: ''
  type: FinOps
  url: finops/ribbon-health-finops.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/ribbon-health/refs/heads/main/vocabulary/ribbon-health-vocabulary.yml
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/ribbon-health/refs/heads/main/json-ld/ribbon-health-context.jsonld
- group: company
  title: ''
  type: BlogRSS
  url: https://h1.com/blog/feed/
- group: agent
  href: https://artifacts.apis.io/ribbon-health/llms/ribbon-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ribbon-health-llms.txt
- group: design
  href: https://artifacts.apis.io/ribbon-health/conventions/ribbon-health-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ribbon-health-conventions.yml
- group: design
  href: https://artifacts.apis.io/ribbon-health/errors/ribbon-health-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ribbon-health-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ribbon-health/lifecycle/ribbon-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ribbon-health-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ribbon-health/conformance/ribbon-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ribbon-health-conformance.yml
- group: design
  href: https://artifacts.apis.io/ribbon-health/data-model/ribbon-health-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ribbon-health-data-model.yml
- group: build
  href: https://artifacts.apis.io/ribbon-health/packages/ribbon-health-packages.yml
  title: ''
  type: Packages
  url: packages/ribbon-health-packages.yml
- group: agent
  href: https://artifacts.apis.io/ribbon-health/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/ribbon-health/examples/
  title: ''
  type: Examples
  url: examples/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ribbon.readme.io/
- group: docs
  title: ''
  type: APIReference
  url: https://ribbon.readme.io/reference/getcustomproviders
- group: start
  title: ''
  type: GettingStarted
  url: https://ribbon.readme.io/docs/welcome-to-the-ribbon-health-api
- group: operate
  title: ''
  type: Support
  url: https://h1.com/company/contact-us/
- group: start
  title: ''
  type: SignUp
  url: https://h1.com/request-demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://h1.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://h1.com/privacy-policy/
- group: design
  title: ''
  type: ArazzoWorkflows
  url: ''
created: 2026-06-12
description: Ribbon Health (now part of H1) is a healthcare provider data platform offering a REST API for searching provider directories, verifying insurance networks, checking provider availability, and enriching clinical data. The H1 API provides comprehensive data on doctors, insurance plans, procedures, costs, and quality scores across the United States, enabling health plans, providers, and digital health solutions to build accurate provider directories and care navigation tools.
examples:
- key_count: 1
  name: Createcustomlocationfilter
  slug: createcustomlocationfilter
- key_count: 1
  name: Createcustomproviderfilter
  slug: createcustomproviderfilter
- key_count: 1
  name: Editcustomlocationfilter
  slug: editcustomlocationfilter
- key_count: 1
  name: Editcustomproviderfilter
  slug: editcustomproviderfilter
- key_count: 1
  name: Getclinicalarea
  slug: getclinicalarea
- key_count: 1
  name: Getclinicalareas
  slug: getclinicalareas
- key_count: 1
  name: Getcondition
  slug: getcondition
- key_count: 1
  name: Getconditions
  slug: getconditions
- key_count: 1
  name: Getcustominsurance
  slug: getcustominsurance
- key_count: 1
  name: Getcustomlocation
  slug: getcustomlocation
- key_count: 1
  name: Getcustomlocationtype
  slug: getcustomlocationtype
- key_count: 1
  name: Getcustomlocationtypes
  slug: getcustomlocationtypes
- key_count: 1
  name: Getcustomprovider
  slug: getcustomprovider
- key_count: 1
  name: Getcustomprovidertype
  slug: getcustomprovidertype
- key_count: 1
  name: Getcustomprovidertypes
  slug: getcustomprovidertypes
- key_count: 1
  name: Getcustomspecialty
  slug: getcustomspecialty
- key_count: 1
  name: Geteligibility
  slug: geteligibility
- key_count: 1
  name: Geteligibilityinsurancepartner
  slug: geteligibilityinsurancepartner
- key_count: 1
  name: Geteligibilityinsurancepartners
  slug: geteligibilityinsurancepartners
- key_count: 1
  name: Getinsurances
  slug: getinsurances
- key_count: 1
  name: Getlanguages
  slug: getlanguages
- key_count: 1
  name: Getorganization
  slug: getorganization
- key_count: 1
  name: Getpricingcarrier
  slug: getpricingcarrier
- key_count: 1
  name: Getpricingcarriernames
  slug: getpricingcarriernames
- key_count: 1
  name: Getpricingversioncarrier
  slug: getpricingversioncarrier
- key_count: 1
  name: Getprocedure
  slug: getprocedure
- key_count: 1
  name: Getprocedures
  slug: getprocedures
- key_count: 1
  name: Getspecialties
  slug: getspecialties
- key_count: 1
  name: Gettreatment
  slug: gettreatment
- key_count: 1
  name: Gettreatments
  slug: gettreatments
- key_count: 1
  name: Postcustominsurance
  slug: postcustominsurance
- key_count: 1
  name: Postcustomlocations
  slug: postcustomlocations
- key_count: 1
  name: Postcustomlocationtype
  slug: postcustomlocationtype
- key_count: 1
  name: Postcustomprovidertype
  slug: postcustomprovidertype
- key_count: 1
  name: Postcustomspecialty
  slug: postcustomspecialty
- key_count: 1
  name: Putcustominsurance
  slug: putcustominsurance
- key_count: 1
  name: Putcustomlocation
  slug: putcustomlocation
- key_count: 1
  name: Putcustomlocationclinicalareas
  slug: putcustomlocationclinicalareas
- key_count: 1
  name: Putcustomlocationinsurances
  slug: putcustomlocationinsurances
- key_count: 1
  name: Putcustomlocationorganizations
  slug: putcustomlocationorganizations
- key_count: 1
  name: Putcustomlocationtype
  slug: putcustomlocationtype
- key_count: 1
  name: Putcustomprovider
  slug: putcustomprovider
- key_count: 1
  name: Putcustomproviderclinicalareas
  slug: putcustomproviderclinicalareas
- key_count: 1
  name: Putcustomproviderlocation
  slug: putcustomproviderlocation
- key_count: 1
  name: Putcustomproviderlocationinsurances
  slug: putcustomproviderlocationinsurances
- key_count: 1
  name: Putcustomproviderlocationorganizations
  slug: putcustomproviderlocationorganizations
- key_count: 1
  name: Putcustomproviderlocations
  slug: putcustomproviderlocations
- key_count: 1
  name: Putcustomproviderprimaryspecialties
  slug: putcustomproviderprimaryspecialties
- key_count: 1
  name: Putcustomproviderprocedures
  slug: putcustomproviderprocedures
- key_count: 1
  name: Putcustomproviderspecialties
  slug: putcustomproviderspecialties
- key_count: 1
  name: Putcustomprovidertype
  slug: putcustomprovidertype
- key_count: 1
  name: Putcustomspecialty
  slug: putcustomspecialty
finops:
- has_sources: true
  method: derived
  name: Ribbon Health Finops
  primary_unit: ''
  service_category: ''
  slug: ribbon-health-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ribbon-health.png
json_schemas:
- name: getConditions
  property_count: 5
  slug: getconditions
- name: getCustomLocation
  property_count: 12
  slug: getcustomlocation
- name: getCustomLocations
  property_count: 2
  slug: getcustomlocations
- name: getCustomProvider
  property_count: 16
  slug: getcustomprovider
- name: getCustomProviders
  property_count: 2
  slug: getcustomproviders
- name: getEligibility
  property_count: 45
  slug: geteligibility
- name: getInsurances
  property_count: 4
  slug: getinsurances
- name: getNetworkAnalysis
  property_count: 2
  slug: getnetworkanalysis
- name: getOrganizations
  property_count: 2
  slug: getorganizations
- name: getPricingProviders
  property_count: 2
  slug: getpricingproviders
- name: getProcedureCostEstimate
  property_count: 2
  slug: getprocedurecostestimate
- name: getSpecialties
  property_count: 4
  slug: getspecialties
jsonld:
- class_count: 0
  name: Ribbon Health Context
  property_count: 43
  slug: ribbon-health-context
layout: provider
modified: '2026-08-14'
name: Ribbon Health
nav: Providers
network: true
overview: 'Ribbon Health publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Cost Estimates API, Filters API, Focus Area Endpoints API, and 8 more. Tagged areas include Healthcare, Provider Directory, Insurance, Clinical Data, and Care Navigation.


  The Ribbon Health catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ribbon Health''s developer surface includes authentication, documentation, engineering blog, pricing, code examples, API reference, getting-started guide, and 27 more developer resources.'
plans:
- name: Ribbon Health Plans Pricing
  plan_count: 0
  slug: ribbon-health-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 9
  name: Ribbon Health Rate Limits
  slug: ribbon-health-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Ribbon Health — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: ribbon-health-jsonschema-spectral-rules
score:
  band: developing
  composite: 53.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.35
      facet: regulatory
      mean: 12.1
      score: 21.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.31
  coverage:
    artifact_dirs: 35
    catalog_earned: 73.8
    catalog_earned_first_party: 12.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 28.0
    contract_quality: 73.9
    developer_ergonomics: 58.9
    discoverability: 73.2
    operational_transparency: 47.6
  previous_composite: 53.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 9.1
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 21.1
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ribbon-health/ribbon-health-2026-06-20T193110.png
security:
- kind: authentication
  name: Ribbon Health Authentication
  slug: ribbon-health-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Ribbon Health Domain Security
  slug: ribbon-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: ribbon-health-cost-and-eligibility
  slug: ribbon-health-cost-and-eligibility
- name: ribbon-health-directory-maintenance
  slug: ribbon-health-directory-maintenance
- name: ribbon-health-in-network-provider-search
  slug: ribbon-health-in-network-provider-search
slug: ribbon-health
tags:
- Healthcare
- Provider Directory
- Insurance
- Clinical Data
- Care Navigation
- Eligibility
- Price Transparency
- Provider Search
- Health Plans
- Digital Health
website: https://h1.com
---
