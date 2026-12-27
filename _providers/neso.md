---
access_model:
  confidence: high
  label: Free - Open, no registration
  onboarding: open
  pricing: free
  public: true
  source:
  - probe
  trial: false
  try_now: true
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: National Energy System Operator (NESO) Agentic Access
  operation_count: 9
  slug: neso-agentic-access
  summary_line: 9 operations
api_count: 1
apis:
- description: The official Carbon Intensity API for Great Britain, developed by NESO, giving national and regional carbon intensity of GB electricity - actual, forecast up to 96+ hours ahead, half-hourly generation
  name: Carbon Intensity API
  slug: neso-carbon-intensity-api
- baseURL: https://api.neso.energy/api/3/action
  baseurl_source: declared
  description: Query tabular data with filters or PostgreSQL-style SQL.
  name: National Energy System Operator (NESO) Datastore API
  phrasing_intents:
  - id: datastoreSearch
    intent: Query tabular datastore records
    question: How do I query tabular data from a datastore resource?
  - id: datastoreSearchSql
    intent: Query the datastore with SQL
    question: Can I run a PostgreSQL SQL query against the datastore?
  phrasing_ops: 2
  slug: neso-datastore-api
- baseURL: https://api.neso.energy/api/3/action
  baseurl_source: declared
  conformant_ops: 3
  description: Discovery endpoints for organizations, datasets, and tags.
  name: National Energy System Operator (NESO) Discovery API
  phrasing_intents:
  - id: organizationList
    intent: List data groups on the NESO Data Portal
    question: Which data groups are available on the NESO Data Portal?
  - id: packageList
    intent: List datasets on the NESO Data Portal
    question: What datasets are available on the NESO Data Portal?
  - id: tagList
    intent: List tags on the NESO Data Portal
    question: Which tags are used on the NESO Data Portal?
  phrasing_ops: 3
  slug: neso-discovery-api
- baseURL: https://api.neso.energy/api/3/action
  baseurl_source: declared
  description: Retrieve metadata for datasets and resources.
  name: National Energy System Operator (NESO) Metadata API
  phrasing_intents:
  - id: packageShow
    intent: Get a dataset's details
    question: What are the details of a dataset on the NESO Data Portal?
  - id: resourceShow
    intent: Get a resource's metadata
    question: When was a particular data resource last modified?
  phrasing_ops: 2
  slug: neso-metadata-api
- baseURL: https://api.neso.energy/api/3/action
  baseurl_source: declared
  description: Search endpoints for datasets and resources.
  name: National Energy System Operator (NESO) Search API
  phrasing_intents:
  - id: packageSearch
    intent: Search energy system datasets
    question: Which wind forecasts and demand predictions are available on the NESO portal?
  - id: resourceSearch
    intent: Search data files
    question: Where can I find the actual data files behind a dataset?
  phrasing_ops: 2
  slug: neso-search-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/neso/agentic-access/neso-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/neso-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/neso/rules/neso-rules.yml
  title: ''
  type: Spectral
  url: rules/neso-rules.yml
- group: design
  href: https://artifacts.apis.io/neso/json-ld/neso-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/neso-context.jsonld
- group: design
  href: https://artifacts.apis.io/neso/vocabulary/neso-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/neso-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/neso/lifecycle/neso-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/neso-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/neso/overlays/neso-datastore-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/neso-datastore-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/neso/hosts/neso-hosts.yml
  title: ''
  type: Hosts
  url: hosts/neso-hosts.yml
- group: other
  href: https://artifacts.apis.io/neso/vendors/neso-vendors.yml
  title: ''
  type: Vendors
  url: vendors/neso-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://api.neso.energy/user/login
- group: other
  href: https://artifacts.apis.io/neso/capabilities/neso-capability-edges.yml
  title: National Energy System Operator (NESO) Business Capability Map
  type: CapabilityMap
  url: capabilities/neso-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/carbon-intensity/api-definitions/issues
- group: auth
  href: https://artifacts.apis.io/neso/security/neso-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/neso-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.neso.energy/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/neso/well-known/neso-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/neso-security.txt
- group: auth
  href: https://artifacts.apis.io/neso/security/neso-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neso-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/neso/well-known/neso-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/neso-well-known.yml
- group: auth
  href: https://artifacts.apis.io/neso/authentication/neso-authentication.yml
  title: ''
  type: Authentication
  url: authentication/neso-authentication.yml
- group: design
  href: https://artifacts.apis.io/neso/conventions/neso-conventions.yml
  title: ''
  type: Conventions
  url: conventions/neso-conventions.yml
- group: operate
  href: https://artifacts.apis.io/neso/rate-limits/neso-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/neso-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/neso/errors/neso-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/neso-error-codes.yml
- group: design
  href: https://artifacts.apis.io/neso/lifecycle/neso-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/neso-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/neso/conformance/neso-conformance.yml
  title: ''
  type: Conformance
  url: conformance/neso-conformance.yml
- group: design
  href: https://artifacts.apis.io/neso/data-model/neso-data-model.yml
  title: ''
  type: DataModel
  url: data-model/neso-data-model.yml
- group: agent
  href: https://artifacts.apis.io/neso/mcp/neso-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/neso-mcp.yml
- group: agent
  href: https://artifacts.apis.io/neso/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://www.neso.energy/
- group: docs
  title: ''
  type: Documentation
  url: https://www.neso.energy/data-portal/api-guidance
- group: start
  title: ''
  type: Portal
  url: https://www.neso.energy/data-portal
- group: docs
  title: ''
  type: APIReference
  url: https://carbon-intensity.github.io/api-definitions/
- group: other
  title: ''
  type: Licensing
  url: https://www.neso.energy/data-portal/neso-open-licence
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.neso.energy/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.neso.energy/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.neso.energy/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/carbon-intensity
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/neso-energy
- group: company
  title: ''
  type: BlogRSS
  url: https://www.neso.energy/rss.xml
- group: company
  title: ''
  type: News
  url: https://www.neso.energy/news
- group: commercial
  href: https://artifacts.apis.io/neso/terms/neso-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/neso-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/neso/privacy/neso-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/neso-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/neso/eligibility/neso-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/neso-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/neso/ai-preferences/neso-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/neso-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/neso/data-license/neso-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/neso-data-license.yml
created: '2026-07-27'
description: The National Energy System Operator (NESO) is Great Britain's publicly owned, operationally independent electricity system operator and whole-energy system planner, created on 1 October 2024 when the UK government purchased National Grid Electricity System Operator Limited and folded in gas system planning from National Gas Transmission. NESO balances the GB electricity system in real time, runs the connections queue, publishes Future Energy Scenarios, and sits at the centre of the value chain between generators, interconnectors, transmission and distribution networks, and suppliers. Its API posture is the sector's classic split, and NESO lands firmly on the open side of that split. Market and system data is genuinely open and anonymous - the NESO Data Portal exposes 128 datasets over a public CKAN API at api.neso.energy with no key, no account and no application, all under the permissive NESO Open Data Licence, and the Carbon Intensity API for Great Britain that NESO develops
  is one of the most openly consumed public energy APIs in the world. There is no consumer data surface at all, and none is expected, because NESO holds no retail customer relationships, Britain has no consumer energy data-portability mandate comparable to the Australian Consumer Data Right, and smart-meter consumption data travels through the licensed Smart DCC monopoly rather than through the system operator. NESO's open-data obligation comes from Ofgem's Data Best Practice Guidance embedded in its RIIO-2 licence, and unlike most of the sector that obligation is visibly implemented rather than merely claimed.
image: https://www.neso.energy/themes/custom/neso_theme/logo.svg
json_schemas:
- name: CkanResponse
  property_count: 3
  slug: neso-ckan-response
jsonld:
- class_count: 1
  name: Neso Context
  property_count: 3
  slug: neso-context
layout: provider
modified: '2026-07-27'
name: National Energy System Operator (NESO)
nav: Providers
network: true
overview: 'National Energy System Operator (NESO) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Datastore API, Discovery API, Metadata API, and 2 more. Tagged areas include Energy, United Kingdom, Electricity, Energy Markets, and Grid.


  The National Energy System Operator (NESO) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  National Energy System Operator (NESO)''s developer surface includes authentication, documentation, developer portal, API reference, support, product news, and 36 more developer resources.'
random_paper: 37
rate_limits:
- limit_count: 3
  name: National Energy System Operator (NESO) Rate Limits
  slug: neso-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: National Energy System Operator (NESO) API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: neso-rules
score:
  band: developing
  composite: 46.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.01
      facet: regulatory
      mean: 13.2
      score: 26.6
      weight: 0.15
    base: 44.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.79
  coverage:
    artifact_dirs: 39
    catalog_earned: 65.2
    catalog_earned_first_party: 12.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 55.0
    developer_ergonomics: 43.6
    discoverability: 67.9
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 46.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 26.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/neso/neso-2026-08-07T184913.png
security:
- kind: authentication
  name: National Energy System Operator (NESO) Authentication
  slug: neso-authentication
  summary_line: none · 1 scheme
- kind: domain-security
  name: National Energy System Operator (NESO) Domain Security
  slug: neso-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: National Energy System Operator (NESO) Vulnerability Disclosure
  slug: neso-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 4
skills:
- name: Read and forecast GB carbon intensity
  slug: neso-carbon-intensity-forecast
  url: https://artifacts.apis.io/neso/skills/neso-carbon-intensity-forecast.md
- name: run-sql-analytics-against-a-neso-data-file
  slug: neso-datastore-sql-analytics
  url: https://artifacts.apis.io/neso/skills/neso-datastore-sql-analytics.md
- name: find-and-query-a-neso-data-portal-dataset
  slug: neso-find-and-query-a-dataset
  url: https://artifacts.apis.io/neso/skills/neso-find-and-query-a-dataset.md
- name: Get regional GB carbon intensity by postcode or DNO region
  slug: neso-regional-carbon-by-location
  url: https://artifacts.apis.io/neso/skills/neso-regional-carbon-by-location.md
slug: neso
tags:
- Energy
- United Kingdom
- Electricity
- Energy Markets
- Grid
- Open Data
- Carbon
- Renewables
- Gas
- Demand Response
- Carbon Intensity
website: https://www.neso.energy/
---
