---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 25.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Ontario Energy Board Agentic Access
  operation_count: 38
  slug: ontario-energy-board-agentic-access
  summary_line: 38 operations
api_count: 2
apis:
- baseURL: https://www.oeb.ca
  baseurl_source: spec
  description: 'OEB Open Data dataset landing page: https://www.oeb.ca/open-data/applications-oeb'
  name: Ontario Energy Board Applications before the OEB API
  slug: ontario-energy-board-applications-before-the-oeb-api
- baseURL: https://www.oeb.ca
  baseurl_source: spec
  description: 'OEB Open Data dataset landing page: https://www.oeb.ca/open-data/current-electricity-rates-general-service-50-kw-rate-class'
  name: Ontario Energy Board Current Electricity Rates (General Service < 50 kW Rate Class) API
  slug: ontario-energy-board-current-electricity-rates-general-service-50-kw-rate-class-api
- baseURL: https://www.oeb.ca
  baseurl_source: spec
  description: 'OEB Open Data dataset landing page: https://www.oeb.ca/open-data/current-electricity-rates-residential-rate-class'
  name: Ontario Energy Board Current Electricity Rates (Residential Rate Class) API
  slug: ontario-energy-board-current-electricity-rates-residential-rate-class-api
- baseURL: https://www.oeb.ca
  baseurl_source: spec
  description: 'OEB Open Data dataset landing page: https://www.oeb.ca/open-data/current-natural-gas-rates-residential-rate-classes'
  name: Ontario Energy Board Current Natural Gas Rates (Residential Rate Classes) API
  slug: ontario-energy-board-current-natural-gas-rates-residential-rate-classes-api
- baseURL: https://www.oeb.ca
  baseurl_source: spec
  description: 'OEB Open Data dataset landing page: https://www.oeb.ca/open-data/electricity-and-natural-gas-distributors-service-areas'
  name: Ontario Energy Board Electricity and Natural Gas Distributors - Service Areas API
  slug: ontario-energy-board-electricity-and-natural-gas-distributors-service-areas-api
- baseURL: https://www.oeb.ca
  baseurl_source: spec
  description: 'OEB Open Data dataset landing page: https://www.oeb.ca/open-data/electricity-distributor-complaints-received-oeb'
  name: Ontario Energy Board Electricity Distributor Complaints Received by the OEB API
  slug: ontario-energy-board-electricity-distributor-complaints-received-by-the-oeb-api
- baseURL: https://www.oeb.ca
  baseurl_source: spec
  description: 'OEB Open Data dataset landing page: https://www.oeb.ca/open-data/electricity-distributor-performance-scorecard'
  name: Ontario Energy Board Electricity Distributor Performance – Scorecard API
  slug: ontario-energy-board-electricity-distributor-performance-scorecard-api
- baseURL: https://www.oeb.ca
  baseurl_source: spec
  description: 'OEB Open Data dataset landing page: https://www.oeb.ca/open-data/electricity-reporting-record-keeping-requirements-rrr-section-2142-system-reliability'
  name: 'Ontario Energy Board Electricity Reporting & Record Keeping Requirements (RRR): Section ... API'
  slug: ontario-energy-board-electricity-reporting-record-keeping-requirements-rrr-section-api
- baseURL: https://www.oeb.ca
  baseurl_source: spec
  description: 'OEB Open Data dataset landing page: https://www.oeb.ca/open-data/historical-regulated-price-plan-electricity-rates'
  name: Ontario Energy Board Historical Regulated Price Plan Electricity Rates API
  slug: ontario-energy-board-historical-regulated-price-plan-electricity-rates-api
- baseURL: https://www.oeb.ca
  baseurl_source: spec
  description: 'OEB Open Data dataset landing page: https://www.oeb.ca/open-data/licensed-market-participants'
  name: Ontario Energy Board Licensed Market Participants API
  slug: ontario-energy-board-licensed-market-participants-api
- baseURL: https://www.rds.oeb.ca/CMWebDrawer
  baseurl_source: declared
  description: Search and retrieve records (filings, decisions, orders, licences, correspondence) in the OEB case record.
  name: Ontario Energy Board Records API
  slug: ontario-energy-board-records-api
- baseURL: https://www.rds.oeb.ca/CMWebDrawer
  baseurl_source: declared
  conformant_ops: 0
  description: The machine-readable query vocabulary the RDS search form itself loads.
  name: Ontario Energy Board Search Metadata API
  slug: ontario-energy-board-search-metadata-api
artifact_total: 27
collections:
- collection_type: open
  name: OEB Open Data
  slug: open-ontario-energy-board-open-data
- collection_type: open
  name: OEB Regulatory Document Search (RDS)
  slug: open-ontario-energy-board-rds
common:
- group: other
  href: https://artifacts.apis.io/ontario-energy-board/vendors/ontario-energy-board-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ontario-energy-board-vendors.yml
- group: agent
  href: https://artifacts.apis.io/ontario-energy-board/agentic-access/ontario-energy-board-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ontario-energy-board-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/ontario-energy-board/plans/ontario-energy-board-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ontario-energy-board-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ontario-energy-board/rules/ontario-energy-board-rules.yml
  title: ''
  type: Spectral
  url: rules/ontario-energy-board-rules.yml
- group: design
  href: https://artifacts.apis.io/ontario-energy-board/json-ld/ontario-energy-board-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ontario-energy-board-context.jsonld
- group: design
  href: https://artifacts.apis.io/ontario-energy-board/vocabulary/ontario-energy-board-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ontario-energy-board-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/ontario-energy-board/hosts/ontario-energy-board-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ontario-energy-board-hosts.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.ontario.ca/frontend/overview/quick-start-guide
- group: other
  href: https://artifacts.apis.io/ontario-energy-board/capabilities/ontario-energy-board-capability-edges.yml
  title: Ontario Energy Board Business Capability Map
  type: X-CapabilityMap
  url: capabilities/ontario-energy-board-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/ontario-energy-board/overlays/ontario-energy-board-open-data-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ontario-energy-board-open-data-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ontario-energy-board/skills/ontario-energy-board-pull-open-data.md
  title: ''
  type: AgentSkill
  url: skills/ontario-energy-board-pull-open-data.md
- group: other
  href: https://artifacts.apis.io/ontario-energy-board/overlays/ontario-energy-board-rds-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ontario-energy-board-rds-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ontario-energy-board/skills/ontario-energy-board-track-case-filings.md
  title: ''
  type: AgentSkill
  url: skills/ontario-energy-board-track-case-filings.md
- group: agent
  href: https://artifacts.apis.io/ontario-energy-board/skills/ontario-energy-board-verify-green-button-mandate.md
  title: ''
  type: AgentSkill
  url: skills/ontario-energy-board-verify-green-button-mandate.md
- group: agent
  href: https://artifacts.apis.io/ontario-energy-board/mcp/ontario-energy-board-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ontario-energy-board-mcp.yml
- group: auth
  href: https://artifacts.apis.io/ontario-energy-board/security/ontario-energy-board-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ontario-energy-board-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.oeb.ca/
- group: docs
  title: ''
  type: Documentation
  url: https://www.oeb.ca/open-data
- group: start
  title: ''
  type: Portal
  url: https://www.oeb.ca/open-data
- group: commercial
  title: ''
  type: ContentLicense
  url: https://www.ontario.ca/page/open-government-licence-ontario
- group: docs
  title: ''
  type: Reference
  url: https://www.oeb.ca/green-button
- group: docs
  title: ''
  type: Reference
  url: https://www.oeb.ca/consultations-and-projects/policy-initiatives-and-consultations/green-button-implementation
- group: docs
  title: ''
  type: Reference
  url: https://www.oeb.ca/consultations-and-projects/policy-initiatives-and-consultations/green-button-industry-led-working
- group: docs
  title: ''
  type: Reference
  url: https://www.oeb.ca/sites/default/files/Green-Button-implementation-status-summary.pdf
- group: docs
  title: ''
  type: Reference
  url: https://www.oeb.ca/ontarios-energy-sector/list-licensed-companies
- group: docs
  title: ''
  type: Reference
  url: https://www.oeb.ca/ontarios-energy-sector/performance-assessment/interactive-dashboards
- group: operate
  title: ''
  type: Support
  url: https://www.oeb.ca/contact-ontario-energy-board
- group: company
  title: ''
  type: Blog
  url: https://www.oeb.ca/newsroom
- group: docs
  title: ''
  type: Reference
  url: https://www.oeb.ca/about-oeb/mission-and-mandate
- group: design
  href: https://artifacts.apis.io/ontario-energy-board/conventions/ontario-energy-board-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ontario-energy-board-conventions.yml
- group: design
  href: https://artifacts.apis.io/ontario-energy-board/conformance/ontario-energy-board-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ontario-energy-board-conformance.yml
- group: design
  href: https://artifacts.apis.io/ontario-energy-board/lifecycle/ontario-energy-board-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ontario-energy-board-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/ontario-energy-board/changelog/ontario-energy-board-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ontario-energy-board-changelog.yml
- group: design
  href: https://artifacts.apis.io/ontario-energy-board/errors/ontario-energy-board-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ontario-energy-board-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ontario-energy-board/data-model/ontario-energy-board-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ontario-energy-board-data-model.yml
- group: design
  href: https://artifacts.apis.io/ontario-energy-board/vocabulary/ontario-energy-board-rds-search-clauses.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ontario-energy-board-rds-search-clauses.yml
- group: agent
  href: https://artifacts.apis.io/ontario-energy-board/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oeb.ca/legal-privacy-statements
- group: other
  title: ''
  type: Accessibility
  url: https://www.oeb.ca/accessibility-ontario-energy-board
- group: docs
  title: ''
  type: Reference
  url: https://www.oeb.ca/sites/default/files/Open-Data-Guide-XML-Excel-20221215.pdf
- group: other
  href: https://artifacts.apis.io/ontario-energy-board/privacy/ontario-energy-board-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ontario-energy-board-privacy-policy.yml
coverage:
  checked: '2026-12-23'
  detail: Provider offers open data pages but no machine‑readable API contract was found.
  evidence:
  - status: 200
    url: https://www.oeb.ca/open-data
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-27'
description: The Ontario Energy Board (OEB) is the independent regulator of Ontario's electricity and natural gas sectors, licensing and rate-regulating roughly 60 electricity distributors, the province's transmitters, storage and generation licensees, unit sub-meter providers, energy retailers and gas marketers, and Enbridge Gas. It sits above the wires-and-pipes layer of Canada's largest provincial energy market — it does not own assets, does not run the wholesale market (that is IESO) and holds no customer meter data — so everything it publishes is regulatory, rate and utility-performance data rather than consumption data. Its API posture is the sharpest consumer-versus-market split this series has recorded in Canada. On market data it is genuinely open — an Open Data programme launched September 2022 under Ontario's Digital and Data Directive publishes 40 datasets - 198 individual files, verified by crawl on 2026-07-27; the programme's own earlier count was 18 - as anonymous, key-free
  XML, XLSX and GIS files under the Open Government Licence – Ontario, covering every open application before the Board (updated daily), current electricity and natural gas rates, distributor service-territory boundaries, the distributor performance scorecard, consumer complaints, and thirteen Reporting and Record-keeping Requirements (RRR) filings series going back to 2015. On consumer data it publishes nothing at all, because it holds nothing — it is instead the supervisor of the consumer-data mandate. Ontario is the only Canadian jurisdiction with a compulsory energy-data-sharing rule — O. Reg. 633/21 (Energy Data) under the Electricity Act, 1998 required rate-regulated electricity and natural gas utilities to implement Green Button Download My Data and Connect My Data to NAESB REQ.21 ESPI v3.3 by 1 November 2023 — and the OEB is the body that ran the consultation (EB-2021-0183), amended the Retail Settlement Code, collected quarterly progress reports and publishes the implementation
  status register naming 54 confirmed distributors and 6 extensions. There is no developer portal, no OpenAPI, no API key and no signup — just files, plus an undocumented but live JSON output on the regulatory document search.
examples:
- key_count: 8
  name: Ontario Energy Board Rds Error 500 Access Denied
  slug: ontario-energy-board-rds-error-500-access-denied
- key_count: 9
  name: Ontario Energy Board Rds Error Unknown Search Method
  slug: ontario-energy-board-rds-error-unknown-search-method
- key_count: 11
  name: Ontario Energy Board Rds Record Search Response
  slug: ontario-energy-board-rds-record-search-response
image: https://www.oeb.ca/themes/de_theme/logo.svg
json_schemas:
- name: OEB RDS record search response
  property_count: 11
  slug: ontario-energy-board-rds-record-search-response
jsonld:
- class_count: 6
  name: Ontario Energy Board Context
  property_count: 30
  slug: ontario-energy-board-context
layout: provider
modified: '2026-07-27'
name: Ontario Energy Board
nav: Providers
network: true
overview: 'Ontario Energy Board publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Applications before the OEB API, Current Electricity Rates (General Service < 50 kW Rate Class) API, Current Electricity Rates (Residential Rate Class) API, and 9 more. Tagged areas include Energy, Canada, Ontario, Utilities, and Electricity.


  The Ontario Energy Board catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ontario Energy Board''s developer surface includes getting-started guide, documentation, developer portal, support, engineering blog, changelog, and 35 more developer resources.'
plans:
- name: Ontario Energy Board Plans Pricing
  plan_count: 1
  slug: ontario-energy-board-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Ontario Energy Board API Rules
  rule_count: 59
  severity_counts:
    error: 51
    hint: 0
    info: 4
    warn: 4
  slug: ontario-energy-board-rules
score:
  band: developing
  composite: 44.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 13.2
      score: 9.8
      weight: 0.15
    base: 44.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.41
  coverage:
    artifact_dirs: 38
    catalog_earned: 65.9
    catalog_earned_first_party: 13.0
    catalog_gap: 49.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.3
  facets:
    access_clarity: 29.8
    contract_governance: 47.0
    contract_quality: 66.3
    developer_ergonomics: 45.9
    discoverability: 57.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 44.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ontario-energy-board/ontario-energy-board-2026-08-07T190420.png
security:
- kind: authentication
  name: Ontario Energy Board Authentication
  slug: ontario-energy-board-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Ontario Energy Board Domain Security
  slug: ontario-energy-board-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: ontario-energy-board-pull-open-data
  slug: ontario-energy-board-pull-open-data
  url: https://artifacts.apis.io/ontario-energy-board/skills/ontario-energy-board-pull-open-data.md
- name: ontario-energy-board-track-case-filings
  slug: ontario-energy-board-track-case-filings
  url: https://artifacts.apis.io/ontario-energy-board/skills/ontario-energy-board-track-case-filings.md
- name: ontario-energy-board-verify-green-button-mandate
  slug: ontario-energy-board-verify-green-button-mandate
  url: https://artifacts.apis.io/ontario-energy-board/skills/ontario-energy-board-verify-green-button-mandate.md
slug: ontario-energy-board
tags:
- Energy
- Canada
- Ontario
- Utilities
- Electricity
- Gas
- Green Button
- Smart Metering
- Energy Markets
- Regulator
- Open Data
- Grid
website: https://www.oeb.ca/
---
