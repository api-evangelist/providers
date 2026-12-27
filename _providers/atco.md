---
access_model:
  confidence: high
  label: Free · Anonymous, no signup (open grid data only)
  onboarding: self-serve
  pricing: free
  public: true
  source:
  - documentation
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ATCO Agentic Access
  operation_count: 5
  slug: atco-agentic-access
  summary_line: 5 operations
api_count: 2
apis:
- baseURL: https://services7.arcgis.com/cw2emabghNLkoYlB/arcgis/rest/services/AGO_HostingCapacity/FeatureServer
  baseurl_source: declared
  description: Read-only queries against the hosting capacity feature layer
  name: ATCO Query API
  slug: atco-query-api
- baseURL: https://services7.arcgis.com/cw2emabghNLkoYlB/arcgis/rest/services/AGO_HostingCapacity/FeatureServer
  baseurl_source: declared
  description: Feature service and feature layer metadata
  name: ATCO Service API
  slug: atco-service-api
arazzos:
- description: Go from ATCO Electric's whole Alberta distribution grid to a small, mapped shortlist of the feeder segments with the most DER hosting capacity, without ever pulling all 880,623 features.
  name: ATCO Electric DER siting shortlist
  slug: atco-der-siting-shortlist
artifact_total: 12
collections:
- collection_type: open
  name: API Collection
  slug: open-atco-electric-hosting-capacity-featureserver
- collection_type: open
  name: API Collection
  slug: open-atco-electric-hosting-capacity-layer-0
- collection_type: open
  name: ATCO Electric Hosting Capacity Feature Service
  slug: open-atco-electric-hosting-capacity
common:
- group: other
  href: https://artifacts.apis.io/atco/overlays/atco-electric-hosting-capacity-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/atco-electric-hosting-capacity-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/atco/agentic-access/atco-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/atco-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/atco/security/atco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atco-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/atco/authentication/atco-authentication.yml
  title: Authentication profile — anonymous, no credential of any kind
  type: Authentication
  url: authentication/atco-authentication.yml
- group: design
  href: https://artifacts.apis.io/atco/conventions/atco-conventions.yml
  title: ''
  type: Conventions
  url: conventions/atco-conventions.yml
- group: design
  href: https://artifacts.apis.io/atco/lifecycle/atco-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/atco-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/atco/conformance/atco-conformance.yml
  title: ''
  type: Conformance
  url: conformance/atco-conformance.yml
- group: agent
  href: https://artifacts.apis.io/atco/well-known/atco-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/atco-well-known.yml
- group: agent
  href: https://artifacts.apis.io/atco/llms/atco-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atco-llms.txt
- group: agent
  href: https://artifacts.apis.io/atco/mcp/atco-mcp.yml
  title: Candidate MCP tool set (derived — ATCO publishes no MCP server)
  type: X-MCPServerCandidate
  url: mcp/atco-mcp.yml
- group: build
  href: https://artifacts.apis.io/atco/mcp/atco-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/atco-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/atco/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://www.atco.com/
- group: company
  title: ''
  type: About
  url: https://www.atco.com/en-ca/about-us.html
- group: company
  title: ''
  type: Website
  url: https://electric.atco.com/en-ca.html
- group: company
  title: ''
  type: Website
  url: https://gas.atco.com/en-ca.html
- group: company
  title: ''
  type: Website
  url: https://www.atcoenergy.com/
- group: other
  title: ''
  type: SignIn
  url: https://store.atco.com/ccrz__CCSiteLogin
- group: start
  title: ''
  type: Login
  url: https://store.atco.com/ccrz__CCSiteLogin
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.atco.com/en-ca/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.atco.com/en-ca/terms-of-use.html
- group: operate
  title: General ATCO contact — there is no developer support channel
  type: Support
  url: https://www.atco.com/en-ca/about-us/contact.html
- group: company
  title: ''
  type: News
  url: https://www.atco.com/en-ca/about-us/news.html
- group: company
  title: ''
  type: Investors
  url: https://www.atco.com/en-ca/investors.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/atco-group
- group: other
  title: ''
  type: Regulator
  url: https://www.auc.ab.ca/
- group: other
  title: ''
  type: Regulator
  url: https://www.aeso.ca/
- group: commercial
  href: https://artifacts.apis.io/atco/terms/atco-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/atco-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/atco/eligibility/atco-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/atco-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/atco/data-license/atco-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/atco-data-license.yml
created: '2026-07-27'
description: 'ATCO Ltd. (TSX: ACO.X) is a Calgary, Alberta diversified global corporation and the controlling shareholder of Canadian Utilities Limited, through which it runs the regulated energy businesses that make it one of western Canada''s largest utility groups. It sits across several tiers of the value chain at once: ATCO Electric owns and operates electricity transmission and distribution across Alberta, ATCO Gas and ATCO Pipelines distribute and transmit natural gas in the province, ATCO EnPower builds storage, renewables and hydrogen assets, ATCO Australia operates gas distribution infrastructure in Western Australia, and ATCO Energy is a competitive retailer selling electricity, natural gas and home services to Alberta customers. Its API posture is the mirror image of the Ontario utilities: no consumer energy data mandate reaches it at all. Alberta has no Green Button regulation, ATCO is not on the Green Button Alliance member list, and it does not appear in the public Australian
  CDR energy data holder register — so there is no consumer data API, and a customer''s usage and billing data lives only behind the My Account login on a Salesforce commerce portal. What ATCO does publish, unmandated and without any signup at all, is real open grid data: ATCO Electric''s DER hosting capacity map is served from a public, anonymously queryable Esri ArcGIS REST feature service carrying 880,623 feeder segment features, linked directly from ATCO Electric''s own micro-generation and grid-connection pages. Open grid data, closed consumer data, no developer portal, and no OpenAPI anywhere on the estate.'
image: https://www.atco.com/favicon.ico
layout: provider
modified: '2026-07-27'
name: ATCO
nav: Providers
network: true
overview: 'ATCO is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Query API and Service API. Tagged areas include Energy, Canada, Utilities, Electricity, and Gas.


  The ATCO catalog on APIs.io includes 1 Spectral governance ruleset.


  ATCO''s developer surface includes authentication, support, product news, and 27 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: ATCO API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: atco-rules
score:
  band: thin
  composite: 32.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 13.2
      score: 16.7
      weight: 0.15
    base: 31.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.28
  coverage:
    artifact_dirs: 26
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 52.2
    contract_governance: 18.2
    contract_quality: 19.1
    developer_ergonomics: 34.3
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 32.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/atco/atco-2026-08-07T161823.png
security:
- kind: authentication
  name: ATCO Authentication
  slug: atco-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: ATCO Domain Security
  slug: atco-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Map ATCO Electric DER capacity hotspots for site selection
  slug: atco-map-der-capacity-hotspots
  url: https://artifacts.apis.io/atco/skills/atco-map-der-capacity-hotspots.md
- name: Query ATCO Electric DER hosting capacity
  slug: atco-query-hosting-capacity
  url: https://artifacts.apis.io/atco/skills/atco-query-hosting-capacity.md
slug: atco
tags:
- Energy
- Canada
- Utilities
- Electricity
- Gas
- Grid
- Distribution
- Transmission
- DER
- Solar
- Renewables
- Open Data
- Geospatial
- Alberta
website: https://www.atco.com/
---
