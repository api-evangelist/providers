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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-12'
api_count: 1
apis:
- baseURL: https://app.land.tech/api
  baseurl_source: declared
  description: Endpoint to get details of sites from Homes England Land Hub
  name: Land Insight Additional Opportunities API
  slug: land-insight-additional-opportunities-api
- baseURL: https://app.land.tech/api
  baseurl_source: declared
  description: Endpoint to get details of various development constraints. Includes airport, HS2, rail and building (wharf) safeguarding. Also includes article 4 and national landscape data.
  name: Land Insight Development Constraints API
  slug: land-insight-development-constraints-api
- baseURL: https://app.land.tech/api
  baseurl_source: declared
  description: Endpoint to get details of Named Regeneration Areas and Area Action Plans
  name: Land Insight Development Opportunities API
  slug: land-insight-development-opportunities-api
- baseURL: https://app.land.tech/api
  baseurl_source: declared
  description: Endpoints to help you understand how to interact with the API.
  name: Land Insight Getting Started API
  slug: land-insight-getting-started-api
- baseURL: https://app.land.tech/api
  baseurl_source: declared
  description: Endpoint to get details about Land Availability Assessment sites
  name: Land Insight Land Availability Assessment API
  slug: land-insight-land-availability-assessment-api
- baseURL: https://app.land.tech/api
  baseurl_source: declared
  description: Endpoint to get details of local plan policies
  name: Land Insight Local Policy API
  slug: land-insight-local-policy-api
- baseURL: https://app.land.tech/api
  baseurl_source: declared
  description: Endpoints to get details about land ownership and property information.
  name: Land Insight Ownership API
  slug: land-insight-ownership-api
- baseURL: https://app.land.tech/api
  baseurl_source: declared
  description: Endpoints to search for parcels and associated attributes.
  name: Land Insight Parcels API
  slug: land-insight-parcels-api
- baseURL: https://app.land.tech/api
  baseurl_source: declared
  description: Endpoints to search for planning applications and get details on individual applications.
  name: Land Insight Planning Applications API
  slug: land-insight-planning-applications-api
- baseURL: https://app.land.tech/api
  baseurl_source: declared
  description: Endpoint to get details of substations, lines, cables and towers
  name: Land Insight Power API
  slug: land-insight-power-api
- baseURL: https://app.land.tech/api
  baseurl_source: declared
  description: Endpoint to get details on sites from the Renewable Energy Planning Database
  name: Land Insight Renewable Energy Planning DB API
  slug: land-insight-renewable-energy-planning-db-api
- baseURL: https://app.land.tech/api
  baseurl_source: declared
  description: Endpoint for details on strategic industrial location
  name: Land Insight Strategic Industrial Location API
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
  title: ''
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
random_paper: 14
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
  composite: 54.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.5
  coverage:
    artifact_dirs: 30
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.3
  facets:
    access_clarity: 85.1
    contract_governance: 18.2
    contract_quality: 61.1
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
  previous_composite: 54.8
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
    score: 23.5
  schema_version: 0.35.0
  scored_at: '2026-12-12'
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
- name: Source UK development sites with the LandTech API
  slug: land-insight-source-development-sites
- name: Trace UK land ownership with the LandTech API
  slug: land-insight-trace-land-ownership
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
