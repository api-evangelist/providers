---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    pagination_ratio: na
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
  score: 27.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.land.tech/api
  baseurl_source: declared
  description: Endpoint to get details of sites from Homes England Land Hub
  name: Land Insight Additional Opportunities API
  phrasing_intents:
  - id: getAdditionalOpportunity
    intent: Get details of one additional opportunity
    question: What does a single Homes England Land Hub site offer?
  - id: getAdditionalOpportunities
    intent: Get bulk details of additional opportunities
    question: Can I fetch several Homes England Land Hub sites in one request?
  - id: getAdditionalOpportunitiesLite
    intent: Get bulk details without geometry
    question: Is there a lightweight version of bulk opportunity lookup without geometry?
  phrasing_ops: 3
  slug: land-insight-additional-opportunities-api
- baseURL: https://app.land.tech/api
  baseurl_source: declared
  description: Endpoint to get details of various development constraints. Includes airport, HS2, rail and building (wharf) safeguarding. Also includes article 4 and national landscape data.
  name: Land Insight Development Constraints API
  phrasing_intents:
  - id: getDevelopmentConstraint
    intent: Get one development constraint
    question: What does a single development constraint cover?
  - id: getDevelopmentConstraints
    intent: Get several development constraints
    question: Can I fetch many development constraints in one request?
  - id: getDevelopmentConstraintsLite
    intent: Get several constraints without geometry
    question: Can I fetch development constraints without the geometry?
  phrasing_ops: 3
  slug: land-insight-development-constraints-api
- baseURL: https://app.land.tech/api
  baseurl_source: declared
  description: Endpoint to get details of Named Regeneration Areas and Area Action Plans
  name: Land Insight Development Opportunities API
  phrasing_intents:
  - id: getDevelopmentOpportunity
    intent: Get details of one development opportunity
    question: What does one development opportunity site include?
  - id: getDevelopmentOpportunities
    intent: Get bulk details of several development opportunities
    question: Can I fetch several development opportunities in one request?
  - id: getDevelopmentOpportunitiesLite
    intent: Get bulk development opportunities without geometry
    question: Can I get development opportunity details without the geometry?
  phrasing_ops: 3
  slug: land-insight-development-opportunities-api
- baseURL: https://app.land.tech/api
  baseurl_source: declared
  description: Endpoints to help you understand how to interact with the API.
  name: Land Insight Getting Started API
  phrasing_intents:
  - id: getAuthStatus
    intent: Check API authentication
    question: Is my API key still valid?
  phrasing_ops: 1
  slug: land-insight-getting-started-api
- baseURL: https://app.land.tech/api
  baseurl_source: declared
  description: Endpoint to get details about Land Availability Assessment sites
  name: Land Insight Land Availability Assessment API
  phrasing_intents:
  - id: getShlaa
    intent: Get one land availability assessment
    question: What does a single SHLAA contain about a site's availability?
  - id: getShlaas
    intent: Get several land availability assessments
    question: Can I fetch many land availability assessments at once by ID?
  - id: getShlaasLite
    intent: Get several land availability assessments without geometry
    question: Can I get bulk availability assessments without the geometry?
  phrasing_ops: 3
  slug: land-insight-land-availability-assessment-api
- baseURL: https://app.land.tech/api
  baseurl_source: declared
  description: Endpoint to get details of local plan policies
  name: Land Insight Local Policy API
  phrasing_intents:
  - id: getLocalPlanPolicy
    intent: Get one local plan policy
    question: What does a single local plan policy cover?
  - id: getLocalPlanPolicies
    intent: Get several local plan policies
    question: Can I fetch many local plan policies in one request?
  - id: getLocalPlanPoliciesLite
    intent: Get local plan policies without geometry
    question: Can I get local plan policies without the geometry data?
  phrasing_ops: 3
  slug: land-insight-local-policy-api
- baseURL: https://app.land.tech/api
  baseurl_source: declared
  description: Endpoints to get details about land ownership and property information.
  name: Land Insight Ownership API
  phrasing_intents:
  - id: getTitleDetails
    intent: Get details of a registered title
    question: What does HM Land Registry show for a given title number?
  - id: getTitlesBulk
    intent: Look up many registered titles at once
    question: Can I fetch details for up to 200 titles in one request?
  - id: getPropertyDetails
    intent: Get details of a property
    question: What does the Land Registry show about a property with a given UPRN?
  - id: getPropertiesBulk
    intent: Look up many properties at once
    question: Can I fetch details for up to 200 properties in one request?
  phrasing_ops: 4
  slug: land-insight-ownership-api
- baseURL: https://app.land.tech/api
  baseurl_source: declared
  description: Endpoints to search for parcels and associated attributes.
  name: Land Insight Parcels API
  phrasing_intents:
  - id: getRegions
    intent: List regions for parcel searches
    question: Which local authority regions can I search parcels in?
  - id: searchParcels
    intent: Find parcels by region and size
    question: How do I find freehold parcels in a region?
  - id: searchParcelsAdvanced
    intent: Advanced parcel search
    question: Can I filter parcels by tenure and other criteria in one search?
  - id: getParcel
    intent: Get details of one parcel
    question: What titles and planning applications are on a parcel?
  - id: getParcelsBulk
    intent: Look up details for up to 50 parcels at once
    question: Can I fetch details for fifty land parcels in one parcel details request?
  phrasing_ops: 5
  slug: land-insight-parcels-api
- baseURL: https://app.land.tech/api
  baseurl_source: declared
  description: Endpoints to search for planning applications and get details on individual applications.
  name: Land Insight Planning Applications API
  phrasing_intents:
  - id: searchPlanningApplications
    intent: Search planning applications by geometry
    question: Which planning applications are in a given area?
  - id: getPlanningApplication
    intent: Get a planning application's details
    question: What are the details of a planning application?
  - id: getPlanningApplicationById
    intent: Get a planning application by its app ID
    question: Can I look up a planning application using its app ID?
  - id: getPlanningApplicationByIds
    intent: Get several planning applications by app ID
    question: Can I fetch many planning applications at once by app ID?
  phrasing_ops: 4
  slug: land-insight-planning-applications-api
- baseURL: https://app.land.tech/api
  baseurl_source: declared
  description: Endpoint to get details of substations, lines, cables and towers
  name: Land Insight Power API
  phrasing_intents:
  - id: getPower
    intent: Get details about one power infrastructure unit
    question: What does a single power line or substation unit look like in the data?
  - id: getPowers
    intent: Get several power infrastructure units in bulk
    question: Can I fetch details for many power lines or substations in one request?
  - id: getPowersLite
    intent: Get power infrastructure without geometry
    question: Is there a lighter version of the bulk power lookup that omits geometry?
  phrasing_ops: 3
  slug: land-insight-power-api
- baseURL: https://app.land.tech/api
  baseurl_source: declared
  description: Endpoint to get details on sites from the Renewable Energy Planning Database
  name: Land Insight Renewable Energy Planning DB API
  phrasing_intents:
  - id: getRepd
    intent: Get one renewable energy planning site
    question: What does a single Renewable Energy Planning DB site contain?
  - id: getRepds
    intent: Get several renewable energy planning sites
    question: Can I fetch details for many renewable energy planning sites at once?
  - id: getRepdsLite
    intent: Get several renewable energy planning sites without geometry
    question: Can I get bulk planning site details without the geometry?
  phrasing_ops: 3
  slug: land-insight-renewable-energy-planning-db-api
- baseURL: https://app.land.tech/api
  baseurl_source: declared
  description: Endpoint for details on strategic industrial location
  name: Land Insight Strategic Industrial Location API
  phrasing_intents:
  - id: getSil
    intent: Get a strategic industrial location
    question: What is the status of a single strategic industrial location?
  - id: getSils
    intent: Get several strategic industrial locations
    question: Can I fetch details for a batch of strategic industrial locations at once?
  - id: getSilsLite
    intent: Get industrial locations without geometry
    question: Is there a lightweight version of the bulk industrial location lookup that omits geometry?
  phrasing_ops: 3
  slug: land-insight-strategic-industrial-location-api
artifact_total: 34
collections:
- collection_type: open
  name: LandTech Additional Opportunities API
  slug: open-land-insight-additional-opportunities-api
- collection_type: open
  name: LandTech Additional Opportunities Development Constraints API
  slug: open-land-insight-development-constraints-api
- collection_type: open
  name: LandTech Additional Opportunities Development Opportunities API
  slug: open-land-insight-development-opportunities-api
- collection_type: open
  name: LandTech Additional Opportunities Getting Started API
  slug: open-land-insight-getting-started-api
- collection_type: open
  name: LandTech Additional Opportunities Land Availability Assessment API
  slug: open-land-insight-land-availability-assessment-api
- collection_type: open
  name: LandTech Additional Opportunities Local Policy API
  slug: open-land-insight-local-policy-api
- collection_type: open
  name: LandTech Additional Opportunities Ownership API
  slug: open-land-insight-ownership-api
- collection_type: open
  name: LandTech Additional Opportunities Parcels API
  slug: open-land-insight-parcels-api
- collection_type: open
  name: LandTech Additional Opportunities Planning Applications API
  slug: open-land-insight-planning-applications-api
- collection_type: open
  name: LandTech Additional Opportunities Power API
  slug: open-land-insight-power-api
- collection_type: open
  name: LandTech Additional Opportunities Renewable Energy Planning DB API
  slug: open-land-insight-renewable-energy-planning-db-api
- collection_type: open
  name: LandTech Additional Opportunities Strategic Industrial Location API
  slug: open-land-insight-strategic-industrial-location-api
common:
- group: commercial
  href: https://artifacts.apis.io/land-insight/plans/land-insight-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/land-insight-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/land-insight/capabilities/land-insight-capability-edges.yml
  title: Land Insight Business Capability Map
  type: CapabilityMap
  url: capabilities/land-insight-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/land-insight/overlays/land-insight-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/land-insight-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/land-insight/security/land-insight-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/land-insight-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://land.tech
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.land.tech/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.land.tech/openapi
- group: docs
  title: ''
  type: APIReference
  url: https://developers.land.tech/openapi
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.land.tech/openapi/getting-started/getauthstatus
- group: operate
  title: ''
  type: Support
  url: https://support.land.tech/en/
- group: company
  title: ''
  type: Blog
  url: https://land.tech/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/landtechnologies
- group: build
  href: https://artifacts.apis.io/land-insight/packages/land-insight-packages.yml
  title: ''
  type: Packages
  url: packages/land-insight-packages.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://land.tech/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.land.tech/landinsight/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://land.tech/legal/website_terms_of_use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://land.tech/legal/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://land.tech/blog/security
- group: auth
  href: https://artifacts.apis.io/land-insight/authentication/land-insight-authentication.yml
  title: ''
  type: Authentication
  url: authentication/land-insight-authentication.yml
- group: design
  href: https://artifacts.apis.io/land-insight/conventions/land-insight-conventions.yml
  title: ''
  type: Conventions
  url: conventions/land-insight-conventions.yml
- group: design
  href: https://artifacts.apis.io/land-insight/errors/land-insight-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/land-insight-problem-types.yml
- group: design
  href: https://artifacts.apis.io/land-insight/lifecycle/land-insight-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/land-insight-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/land-insight/conformance/land-insight-conformance.yml
  title: ''
  type: Conformance
  url: conformance/land-insight-conformance.yml
- group: design
  href: https://artifacts.apis.io/land-insight/data-model/land-insight-data-model.yml
  title: ''
  type: DataModel
  url: data-model/land-insight-data-model.yml
- group: auth
  href: https://artifacts.apis.io/land-insight/security/land-insight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/land-insight-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/land-insight/well-known/land-insight-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/land-insight-well-known.yml
- group: agent
  href: https://artifacts.apis.io/land-insight/llms/land-insight-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/land-insight-llms.txt
- group: agent
  href: https://artifacts.apis.io/land-insight/mcp/land-insight-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/land-insight-mcp.yml
- group: agent
  href: https://artifacts.apis.io/land-insight/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/land-insight/compliance/land-insight-compliance.yml
  title: ''
  type: Attestations
  url: compliance/land-insight-compliance.yml
created: '2026-07-17'
description: LandTech (land.tech) is a UK property technology company whose LandInsight platform is used by developers, land agents, planners and investors to source and assess development sites. It combines HM Land Registry ownership and title data, planning applications, local plan policy, development constraints (Green Belt, flood zones, Article 4 directions, heritage designations), Land Availability Assessments, brownfield and regeneration opportunities, EPC and property attributes, and electricity network / renewable energy infrastructure into a single map-based product. Alongside LandInsight the company ships LandFund for development finance appraisal and Give My View for community engagement. The LandTech API exposes the same UK land and planning datasets as a paid HTTP product so customers can feed parcel search, ownership, planning application and constraint data into their own internal or customer-facing systems.
finops:
- has_sources: true
  method: derived
  name: Land Insight Finops
  primary_unit: subscription
  service_category: ''
  slug: land-insight-finops
  template: false
image: https://land.tech/favicon.ico
layout: provider
modified: '2026-07-19'
name: Land Insight
nav: Providers
network: true
overview: 'Land Insight publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Additional Opportunities API, Development Constraints API, Development Opportunities API, and 9 more. Tagged areas include Company, Real Estate, Property, Land, and Planning.


  The Land Insight catalog on APIs.io includes 1 Spectral governance ruleset.


  Land Insight''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 23 more developer resources.'
plans:
- name: Land Insight Plans Pricing
  plan_count: 3
  slug: land-insight-plans-pricing
- name: Land Insight Price Estimates
  plan_count: 0
  slug: land-insight-price-estimates
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Land Insight API Rules
  rule_count: 61
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 6
  slug: land-insight-rules
score:
  band: strong
  composite: 55.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.06
  coverage:
    artifact_dirs: 30
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 18.2
    contract_quality: 62.8
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 55.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/land-insight/land-insight-2026-07-25T224458.png
security:
- kind: authentication
  name: Land Insight Authentication
  slug: land-insight-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Land Insight Domain Security
  slug: land-insight-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Land Insight Trust Center
  slug: land-insight-trust-center
  summary_line: ISO 27001, GDPR
skill_count: 3
skills:
- name: Assess planning history and development constraints with the LandTech API
  slug: land-insight-assess-planning-and-constraints
  url: https://artifacts.apis.io/land-insight/skills/land-insight-assess-planning-and-constraints.md
- name: Source UK development sites with the LandTech API
  slug: land-insight-source-development-sites
  url: https://artifacts.apis.io/land-insight/skills/land-insight-source-development-sites.md
- name: Trace UK land ownership with the LandTech API
  slug: land-insight-trace-land-ownership
  url: https://artifacts.apis.io/land-insight/skills/land-insight-trace-land-ownership.md
slug: land-insight
tags:
- Company
- Real Estate
- Property
- Land
- Planning
- Geospatial
- Data
- United Kingdom
- PropTech
- Construction
website: https://land.tech
---
