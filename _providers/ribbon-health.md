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
  score: 30.7
  scored_at: '2026-12-26'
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
  phrasing_intents:
  - id: getEligibility
    intent: Check a member's insurance coverage and benefits
    question: How far along is a member toward their deductible and out-of-pocket maximum?
  - id: getEligibilityInsurancePartners
    intent: List insurance partners with eligibility
    question: Which insurance plans does eligibility coverage support?
  - id: getEligibilityInsurancePartner
    intent: Get one eligibility insurance partner
    question: What does eligibility coverage look like for a specific insurance partner?
  - id: getProcedureCostEstimate
    intent: Estimate a procedure's cost at a zip code
    question: How much will a knee replacement cost in Boston for a member with a plan?
  phrasing_ops: 4
  slug: ribbon-health-cost-estimates-api
- baseURL: https://api.ribbonhealth.com/v1
  baseurl_source: declared
  description: The Filters API from Ribbon Health — 4 operation(s) for filters.
  name: Ribbon Health Filters API
  phrasing_intents:
  - id: getCustomProviderFilters
    intent: List my custom provider filters
    question: Which custom filters have I saved for searching providers?
  - id: createCustomProviderFilter
    intent: Create a custom filter for providers
    question: How do I make a new custom field searchable when searching providers?
  - id: editCustomProviderFilter
    intent: Edit a custom provider filter
    question: Can I change the field or value type of a provider filter I already made?
  - id: deleteCustomProviderFilter
    intent: Delete a provider filter
    question: How do I remove a custom filter I no longer use for provider searches?
  - id: getCustomLocationFilters
    intent: List my custom location filters
    question: What custom filters have I saved for searching locations?
  - id: createCustomLocationFilter
    intent: Create a custom filter for locations
    question: How do I make a new custom field searchable when searching locations?
  - id: editCustomLocationFilter
    intent: Edit a saved location filter
    question: How do I change the field or value type on a location filter I already made?
  - id: deleteCustomLocationFilter
    intent: Delete a saved location filter
    question: How do I remove a custom location filter?
  phrasing_ops: 8
  slug: ribbon-health-filters-api
- baseURL: https://api.ribbonhealth.com/v1
  baseurl_source: declared
  description: The Focus Area Endpoints API from Ribbon Health — 6 operation(s) for focus area endpoints.
  name: Ribbon Health Focus Area Endpoints API
  phrasing_intents:
  - id: getClinicalAreas
    intent: List clinical areas
    question: What clinical areas exist for a given specialty?
  - id: getClinicalArea
    intent: Get a clinical area
    question: What does a specific clinical area contain?
  - id: getConditions
    intent: List conditions
    question: Which conditions are available in the API?
  - id: getCondition
    intent: Get a condition
    question: What does a specific condition include?
  - id: getTreatments
    intent: List treatments
    question: What treatments exist for a given specialty?
  - id: getTreatment
    intent: Get a treatment
    question: What does a specific treatment include?
  phrasing_ops: 6
  slug: ribbon-health-focus-area-endpoints-api
- baseURL: https://api.ribbonhealth.com/v1
  baseurl_source: declared
  description: The Locations API from Ribbon Health — 5 operation(s) for locations.
  name: Ribbon Health Locations API
  phrasing_intents:
  - id: getCustomLocations
    intent: Search custom service locations
    question: How do I find urgent care centers or labs in a zip code?
  - id: postCustomLocations
    intent: Add a custom location
    question: How do I add an urgent care center not in the Ribbon listings?
  - id: getCustomLocation
    intent: Get a custom location
    question: What are the details of one custom location?
  - id: putCustomLocation
    intent: Edit a custom location
    question: How do I update custom fields on a custom location?
  - id: deleteCustomLocation
    intent: Delete a custom location
    question: How do I delete a custom location?
  - id: putCustomLocationInsurances
    intent: Add or remove insurances on a custom location
    question: How do I add a new insurance to a custom location?
  - id: putCustomLocationOrganizations
    intent: Add or remove organizations on a custom location
    question: How do I link a custom location to an organization?
  - id: putCustomLocationClinicalAreas
    intent: Add or remove clinical areas on a custom location
    question: How do I add a clinical area to a custom location?
  phrasing_ops: 8
  slug: ribbon-health-locations-api
- baseURL: https://api.ribbonhealth.com/v1
  baseurl_source: declared
  description: The Networks API from Ribbon Health — 1 operation(s) for networks.
  name: Ribbon Health Networks API
  phrasing_intents:
  - id: getNetworkAnalysis
    intent: Analyze a provider network across counties
    question: How many providers are in a network across several counties?
  phrasing_ops: 1
  slug: ribbon-health-networks-api
- baseURL: https://api.ribbonhealth.com/v1
  baseurl_source: declared
  description: The Organizations API from Ribbon Health — 2 operation(s) for organizations.
  name: Ribbon Health Organizations API
  phrasing_intents:
  - id: getOrganizations
    intent: Search health systems and care centers
    question: How do I find health systems near a patient's address?
  - id: getOrganization
    intent: Get a health system's details
    question: What is the full profile of one health system?
  phrasing_ops: 2
  slug: ribbon-health-organizations-api
- baseURL: https://api.ribbonhealth.com/v1
  baseurl_source: declared
  description: The Price Transparency API from Ribbon Health — 8 operation(s) for price transparency.
  name: Ribbon Health Price Transparency API
  phrasing_intents:
  - id: getPricingProviders
    intent: Find the lowest price for a procedure by insurance
    question: What is the cheapest price my insurance pays for a Leg MRI near me?
  - id: getPricingProviderProcedures
    intent: List procedures a provider performs with prices
    question: Which procedures does a given provider perform, and what are the lowest prices for my insurance?
  - id: getPricingProviderProcedure
    intent: Compare a provider's prices for a procedure at each location
    question: How much does a provider charge for a procedure at each of their practice locations?
  - id: getPricingProviderProcedureLocation
    intent: Get a procedure price at one provider location
    question: What does a specific procedure cost at one particular facility of a provider?
  - id: getPricingCarriers
    intent: List carriers with pricing data
    question: Which insurance carriers have pricing data in the price transparency database?
  - id: getPricingCarrier
    intent: Get recency of pricing data for a carrier
    question: When was the pricing data last updated for a specific carrier?
  - id: getPricingCarrierNames
    intent: List carriers we have pricing data for
    question: Which insurance carriers does pricing data cover?
  - id: getPricingVersionCarrier
    intent: Get pricing recency for a carrier
    question: How current is price data for a particular carrier?
  phrasing_ops: 8
  slug: ribbon-health-price-transparency-api
- baseURL: https://api.ribbonhealth.com/v1
  baseurl_source: declared
  description: The Providers API from Ribbon Health — 10 operation(s) for providers.
  name: Ribbon Health Providers API
  phrasing_intents:
  - id: getCustomProviders
    intent: Search providers by name, specialty or location
    question: How do I find doctors named Smith who accept a particular insurance?
  - id: getCustomProvider
    intent: Get a provider's profile by NPI
    question: What are the education and contact details for a provider with a given NPI?
  - id: putCustomProvider
    intent: Edit a provider's custom fields
    question: How do I remove custom fields from a provider's profile?
  - id: putCustomProviderLocations
    intent: Add or remove a provider's practice locations
    question: How do I add a new location to a provider's practice?
  - id: putCustomProviderLocation
    intent: Edit a provider's details at one location
    question: How do I update a provider's notes for a single practice location?
  - id: putCustomProviderSpecialties
    intent: Add or remove a provider's specialties
    question: How do I add a new specialty to a provider?
  - id: putCustomProviderPrimarySpecialties
    intent: Mark a specialty as primary for a provider
    question: How do I make a provider's primary specialty?
  - id: putCustomProviderProcedures
    intent: Add or remove procedures a provider performs
    question: How do I add a procedure to a provider's profile?
  phrasing_ops: 11
  slug: ribbon-health-providers-api
- baseURL: https://api.ribbonhealth.com/v1
  baseurl_source: declared
  description: The Reference Endpoints API from Ribbon Health — 13 operation(s) for reference endpoints.
  name: Ribbon Health Reference Endpoints API
  phrasing_intents:
  - id: getInsurances
    intent: Search custom insurance plans
    question: Can I search custom insurance plans by carrier name or plan name?
  - id: postCustomInsurance
    intent: Create a custom insurance plan
    question: How do I add a custom insurance plan with my own carrier and plan name?
  - id: getCustomInsurance
    intent: Get a custom insurance plan
    question: What carrier and plan type does a custom insurance plan have?
  - id: putCustomInsurance
    intent: Edit a custom insurance plan
    question: Can I change the plan type of a custom insurance plan?
  - id: deleteCustomInsurance
    intent: Delete a custom insurance plan
    question: What happens to doctors who reference a custom insurance plan I delete?
  - id: getSpecialties
    intent: Search custom specialties
    question: Can I search custom specialties by provider type?
  - id: postCustomSpecialty
    intent: Create a custom specialty
    question: How do I create a custom specialty with a taxonomy code?
  - id: getCustomSpecialty
    intent: Get a custom specialty
    question: What board specialty does a custom specialty have?
  phrasing_ops: 23
  slug: ribbon-health-reference-endpoints-api
- baseURL: https://api.ribbonhealth.com/v1
  baseurl_source: declared
  description: The TINs API from Ribbon Health — 2 operation(s) for tins.
  name: Ribbon Health TINs API
  phrasing_intents:
  - id: getTins
    intent: Search TINs
    question: How do I find a TIN by name or address?
  - id: getCustomTin
    intent: Get a TIN
    question: What is the legal name and address behind a TIN?
  phrasing_ops: 2
  slug: ribbon-health-tins-api
- baseURL: https://api.ribbonhealth.com/v2
  baseurl_source: declared
  description: The Price Transparency v2 API from H1 (Ribbon Health) — 7 location-first operations for negotiated-rate shopping. Prices are scoped to a facility rather than to a provider, carriers use string busines
  name: Ribbon Health Price Transparency v2 API
  phrasing_intents:
  - id: getV2Procedures
    intent: Browse the procedure code dictionary
    question: What does CPT code 27447 cover, and which care cluster is it in?
  - id: getV2CareClusters
    intent: Browse care cluster definitions
    question: Which procedures are included in a joint replacement care cluster?
  - id: getV2Carriers
    intent: List carriers in the pricing data
    question: Which carriers are available for price transparency pricing?
  - id: getV2LocationProcedurePricing
    intent: Get procedure prices at a location
    question: What does a given procedure cost at a specific facility?
  - id: getV2LocationCareClusterPricing
    intent: Get care cluster prices at a location
    question: How much does a care cluster cost at a specific facility?
  - id: getV2PricingLocationProcedures
    intent: Shop around for procedure prices near an address
    question: What is the lowest price for a procedure near my ZIP code?
  - id: getV2PricingLocationCareClusters
    intent: Find care bundle prices near a location
    question: How much does a care bundle cost at a clinic near an address?
  phrasing_ops: 7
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
  title: Ribbon Health Business Capability Map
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
random_paper: 31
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
  composite: 50.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 12.1
      score: 16.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.73
  coverage:
    artifact_dirs: 35
    catalog_earned: 69.3
    catalog_earned_first_party: 12.0
    catalog_gap: 45.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 14.4
    contract_quality: 74.2
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 47.6
  previous_composite: 50.7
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
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
  url: https://artifacts.apis.io/ribbon-health/skills/ribbon-health-cost-and-eligibility.md
- name: ribbon-health-directory-maintenance
  slug: ribbon-health-directory-maintenance
  url: https://artifacts.apis.io/ribbon-health/skills/ribbon-health-directory-maintenance.md
- name: ribbon-health-in-network-provider-search
  slug: ribbon-health-in-network-provider-search
  url: https://artifacts.apis.io/ribbon-health/skills/ribbon-health-in-network-provider-search.md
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
