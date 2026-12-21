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
    agentic_access: derived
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.4
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 53
  human_in_the_loop: 0
  name: EIA Agentic Access
  operation_count: 278
  slug: eia-agentic-access
  summary_line: 278 operations · 53 acting
api_count: 2
apis:
- description: EIA's bulk data distribution surface, served from the same api.eia.gov host as APIv2 but requiring no API key whatsoever. A single manifest at /bulk/manifest.txt returns a JSON catalog of every bulk d
  name: EIA Bulk Download Facility
  slug: eia-bulk-download-facility
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Access to Annual Energy Outlook Data
  name: EIA AEO API
  slug: eia-aeo-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Access to Coal Data
  name: EIA COAL API
  slug: eia-coal-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Access to Crude Oil Imports Data
  name: EIA CRUD IMPORTS API
  slug: eia-crud-imports-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Access to Densified Biomass Data
  name: EIA DBF API
  slug: eia-dbf-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Access to Electricity Data
  name: EIA ELEC API
  slug: eia-elec-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Access to CO2 Emissions Data
  name: EIA EMISS API
  slug: eia-emiss-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Access to International Energy Outlook Data
  name: EIA IEO API
  slug: eia-ieo-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Access to International Data
  name: EIA INTL API
  slug: eia-intl-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Access to Natural Gas Data
  name: EIA NG API
  slug: eia-ng-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Access to Petroleum Data from the U.S. Energy Information Administration - crude oil and petroleum product supply, refinery inputs, capacity and operations, field production of crude oil, stocks, impo
  name: EIA PET API
  slug: eia-pet-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Access to Nuclear Outages Data
  name: EIA NUC STATUS API
  slug: eia-nuc-status-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Available EIA API Datasets
  name: EIA Root API
  slug: eia-root-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Access to Daily Electricity Data
  name: EIA RTO API
  slug: eia-rto-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Access to State Energy Data Systems (SEDS) Data
  name: EIA SEDS API
  slug: eia-seds-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Access to State Electricity Profiles
  name: EIA SEP API
  slug: eia-sep-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Access to Short Term Energy Outlook Data
  name: EIA STEO API
  slug: eia-steo-api
- baseURL: https://api.eia.gov/v2
  baseurl_source: declared
  description: Access to Total Energy Data
  name: EIA TOTAL API
  slug: eia-total-api
artifact_total: 29
collections:
- collection_type: open
  name: EIA APIv2
  slug: open-eia-api-v2
common:
- group: build
  href: https://artifacts.apis.io/eia/packages/eia-packages.yml
  title: ''
  type: SDKs
  url: packages/eia-packages.yml
- group: build
  href: https://artifacts.apis.io/eia/packages/eia-packages.yml
  title: ''
  type: Packages
  url: packages/eia-packages.yml
- group: other
  title: ''
  type: X-Coverage
  url: https://api.eia.gov/openapi.json
- group: design
  href: https://artifacts.apis.io/eia/rules/eia-rules.yml
  title: ''
  type: Spectral
  url: rules/eia-rules.yml
- group: design
  href: https://artifacts.apis.io/eia/json-ld/eia-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/eia-context.jsonld
- group: design
  href: https://artifacts.apis.io/eia/vocabulary/eia-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eia-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/eia/mcp/eia-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/eia-mcp.yml
- group: other
  href: https://artifacts.apis.io/eia/hosts/eia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eia-hosts.yml
- group: other
  href: https://artifacts.apis.io/eia/vendors/eia-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eia-vendors.yml
- group: other
  href: https://artifacts.apis.io/eia/capabilities/eia-capability-edges.yml
  title: EIA Business Capability Map
  type: CapabilityMap
  url: capabilities/eia-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/eia/agentic-access/eia-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eia-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/eia/security/eia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eia-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/eia/authentication/eia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eia-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.eia.gov
- group: start
  title: ''
  type: Portal
  url: https://www.eia.gov/opendata/
- group: docs
  title: ''
  type: Documentation
  url: https://www.eia.gov/opendata/documentation.php
- group: start
  title: ''
  type: SignUp
  url: https://www.eia.gov/opendata/register.php
- group: start
  title: ''
  type: Console
  url: https://www.eia.gov/opendata/browser/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eia.gov/about/privacy_security_policy.php
- group: build
  title: EIAgov - a GitHub USER account, not an organization; 4 public repos (NEMS, BlueSky, dash-benchmark, EIAgov). No API client libraries or SDKs published.
  type: GitHubOrganization
  url: https://github.com/EIAgov
- group: other
  title: DOE Project Open Data catalog - 342 of its 483 datasets are published by EIA
  type: DataCatalog
  url: https://www.energy.gov/data.json
- group: build
  title: ''
  type: Tools
  url: https://www.eia.gov/tools/
- group: docs
  title: EIA Excel Add-in - spreadsheet client for APIv2
  type: Documentation
  url: https://www.eia.gov/opendata/excel/
- group: docs
  title: Hourly Electric Grid Monitor - web tool over the /v2/electricity/rto routes
  type: Documentation
  url: https://www.eia.gov/electricity/gridmonitor/
- group: docs
  title: Wholesale Electricity Markets - link hub to the seven ISO/RTO data surfaces, not an EIA API
  type: Documentation
  url: https://www.eia.gov/electricity/wholesalemarkets/
- group: docs
  title: EIA survey forms - the mandatory industry reporting that feeds every API route
  type: Documentation
  url: https://www.eia.gov/survey/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.eia.gov/opendata/
- group: docs
  title: Opendata Query Browser - point-and-click reference over every route
  type: APIReference
  url: https://www.eia.gov/opendata/browser/
- group: start
  title: API Technical Documentation - guided walkthrough from first call to paginated query
  type: GettingStarted
  url: https://www.eia.gov/opendata/documentation.php
- group: operate
  title: Open Data FAQs; developer@eia.gov for key delivery issues
  type: Support
  url: https://www.eia.gov/opendata/faqs.php
- group: operate
  title: EIA Contact Us
  type: HelpCenter
  url: https://www.eia.gov/about/contact/
- group: company
  title: Today in Energy - EIA daily analysis series
  type: Blog
  url: https://www.eia.gov/todayinenergy/
- group: commercial
  title: API Terms of Service Agreement, published inline on the registration form
  type: TermsOfService
  url: https://www.eia.gov/opendata/register.php
- group: other
  title: No first-party SDK on any registry; community Python/R clients and the first-party Excel add-in
  type: Copyright
  url: https://www.eia.gov/about/copyrights_reuse.php
- group: agent
  href: https://artifacts.apis.io/eia/well-known/eia-well-known.yml
  title: Probe record - no /.well-known/ documents are served on either host
  type: WellKnown
  url: well-known/eia-well-known.yml
- group: agent
  href: https://artifacts.apis.io/eia/mcp/eia-mcp.yml
  title: No first-party MCP server; two community stdio servers over APIv2, plus a derived candidate tool set
  type: MCPServer
  url: mcp/eia-mcp.yml
- group: build
  href: https://artifacts.apis.io/eia/mcp/eia-tool-crosswalk.yml
  title: MCP tools bound to backing OpenAPI operations
  type: ToolCrosswalk
  url: mcp/eia-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/eia/overlays/eia-api-v2-overlay.yaml
  title: API Evangelist enhancements over the published OpenAPI
  type: Overlay
  url: overlays/eia-api-v2-overlay.yaml
- group: design
  href: https://artifacts.apis.io/eia/conformance/eia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eia-conformance.yml
- group: design
  href: https://artifacts.apis.io/eia/errors/eia-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eia-problem-types.yml
- group: design
  href: https://artifacts.apis.io/eia/lifecycle/eia-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/eia-lifecycle.yml
- group: operate
  title: APIv1 deprecation and migration - communicated in the FAQ and technical documentation; EIA publishes no general deprecation policy and no Sunset headers
  type: Deprecation
  url: https://www.eia.gov/opendata/faqs.php
- group: design
  href: https://artifacts.apis.io/eia/conventions/eia-conventions.yml
  title: ''
  type: Conventions
  url: conventions/eia-conventions.yml
- group: operate
  title: APIv2 Patch Notes - dated release notes through v2.1.12 (March 2026)
  type: ChangeLog
  url: https://www.eia.gov/opendata/documentation.php
- group: operate
  href: https://artifacts.apis.io/eia/changelog/eia-changelog.yml
  title: Structured changelog, all 15 published releases
  type: ChangeLog
  url: changelog/eia-changelog.yml
- group: design
  href: https://artifacts.apis.io/eia/components/eia-components.yml
  title: Embeddable chart widget, Excel/Sheets add-ins, hosted query browser
  type: Components
  url: components/eia-components.yml
- group: design
  href: https://artifacts.apis.io/eia/data-model/eia-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eia-data-model.yml
- group: build
  href: https://artifacts.apis.io/eia/examples/eia-api-v2-examples.yml
  title: ''
  type: Examples
  url: examples/eia-api-v2-examples.yml
- group: operate
  href: https://artifacts.apis.io/eia/rate-limits/eia-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/eia-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/eia/security/eia-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/eia-vulnerability-disclosure.yml
- group: auth
  title: DOE Vulnerability Disclosure Program - DOE O 205.1D Attachment 2, linked from every eia.gov page footer
  type: Security
  url: https://www.energy.gov/cio/articles/vulnerability-disclosure-policy
- group: agent
  href: https://artifacts.apis.io/eia/skills/_index.yml
  title: Three generated agent skills grounded in verified APIv2 paths
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/eia/terms/eia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eia/privacy/eia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eia-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/eia/deprecation/eia-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/eia-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/eia/eligibility/eia-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eia-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/eia/data-license/eia-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eia-data-license.yml
- group: company
  title: ''
  type: Blog
  url: https://www.eia.gov/rss/todayinenergy.xml
- group: docs
  title: EIA Developer Resources
  type: Documentation
  url: https://www.eia.gov/developer/
coverage:
  checked: '2026-11-09'
  detail: API endpoints require an API key which is only obtainable via a registration form.
  evidence:
  - status: 403
    url: https://api.eia.gov/openapi.json
  reason: auth-required
  state: gated
created: '2026-07-27'
description: The U.S. Energy Information Administration (EIA) is the independent statistical and analytical agency within the U.S. Department of Energy, created by the Department of Energy Organization Act of 1977, that collects, analyzes, and disseminates energy information for the United States. EIA sits at the measurement layer of the American energy value chain rather than the operating layer - it does not generate, transmit, distribute, or retail energy, and it does not regulate anyone. Instead it compels the industry to report through mandatory survey forms (EIA-860, EIA-861, EIA-923, EIA-176, EIA-914, EIA-930 and dozens more) and then publishes the result as the reference statistics for electricity, natural gas, petroleum, coal, nuclear, renewables, emissions, and international energy. EIA's API posture is the strongest of any organization in this sector and a genuine benchmark for government data anywhere. The Open Data APIv2 at api.eia.gov/v2 is a fully RESTful, self-documenting,
  hierarchically routed API covering more than two million time series, described by a real downloadable OpenAPI 3.0.0 contract carrying 225 paths and 278 operations, opened by a free API key that is emailed automatically from a public registration form with no review, no accreditation, and no licence to sign. A companion bulk download facility at api.eia.gov/bulk serves the same data as manifest-indexed zip archives and requires no key at all. The split that defines this sector is absolute here. EIA's market, system, and grid data is wide open - hourly balancing-authority demand and interchange, wholesale and spot prices, generator-level capacity and operations - while EIA publishes no consumer energy data API of any kind. There is no Green Button, no ESPI, no Download My Data, no Connect My Data, no consent flow, and no customer usage or billing endpoint, because individual customer data is never collected by EIA in the first place; its surveys arrive already aggregated from utilities
  and are further protected by statutory confidentiality. EIA is therefore the clearest instance of the recurring finding in this series - a federal data agency that publishes a far better documented, far more accessible API than the regulated utilities whose numbers it reports.
image: https://www.eia.gov/global/images/logos/eia_logo_print.png
jsonld:
- class_count: 18
  name: Eia Context
  property_count: 31
  slug: eia-context
layout: provider
modified: '2026-07-27'
name: EIA
nav: Providers
network: true
overview: 'EIA publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including AEO API, COAL API, CRUD IMPORTS API, and 15 more. Tagged areas include Energy, United States, Energy Markets, Electricity, and Natural Gas.


  The EIA catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  EIA''s developer surface includes authentication, developer portal, documentation, signup flow, developer console, tooling, API reference, and 52 more developer resources.'
random_paper: 23
rate_limits:
- limit_count: 3
  name: EIA Rate Limits
  slug: eia-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: EIA API Rules
  rule_count: 51
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 7
  slug: eia-rules
score:
  band: strong
  composite: 57.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.07
      facet: regulatory
      mean: 13.2
      score: 27.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.68
  coverage:
    artifact_dirs: 42
    catalog_earned: 65.8
    catalog_earned_first_party: 12.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 59.3
    developer_ergonomics: 71.5
    discoverability: 75.0
    operational_transparency: 69.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 57.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: third-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 27.0
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/eia/eia-2026-08-07T164749.png
security:
- kind: authentication
  name: EIA Authentication
  slug: eia-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: EIA Domain Security
  slug: eia-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: EIA Vulnerability Disclosure
  slug: eia-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: Bulk-download EIA datasets without an API key
  slug: eia-bulk-download
- name: discover-and-query-an-eia-dataset
  slug: eia-discover-and-query-a-dataset
- name: pull-hourly-grid-operating-data-from-eia
  slug: eia-hourly-grid-operating-data
slug: eia
tags:
- Energy
- United States
- Energy Markets
- Electricity
- Natural Gas
- Petroleum
- Coal
- Nuclear
- Renewables
- Grid
- Emissions
- Government
- Open Data
- Energy Statistics
- Federal Government
- Data
- Statistics
- Power Generation
website: https://www.eia.gov
---
