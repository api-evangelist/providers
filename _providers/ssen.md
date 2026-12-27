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
  band: agent-native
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
    error_semantics: verified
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
    pagination_ratio: paginated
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
  score: 38.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Scottish and Southern Electricity Networks Agentic Access
  operation_count: 16
  slug: ssen-agentic-access
  summary_line: 16 operations
api_count: 1
apis:
- description: The public CKAN 2.10.10 Action API behind the SSEN Distribution Data Portal, serving 45 open datasets covering substations, LV feeder smart meter half-hourly usage, the Embedded Capacity Register, fle
  name: SSEN Distribution Data Portal API
  slug: ssen-distribution-data-portal-api
- description: 'Anonymous JSON API behind the SSEN Power Track map, returning planned and unplanned outages on the SSEN Distribution network with fault reference, type, latitude/longitude, estimated restoration time '
  name: SSEN Power Track Real Time Outage API
  slug: ssen-power-track-real-time-outage-api
- description: Near real-time power flow data from SSEN Distribution's EHV, HV and LV networks, drawn from SCADA PowerOn, LV monitoring equipment, the load model forecasting tool, the connectivity model and the Long
  name: SSEN NeRDA (Near Real-time Data Access) API
  slug: ssen-nerda-api
- baseURL: https://data-api.ssen.co.uk/api/3/action
  baseurl_source: declared
  conformant_ops: 2
  description: API to enumerate datasets
  name: Scottish and Southern Electricity Networks Catalog API
  slug: ssen-catalog-api
- baseURL: https://data-api.ssen.co.uk/api/3/action
  baseurl_source: declared
  conformant_ops: 1
  description: API to work on records
  name: Scottish and Southern Electricity Networks Dataset API
  slug: ssen-dataset-api
artifact_total: 15
collections:
- collection_type: open
  name: Explore API
  slug: open-ssen-transmission-opendatasoft-explore-v2
common:
- group: other
  href: https://artifacts.apis.io/ssen/overlays/ssen-transmission-opendatasoft-explore-v2.1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ssen-transmission-opendatasoft-explore-v2.1-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ssen/agentic-access/ssen-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ssen-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ssen/security/ssen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ssen-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ssen/authentication/ssen-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ssen-authentication.yml
- group: design
  href: https://artifacts.apis.io/ssen/conventions/ssen-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ssen-conventions.yml
- group: design
  href: https://artifacts.apis.io/ssen/errors/ssen-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ssen-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/ssen/rate-limits/ssen-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ssen-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/ssen/lifecycle/ssen-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ssen-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ssen/conformance/ssen-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ssen-conformance.yml
- group: design
  href: https://artifacts.apis.io/ssen/data-model/ssen-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ssen-data-model.yml
- group: agent
  href: https://artifacts.apis.io/ssen/well-known/ssen-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ssen-well-known.yml
- group: auth
  href: https://artifacts.apis.io/ssen/well-known/ssen-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ssen-security.txt
- group: auth
  href: https://artifacts.apis.io/ssen/security/ssen-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ssen-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://ssentransmission.opendatasoft.com/.well-known/security.txt
- group: agent
  href: https://artifacts.apis.io/ssen/mcp/ssen-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ssen-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ssen/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/ssen/llms/ssen-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ssen-llms.txt
- group: operate
  title: ''
  type: Roadmap
  url: https://data.ssen.co.uk/@ssen-distribution/ssen-distribution-data-roadmap
- group: start
  title: ''
  type: DeveloperPortal
  url: https://data.ssen.co.uk/
- group: start
  title: ''
  type: GettingStarted
  url: https://raw.githubusercontent.com/datopian/ssen-content/refs/heads/dev/assets/Portal_Guide.pdf
- group: operate
  title: ''
  type: Support
  url: https://www.ssen.co.uk/about-ssen/contact-us/
- group: operate
  title: ''
  type: HelpCenter
  url: https://data.ssen.co.uk/faq
- group: company
  title: ''
  type: Blog
  url: https://www.ssen.co.uk/news-views/
- group: start
  title: ''
  type: SignUp
  url: https://data.ssen.co.uk/auth/signup
- group: start
  title: ''
  type: Login
  url: https://data.ssen.co.uk/auth/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://data.ssen.co.uk/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ssen.co.uk/privacy-notice/
- group: company
  title: ''
  type: Website
  url: https://www.ssen.co.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://data.ssen.co.uk/
- group: start
  title: ''
  type: Portal
  url: https://data.ssen.co.uk/
- group: start
  title: ''
  type: Portal
  url: https://ssentransmission.opendatasoft.com/
- group: start
  title: ''
  type: Portal
  url: https://nerda.ssen.co.uk/
- group: company
  title: ''
  type: Website
  url: https://www.ssen-transmission.co.uk/
- group: company
  title: ''
  type: Website
  url: https://ssen-innovation.co.uk/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ssen
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCUCGdsJ4g3drX9GBvqRH01A
- group: commercial
  href: https://artifacts.apis.io/ssen/terms/ssen-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ssen-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ssen/privacy/ssen-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ssen-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ssen/eligibility/ssen-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ssen-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ssen/data-license/ssen-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ssen-data-license.yml
created: '2026-07-27'
description: Scottish and Southern Electricity Networks (SSEN) is the SSE plc electricity networks business in the United Kingdom, operating the poles-and-wires layer rather than selling energy. SSEN Distribution is the licensed Distribution Network Operator for two GB licence areas — Scottish Hydro Electric Power Distribution (SHEPD) in the north of Scotland and Southern Electric Power Distribution (SEPD) in central southern England — serving over 3.9 million homes and businesses, while SSEN Transmission owns and operates the high-voltage transmission system for the north of Scotland. Its API posture is the classic network-distributor split — grid and market data are genuinely open, consumer data is not offered at all. SSEN runs a CKAN open data portal whose anonymous Action API serves 45 datasets, an anonymous real-time outage API behind Power Track, a key-gated near-real-time power-flow API (NeRDA) covering EHV/HV/LV networks, and an Opendatasoft Explore API over 60 transmission datasets.
  There is no consumer data-portability mandate in Great Britain equivalent to the Australian Consumer Data Right or Ontario's Green Button regulation, and SSEN publishes no API through which a third party can obtain an individual customer's usage or billing data. What Britain mandated instead is infrastructure and disclosure — smart meter traffic runs through the licensed Smart DCC monopoly, and Ofgem's Data Best Practice licence condition under RIIO-ED2 obliges network licensees to treat data assets as Presumed Open subject to Open Data Triage. SSEN implements that obligation visibly — it became the first DNO to publish full smart meter half-hourly consumption data, aggregated to no fewer than five properties per LV feeder, and attaches published Open Data Triage records to its datasets.
image: https://www.ssen.co.uk/apple-touch-icon.png
layout: provider
modified: '2026-07-27'
name: Scottish and Southern Electricity Networks
nav: Providers
network: true
overview: 'Scottish and Southern Electricity Networks publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Catalog API, Dataset API, and 3 more. Tagged areas include Energy, United Kingdom, Utilities, Electricity, and Grid.


  The Scottish and Southern Electricity Networks catalog on APIs.io includes 1 Spectral governance ruleset.


  Scottish and Southern Electricity Networks'' developer surface includes authentication, getting-started guide, support, engineering blog, signup flow, documentation, developer portal, and 33 more developer resources.'
random_paper: 1
rate_limits:
- limit_count: 1
  name: Scottish and Southern Electricity Networks Rate Limits
  slug: ssen-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Scottish and Southern Electricity Networks API Rules
  rule_count: 56
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 2
  slug: ssen-rules
score:
  band: developing
  composite: 52.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 13.2
      score: 26.1
      weight: 0.15
    base: 50.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.06
  coverage:
    artifact_dirs: 30
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 63.7
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 52.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ssen/ssen-2026-08-17T082055.png
security:
- kind: authentication
  name: Scottish and Southern Electricity Networks Authentication
  slug: ssen-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Scottish and Southern Electricity Networks Domain Security
  slug: ssen-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Scottish and Southern Electricity Networks Vulnerability Disclosure
  slug: ssen-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 3
skills:
- name: Discover SSEN Transmission datasets
  slug: ssen-discover-transmission-datasets
  url: https://artifacts.apis.io/ssen/skills/ssen-discover-transmission-datasets.md
- name: Pull SSEN Transmission records in bulk
  slug: ssen-export-transmission-records
  url: https://artifacts.apis.io/ssen/skills/ssen-export-transmission-records.md
- name: Harvest the SSEN catalog as DCAT
  slug: ssen-harvest-catalog-dcat
  url: https://artifacts.apis.io/ssen/skills/ssen-harvest-catalog-dcat.md
slug: ssen
tags:
- Energy
- United Kingdom
- Utilities
- Electricity
- Grid
- Distribution Network Operator
- Transmission
- Smart Metering
- Open Data
- Flexibility
- Renewables
- DER
website: https://www.ssen.co.uk/
---
